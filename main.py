from fastapi import FastAPI

app = FastAPI(
    title="FinShield AI",
    version="1.0"
)

@app.get("/")
def home():
    return {
        "message": "FinShield AI Backend Running Successfully"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }