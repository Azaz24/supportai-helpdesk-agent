from data.faqs import faqs
from utils.search import search_by_keyword, hybrid_search
from utils.matcher import FAQMatcher


def print_keyword_results(query):
    print("\n[Keyword Search]")

    results = search_by_keyword(faqs, query)

    if not results:
        print("  No results found.")
    else:
        for faq in results:
            print(f"  - {faq['question']}")


def print_tfidf_results(query):
    print("\n[TF-IDF Matching]")

    matcher = FAQMatcher(faqs)

    results = matcher.match(query)

    for index, (faq, score) in enumerate(results, start=1):
        print(f"  {index}. [{score:.4f}] {faq['question']}")


def print_hybrid_results(query):
    print("\n[Hybrid Search]")

    results = hybrid_search(faqs, query)

    for index, (faq, score) in enumerate(results, start=1):
        print(f"  {index}. [{score:.4f}] {faq['question']}")


def run_demo(query):
    print("\n" + "=" * 60)
    print(f"Query: {query}")
    print("=" * 60)

    print_keyword_results(query)
    print_tfidf_results(query)
    print_hybrid_results(query)


def main():

    queries = [
        "I forgot my login credentials",
        "Can I get my money back?",
        "package delivery time"
    ]

    for query in queries:
        run_demo(query)


if __name__ == "__main__":
    main()