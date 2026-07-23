"""
FAQ Knowledge Base for SupportAI.

This module stores the official FAQ data used throughout the project.
All search methods and the chatbot will reuse this knowledge base.
"""

faqs = [

    {
        "id": "faq-001",
        "category": "Account",
        "question": "How do I reset my password?",
        "answer": (
            "Click 'Forgot Password' on the login page. "
            "Enter your registered email address and "
            "check your inbox for a password reset link. "
            "The reset link is valid for 24 hours."
        ),
        "keywords": [
            "password",
            "forgot",
            "reset",
            "login",
            "account"
        ]
    },

    {
        "id": "faq-002",
        "category": "Billing",
        "question": "What is your refund policy?",
        "answer": (
            "We offer full refunds within 30 days of purchase "
            "for unused subscriptions. Partial refunds are "
            "available for annual plans cancelled after 30 days."
        ),
        "keywords": [
            "refund",
            "billing",
            "money",
            "cancel",
            "payment"
        ]
    },

    {
        "id": "faq-003",
        "category": "Shipping",
        "question": "How long does shipping take?",
        "answer": (
            "Standard shipping usually takes 3 to 5 business days. "
            "Express shipping usually arrives within 1 to 2 business days."
        ),
        "keywords": [
            "shipping",
            "delivery",
            "package",
            "order",
            "arrival"
        ]
    },

    {
        "id": "faq-004",
        "category": "Account",
        "question": "How do I update my email address?",
        "answer": (
            "Go to Account Settings, select Personal Information, "
            "enter your new email address, and save the changes."
        ),
        "keywords": [
            "email",
            "change",
            "update",
            "account",
            "profile"
        ]
    },

    {
        "id": "faq-005",
        "category": "Orders",
        "question": "How can I track my order?",
        "answer": (
            "Open the Orders section in your account and "
            "select your order to view the latest tracking updates."
        ),
        "keywords": [
            "track",
            "order",
            "tracking",
            "package",
            "shipment"
        ]
    }
]