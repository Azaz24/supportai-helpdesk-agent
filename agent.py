from dataclasses import dataclass
import random

from utils.search import hybrid_search


@dataclass
class ConversationTurn:
    """
    Represents one message in the conversation.
    """

    role: str
    content: str
    faq_id: str = None
    confidence: float = None


class SupportAgent:
    """
    Main helpdesk agent that coordinates search,
    LLM response generation, and conversation tracking.
    """

    def __init__(self, faqs, llm_client, confidence_threshold=0.15):
        """
        Initialize the SupportAgent.

        Args:
            faqs (list): FAQ knowledge base.
            llm_client: LLM client object.
            confidence_threshold (float): Minimum confidence required.
        """

        self.faqs = faqs
        self.llm_client = llm_client
        self.confidence_threshold = confidence_threshold

        self.history = []
        self.escalated = False
        self.low_confidence_streak = 0

    def escalate(self, reason="User requested human support"):
        """
        Escalate the conversation to a human support agent.

        Args:
            reason (str): Reason for escalation.

        Returns:
            str: Escalation confirmation message.
        """

        self.escalated = True

        ticket_id = f"TICKET-{random.randint(10000, 99999)}"

        response = (
            "Your request has been escalated to our support team.\n"
            f"Reason: {reason}\n"
            f"Ticket ID: {ticket_id}\n"
            "Estimated response time: within 4 business hours."
        )

        self.history.append(
            ConversationTurn(
                role="assistant",
                content=response,
                confidence=0.0
            )
        )

        return response

    def get_conversation_summary(self):
        """
        Return a formatted summary of the conversation.

        Returns:
            str: Conversation summary.
        """

        if not self.history:
            return "No conversation history."

        summary = [
            "=" * 50,
            "Conversation Summary",
            "=" * 50,
        ]

        for turn in self.history:

            line = f"{turn.role.upper()}: {turn.content}"

            if turn.faq_id:
                line += f"\nFAQ ID: {turn.faq_id}"

            if turn.confidence is not None:
                line += f"\nConfidence: {turn.confidence:.2f}"

            summary.append(line)
            summary.append("-" * 50)

        return "\n".join(summary)

    def handle_message(self, message):
        """
        Process a user message and return the best response.

        Args:
            message (str): User message.

        Returns:
            str: Agent response.
        """

        # Save user message
        self.history.append(
            ConversationTurn(
                role="user",
                content=message
            )
        )

        # If already escalated
        if self.escalated:

            response = (
                "Your request has already been escalated. "
                "A support representative will contact you shortly."
            )

            self.history.append(
                ConversationTurn(
                    role="assistant",
                    content=response,
                    confidence=1.0
                )
            )

            return response

        # Perform hybrid search
        matches = hybrid_search(
            self.faqs,
            message,
            top_k=1
        )

        if not matches:

            self.low_confidence_streak += 1

            if self.low_confidence_streak >= 2:
                return self.escalate(
                    "Multiple low-confidence responses."
                )

            response = (
                "I'm sorry, I couldn't confidently find an answer. "
                "Could you please rephrase your question?"
            )

            self.history.append(
                ConversationTurn(
                    role="assistant",
                    content=response,
                    confidence=0.0
                )
            )

            return response

        faq, confidence = matches[0]

        if confidence < self.confidence_threshold:

            self.low_confidence_streak += 1

            if self.low_confidence_streak >= 2:
                return self.escalate(
                    "Confidence below threshold."
                )

        else:
            self.low_confidence_streak = 0

        # Generate grounded LLM response
        response = self.llm_client.generate_faq_response(
            message,
            faq
        )

        self.history.append(
            ConversationTurn(
                role="assistant",
                content=response,
                faq_id=faq.get("id"),
                confidence=confidence
            )
        )

        return response

    def reset(self):
        """
        Reset the conversation state.

        Returns:
            str: Confirmation message.
        """

        self.history.clear()
        self.escalated = False
        self.low_confidence_streak = 0

        return "Conversation has been reset successfully."