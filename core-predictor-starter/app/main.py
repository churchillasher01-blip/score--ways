from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path

app = FastAPI(title="Core Predictor", version="0.1.0")

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

@app.get("/health")
def health():
    return {"status": "ok", "service": "core-predictor"}

@app.get("/api")
def api_info():
    return {
        "name": "Core Predictor",
        "status": "starter",
        "message": "Prediction engine setup is the next build step."
    }

@app.get("/")
def home():
    return FileResponse(STATIC_DIR / "index.html")

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
