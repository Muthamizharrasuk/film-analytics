"""
FastAPI entrypoint. Currently just a health check to confirm the
environment is wired up correctly. Model-serving endpoints get added
in Phase 6, once the ML modules exist.

Run with: uvicorn api.main:app --reload
"""
from fastapi import FastAPI

app = FastAPI(title="Film Analytics API")


@app.get("/health")
def health():
    return {"status": "ok"}
