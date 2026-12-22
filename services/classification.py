
def classify_request(message: str) -> dict:
    """
    Classifies incoming messages into predefined categories.
    """

    text = message.lower()

    categories = {
        "terminverschiebung": [
            "verschieben",
            "verlegen",
            "anderer termin",
            "termin ändern",
            "termin aendern"
        ],
        "terminabsage": [
            "absagen",
            "absage",
            "kann nicht kommen",
            "termin entfällt"
        ]
    }

    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword in text:
                return {
                    "category": category,
                    "confidence": "high"
                }

    return {
        "category": "unbekannt",
        "confidence": "low"
    }
