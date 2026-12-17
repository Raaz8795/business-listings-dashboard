from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from .config import settings
from .database import engine
from . import models
from .routers import listings, dashboard

app = FastAPI(
    title="Business Listings Dashboard API",
    description="Collect, store and analyze business listing records.",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
models.Base.metadata.create_all(bind=engine)
app.include_router(listings.router)
app.include_router(dashboard.router)

@app.get("/")
def root():
    return {"message": "Business Listings Dashboard API", "docs": "/docs"}

@app.get("/health")
def health():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return {"status": "ok", "database": "connected"}
    except Exception as exc:
        return {"status": "error", "database": "unavailable", "detail": str(exc)}
