# backend/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine
from .routes import scenarios

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Dynamic Sandbox API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "✅ Backend root reachable"}

@app.get("/api/health")
def health():
    return {"status": "ok"}

app.include_router(scenarios.router)
