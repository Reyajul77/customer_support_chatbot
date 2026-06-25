"""
Lightweight keyword-based query categorizer.
Classifies customer messages before sending them to Gemini for context-aware responses.
"""

# Supported query categories shown in the UI
CATEGORIES = [
    "Order Query",
    "Refund Query",
    "Delivery Query",
    "Payment Query",
    "Account Query",
    "General Inquiry",
]

# Keywords mapped to each category (checked in priority order)
_CATEGORY_KEYWORDS = {
    "Refund Query": [
        "refund", "return", "money back", "cancel order", "cancellation",
        "reimburse", "chargeback",
    ],
    "Delivery Query": [
        "delivery", "deliver", "shipping", "shipped", "track", "tracking",
        "courier", "dispatch", "arrive", "when will i get",
    ],
    "Order Query": [
        "order", "order id", "order status", "my purchase", "order number",
        "placed an order", "order confirmation",
    ],
    "Payment Query": [
        "payment", "pay", "paid", "billing", "charge", "charged", "invoice",
        "credit card", "debit", "upi", "transaction", "failed payment",
    ],
    "Account Query": [
        "account", "login", "password", "sign in", "sign up", "register",
        "profile", "email change", "username", "locked out",
    ],
}


def categorize_query(text: str) -> str:
    """
    Classify a customer message into one of the predefined categories.

    Uses simple keyword matching on lowercase text.
    Falls back to 'General Inquiry' when no keywords match.
    """
    normalized = text.lower().strip()

    if not normalized:
        return "General Inquiry"

    for category, keywords in _CATEGORY_KEYWORDS.items():
        if any(keyword in normalized for keyword in keywords):
            return category

    return "General Inquiry"
