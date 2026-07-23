"""
Search utility functions for the SupportAI Helpdesk project.
"""

from utils.matcher import FAQMatcher


def search_by_keyword(faqs, query):
    """
    Search FAQs by matching query words against keywords,
    question, and category.

    Matching is case-insensitive.

    Args:
        faqs (list): List of FAQ dictionaries.
        query (str): User search query.

    Returns:
        list: Matching FAQs ranked by relevance.
    """

    query_words = query.lower().split()

    matched_faqs = []

    for faq in faqs:

        searchable_text = (
            faq["category"].lower()
            + " "
            + faq["question"].lower()
            + " "
            + " ".join(faq["keywords"]).lower()
        )

        match_count = 0

        for word in query_words:
            if word in searchable_text:
                match_count += 1

        if match_count > 0:
            matched_faqs.append((match_count, faq))

    matched_faqs.sort(key=lambda item: item[0], reverse=True)

    return [faq for score, faq in matched_faqs]


def get_faq_by_id(faqs, faq_id):
    """
    Return the FAQ with the given ID.

    Args:
        faqs (list): List of FAQ dictionaries.
        faq_id (str): FAQ ID to search.

    Returns:
        dict | None: Matching FAQ or None if not found.
    """

    for faq in faqs:
        if faq["id"] == faq_id:
            return faq

    return None


def get_faqs_by_category(faqs, category):
    """
    Return all FAQs belonging to the given category.

    Args:
        faqs (list): List of FAQ dictionaries.
        category (str): Category name.

    Returns:
        list: FAQs in the specified category.
    """

    matched_faqs = []

    for faq in faqs:
        if faq["category"].lower() == category.lower():
            matched_faqs.append(faq)

    return matched_faqs


def hybrid_search(faqs, query, top_k=3):
    """
    Combine keyword search and TF-IDF search.

    Args:
        faqs (list): List of FAQ dictionaries.
        query (str): User query.
        top_k (int): Number of top results to return.

    Returns:
        list: List of (faq, score) tuples.
    """

    # Create FAQ matcher
    matcher = FAQMatcher(faqs)

    # Get keyword search results
    keyword_results = search_by_keyword(faqs, query)

    # Get TF-IDF search results
    tfidf_results = matcher.match(query, top_k=len(faqs))

    # Dictionary to merge results
    merged = {}

    # Keyword search gets a base score of 0.5
    for faq in keyword_results:
        merged[faq["id"]] = (faq, 0.5)

    # Merge TF-IDF results
    for faq, score in tfidf_results:

        if faq["id"] in merged:

            # Keep the higher score
            if score > merged[faq["id"]][1]:
                merged[faq["id"]] = (faq, score)

        else:
            merged[faq["id"]] = (faq, score)

    # Convert dictionary values to list
    results = list(merged.values())

    # Sort by score
    results.sort(key=lambda item: item[1], reverse=True)

    # Return top results
    return results[:top_k]
