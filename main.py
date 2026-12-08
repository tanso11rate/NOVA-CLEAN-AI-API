
from fastapi import FastAPI

app = FastAPI(
    title="NOVA-CLEAN AI",
    description="Scientific Astrophotography Processing API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "project": "NOVA-CLEAN AI",
        "status": "running",
        "message": "Scientific processing engine is online!"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
