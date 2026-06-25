"""
Lightweight keyword-based sentiment detector.
Assigns Positive, Neutral, or Negative sentiment to each user message.
"""

SENTIMENTS = ["Positive", "Neutral", "Negative"]

# Word lists for simple rule-based sentiment scoring
_POSITIVE_KEYWORDS = [
    "thank", "thanks", "great", "good", "awesome", "excellent", "happy",
    "love", "perfect", "appreciate", "wonderful", "helpful", "pleased",
    "fantastic", "amazing",
]

_NEGATIVE_KEYWORDS = [
    "bad", "worst", "angry", "upset", "frustrated", "disappointed", "hate",
    "terrible", "horrible", "unhappy", "complaint", "complain", "not working",
    "broken", "delay", "delayed", "late", "never", "useless", "poor",
    "ridiculous", "unacceptable",
]


def detect_sentiment(text: str) -> str:
    """
    Detect sentiment using keyword counts.

    Returns Negative if negative keywords dominate, Positive if positive
    keywords dominate, otherwise Neutral.
    """
    normalized = text.lower().strip()

    if not normalized:
        return "Neutral"

    positive_score = sum(1 for word in _POSITIVE_KEYWORDS if word in normalized)
    negative_score = sum(1 for word in _NEGATIVE_KEYWORDS if word in normalized)

    if negative_score > positive_score:
        return "Negative"
    if positive_score > negative_score:
        return "Positive"
    return "Neutral"
