
from pathlib import Path

# Path to the knowledge base directory
BASE_DIR = Path(__file__).resolve().parent.parent
KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"

def retrieve_information(category: str) -> dict:
    """
    Retrieves relevant information from the knowledge base
    based on the request category.
    """

    document_mapping = {
        "terminverschiebung": "terminverschiebung.md",
        "terminabsage": "terminregeln.md",
        "allgemeine_anfrage": "interne_prozesse.md"
    }

    filename = document_mapping.get(category)

    if filename is None:
        return {
            "found": False,
            "content": None,
            "source": None
        }

    file_path = KNOWLEDGE_BASE_DIR / filename

    if not file_path.exists():
        return {
            "found": False,
            "content": None,
            "source": None
        }

    content = file_path.read_text(encoding="utf-8")

    return {
        "found": True,
        "content": content,
        "source": filename
    }