
import os
import secrets
from fastapi import FastAPI, Header, HTTPException

app = FastAPI(
    title="NOVA-CLEAN AI",
    description="Scientific Astrophotography Processing API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "project": "NOVA-CLEAN AI",
        "status": "running"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

def verify_api_key(x_api_key: str = Header(default="")):
    secret_key = os.getenv("NOVA_API_KEY")

    if not secret_key or not secrets.compare_digest(x_api_key, secret_key):
        raise HTTPException(status_code=401, detail="Invalid API key")

@app.get("/secure")
def secure_test(x_api_key: str = Header(default="")):
    verify_api_key(x_api_key)
    return {"message": "Secure NOVA-CLEAN AI connection successful"}
