from pydantic import BaseModel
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

class RequestInput(BaseModel):
    message: str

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
def classify(request: RequestInput):
    return classify_request(request.message)

@app.post("/process")
def process(request: RequestInput):
    return process_request(request.message)

@app.get("/app")
def frontend():
    return FileResponse("static/index.html")