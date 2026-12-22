
from services.classification import classify_request
from services.retrieval import retrieve_information

def process_request(message: str) -> dict:
    """
    Processes an incoming request through classification
    and knowledge retrieval.
    """

    # Step 1: Classify the incoming message
    classification = classify_request(message)

    category = classification["category"]

    # Step 2: Retrieve relevant information
    retrieval = retrieve_information(category)

    # Step 3: Determine the next action
    if not retrieval["found"]:
        return {
            "status": "needs_manual_review",
            "category": category,
            "confidence": classification["confidence"],
            "knowledge_found": False,
            "message": "Keine passende interne Regel gefunden.",
            "next_step": "Anfrage an einen Mitarbeiter weiterleiten."
        }

    return {
        "status": "processed",
        "category": category,
        "confidence": classification["confidence"],
        "knowledge_found": True,
        "source": retrieval["source"],
        "knowledge": retrieval["content"],
        "next_step": "Verfügbarkeit prüfen und Anfrage bearbeiten."
    }