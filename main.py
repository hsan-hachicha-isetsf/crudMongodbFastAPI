from fastapi import FastAPI, HTTPException, Query
from contextlib import asynccontextmanager
from typing import List

# Imports
from database.db import init_db
from models import user

@asynccontextmanager
async def lifespan(app: FastAPI):
    client = await init_db()
    yield
    client.close()
    print("✅ Connexion MongoDB fermée proprement")


app = FastAPI(
    title="FastAPI + Beanie + PyMongo (structure propre)",
    lifespan=lifespan
)


@app.get("/")
async def root():
    return {"message": "API FastAPI + Beanie bien structurée ! 🚀"}