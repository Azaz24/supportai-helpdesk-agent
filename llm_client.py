import requests
from dotenv import load_dotenv

load_dotenv()


class LLMClient:
    """
    Client for interacting with the OpenRouter API.
    """

    def __init__(self, api_key, model):
        """
        Initialize the LLM client.

        Args:
            api_key (str): OpenRouter API key.
            model (str): Model name.
        """
        self.api_key = api_key
        self.model = model

    def generate(self, prompt, system_message=None, max_tokens=512):
        """
        Send a request to the OpenRouter API and return the response.

        Args:
            prompt (str): User prompt.
            system_message (str): Optional system instruction.
            max_tokens (int): Maximum response length.

        Returns:
            str: Assistant response text.
        """

        url = "https://openrouter.ai/api/v1/chat/completions"

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": self.model,
            "messages": [],
            "max_tokens": max_tokens,
        }

        # Add system message if provided
        if system_message:
            payload["messages"].append(
                {
                    "role": "system",
                    "content": system_message,
                }
            )

        # Add user prompt
        payload["messages"].append(
            {
                "role": "user",
                "content": prompt,
            }
        )

        try:
            response = requests.post(
                url,
                headers=headers,
                json=payload,
                timeout=30,
            )

            response.raise_for_status()

            data = response.json()

            return data["choices"][0]["message"]["content"]

        except requests.exceptions.RequestException as error:
            return f"API Error: {error}"

    def generate_faq_response(self, user_question, faq_entry):
        """
        Generate a grounded FAQ response using the LLM.

        Args:
            user_question (str): User's original question.
            faq_entry (dict): Matched FAQ entry.

        Returns:
            str: LLM-generated response.
        """

        system_message = """
You are SupportAI, a professional customer support assistant.

Rules:
- Answer ONLY using the provided FAQ information.
- Do NOT invent facts.
- If the FAQ does not fully answer the user's question,
  clearly say so.
- Keep your response friendly and professional.
- Keep the response under 150 words.
"""

        prompt = f"""
User Question:
{user_question}

FAQ Question:
{faq_entry['question']}

Official FAQ Answer:
{faq_entry['answer']}

Please answer the user's question naturally using ONLY the FAQ information above.
"""

        return self.generate(
            prompt=prompt,
            system_message=system_message,
            max_tokens=200,
        )