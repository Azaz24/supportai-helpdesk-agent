import os

from dotenv import load_dotenv

from data.faqs import faqs
from llm_client import LLMClient
from agent import SupportAgent

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    print("Error: OPENROUTER_API_KEY not found.")
    exit()

model = "openai/gpt-4.1-mini"

client = LLMClient(
    api_key=api_key,
    model=model
)

agent = SupportAgent(
    faqs=faqs,
    llm_client=client
)

print("=" * 50)
print("SupportAI Helpdesk Agent")
print("Type 'quit' to exit.")
print("Type 'history' to view conversation.")
print("Type 'reset' to clear conversation.")
print("Type 'escalate' for human support.")
print("=" * 50)

while True:
    user_input = input("\nYou: ").strip()

    if user_input.lower() == "quit":
        print("Goodbye!")
        break

    elif user_input.lower() == "history":
        print(agent.get_conversation_summary())

    elif user_input.lower() == "reset":
        print(agent.reset())

    elif user_input.lower() == "escalate":
        print(agent.escalate())

    else:
        response = agent.handle_message(user_input)
        print("\nSupportAI:", response)