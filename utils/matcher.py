"""
FAQ Matcher using TF-IDF and Cosine Similarity.
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class FAQMatcher:
    """
    Intelligent FAQ matcher using TF-IDF and cosine similarity.
    """

    def __init__(self, faqs):
        """
        Initialize the FAQ matcher and build the TF-IDF index.

        Args:
            faqs (list): List of FAQ dictionaries.
        """

        # Store FAQs
        self.faqs = faqs

        # Build corpus using question + keywords
        self.corpus = [
            f"{faq['question']} {' '.join(faq['keywords'])}"
            for faq in faqs
        ]

        # Create TF-IDF vectorizer
        self.vectorizer = TfidfVectorizer()

        # Build TF-IDF matrix
        self.tfidf_matrix = self.vectorizer.fit_transform(self.corpus)

    def match(self, query, top_k=3):
        """
        Return the top matching FAQs.

        Args:
            query (str): User query.
            top_k (int): Number of top matches.

        Returns:
            list: List of (faq_dict, confidence_score) tuples.
        """

        # Convert query into TF-IDF vector
        query_vector = self.vectorizer.transform([query])

        # Calculate cosine similarity
        similarities = cosine_similarity(
            query_vector,
            self.tfidf_matrix
        ).flatten()

        results = []

        # Store each FAQ with its similarity score
        for index, score in enumerate(similarities):
            results.append(
                (
                    self.faqs[index],
                    round(float(score), 4)
                )
            )

        # Sort by highest score
        results.sort(
            key=lambda item: item[1],
            reverse=True
        )

        # Return top K results
        return results[:top_k]

    def best_match(self, query, threshold=0.15):
        """
        Return the single best FAQ match if it meets the threshold.

        Args:
            query (str): User query.
            threshold (float): Minimum similarity score.

        Returns:
            tuple | None:
                (faq_dict, confidence_score) if a match is found,
                otherwise None.
        """

        matches = self.match(query, top_k=1)

        if not matches:
            return None

        best_faq, score = matches[0]

        if score >= threshold:
            return (best_faq, score)

        return None

    def explain_match(self, query):
        """
        Explain the top 3 FAQ matches.

        Args:
            query (str): User query.

        Returns:
            str: Formatted explanation of the top matches.
        """

        matches = self.match(query, top_k=3)

        lines = ["Top Matches:"]

        for index, (faq, score) in enumerate(matches, start=1):
            lines.append(
                f"{index}. [{score:.4f}] {faq['question']}"
            )

        return "\n".join(lines)