"""
SupportAI - FAQ Search Demonstration

This file demonstrates:
1. Keyword Search
2. Search by FAQ ID
3. Search by Category
"""

from data.faqs import faqs
from utils.search import (
    search_by_keyword,
    get_faq_by_id,
    get_faqs_by_category
)


def print_search_results(query):
    """
    Print keyword search results for a given query.
    """
    print(f"\nQuery: {query}")

    results = search_by_keyword(faqs, query)

    if results:
        for faq in results:
            print(f"[{faq['category']}] {faq['question']}")
            print(f"→ {faq['answer']}\n")
    else:
        print("No matching FAQs found.")


def main():
    """
    Run all Task 1 demonstrations.
    """

    print("=" * 60)
    print("        SupportAI - FAQ Knowledge Base Demo")
    print("=" * 60)

    # ----------------------------------------------------
    # 1. Keyword Search Demonstration
    # ----------------------------------------------------
    print("\nKEYWORD SEARCH DEMONSTRATION")
    print("-" * 60)

    print_search_results("Forgot my password")
    print_search_results("refund")
    print_search_results("weather today")

    # ----------------------------------------------------
    # 2. Search by FAQ ID
    # ----------------------------------------------------
    print("\nSEARCH BY FAQ ID")
    print("-" * 60)

    faq = get_faq_by_id(faqs, "faq-003")

    if faq:
        print(f"ID       : {faq['id']}")
        print(f"Category : {faq['category']}")
        print(f"Question : {faq['question']}")
        print(f"Answer   : {faq['answer']}")
    else:
        print("FAQ not found.")

    # ----------------------------------------------------
    # 3. Search by Category
    # ----------------------------------------------------
    print("\nSEARCH BY CATEGORY")
    print("-" * 60)

    account_faqs = get_faqs_by_category(faqs, "Account")

    if account_faqs:
        for faq in account_faqs:
            print(f"{faq['id']} - {faq['question']}")
    else:
        print("No FAQs found in this category.")

    print("\n" + "=" * 60)
    print("Task 1 Demonstration Completed Successfully!")
    print("=" * 60)


if __name__ == "__main__":
    main()