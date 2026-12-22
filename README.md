
# PraxisFlow AI

**Minimal AI-powered workflow prototype for automated inquiry classification and knowledge-based request processing.**

## Project Overview

PraxisFlow AI is a lightweight prototype designed to demonstrate how incoming inquiries in a speech therapy practice can be classified, processed, and matched with internal knowledge.

The application uses a modular architecture with a Python backend and a simple web frontend.

## Key Features

- Automatic classification of incoming inquiries.
- Retrieval of relevant information from a local knowledge base.
- Rule-based workflow orchestration.
- Manual review fallback for unknown inquiries.
- REST API built with FastAPI.
- Browser-based user interface.

## Architecture

```text
User Request
     |
     v
Classification
     |
     v
Knowledge Retrieval
     |
     v
Workflow Processing
     |
     +----------------------+
     |                      |
     v                      v
Processed             Manual Review
```

## Technology Stack

- Python 3.12
- FastAPI
- Uvicorn
- HTML
- CSS
- JavaScript
- Markdown knowledge base

## Project Structure

```text
PraxisFlow_AI/
|
|-- main.py
|-- requirements.txt
|-- services/
|   |-- classification.py
|   |-- retrieval.py
|   |-- workflow.py
|
|-- knowledge_base/
|   |-- terminregeln.md
|   |-- terminverschiebung.md
|   |-- interne_prozesse.md
|
|-- static/
|   |-- index.html
|   |-- style.css
|   |-- app.js
|
|-- README.md
|-- .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/vladimir707/PraxisFlow-AI.git
cd PraxisFlow-AI
```

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
uvicorn main:app --reload
```

Open the application:

http://127.0.0.1:8000/app

API documentation:

http://127.0.0.1:8000/docs

## Project Scope

This is a minimal proof of concept built with fictional demonstration data.

It does not connect to real practice management systems, patient records, or appointment calendars.

The current classification is rule-based and the knowledge retrieval uses predefined document mapping.

## Future Improvements

- Semantic search using embeddings.
- Improved inquiry classification.
- JSON-based API request handling.
- Extended workflow automation.
- Integration with external practice management systems.
- More comprehensive error handling and testing.

## License

Private demonstration project.