from fastapi import FastAPI
from app.backend.api import health,documents


app = FastAPI(title="LocalMind API")
app.include_router(health.router)
app.include_router(documents.router)