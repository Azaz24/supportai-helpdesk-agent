"""
Task 2 Demonstration
SupportAI - OpenRouter LLM Integration
"""

import os
from dotenv import load_dotenv

from data.faqs import faqs
from utils.search import search_by_keyword
from llm_client import LLMClient

# Load environment variables
load_dotenv()


print("Current Working Directory:", os.getcwd())
print("API Key Loaded:", os.getenv("OPENROUTER_API_KEY"))

def main():
    """
    Demonstrate Task 2:
    - Take a user question
    - Find the best matching FAQ
    - Generate a natural response using OpenRouter
    """

    # Read API key from .env
    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        print("Error: OPENROUTER_API_KEY not found in .env file.")
        return

    # Create LLM Client
    client = LLMClient(
        api_key=api_key,
        model="openai/gpt-4o-mini"
    )

    print("=" * 60)
    print("        SupportAI - Task 2 Demo")
    print("=" * 60)

    while True:

        user_question = input("\nAsk your question (type 'quit' to exit): ")

        if user_question.lower() == "quit":
            print("\nThank you for using SupportAI.")
            break

        # Search FAQ
        results = search_by_keyword(faqs, user_question)

        if not results:
            print("\nNo matching FAQ found.")
            continue

        best_faq = results[0]

        print("\nMatched FAQ:")
        print(f"[{best_faq['category']}] {best_faq['question']}")

        # Generate AI Response
        response = client.generate_faq_response(
            user_question=user_question,
            faq_entry=best_faq
        )

        print("\nSupportAI Response:\n")
        print(response)


if __name__ == "__main__":
    main()