from fastapi import FastAPI
from app.backend.api import health


app = FastAPI(title="LocalMind API")
app.include_router(health.router)