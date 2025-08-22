import os
from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

REPLICATE_API_TOKEN = os.getenv("REPLICATE_API_TOKEN")

if not REPLICATE_API_TOKEN:
    raise RuntimeError("Missing REPLICATE_API_TOKEN env var. Check your .env file.")

@app.get("/")
def read_root():
    return {"message": "HybridTouch FaceSwap API is running!", "token_loaded": True}
