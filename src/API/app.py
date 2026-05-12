from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.API.questdb_api import router as questdb_router

app = FastAPI(
    title="IB Project QuestDB API",
    description="FastAPI endpoints to query QuestDB tables used by the IB project.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins; adjust for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(questdb_router)
