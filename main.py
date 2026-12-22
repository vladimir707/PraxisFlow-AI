
from fastapi import FastAPI
from services.classification import classify_request
from services.workflow import process_request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI(
    title="PraxisFlow AI",
    description="Minimal AI workflow prototype for practice management",
    version="0.1.0"
)
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def home():
    return {
        "message": "PraxisFlow AI is running",
        "status": "ok"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/classify")
def classify(message: str):
    return classify_request(message)

@app.post("/process")
def process(message: str):
    return process_request(message)

@app.get("/app")
def frontend():
    return FileResponse("static/index.html")