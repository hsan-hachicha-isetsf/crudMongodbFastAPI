# db.py
from pymongo import AsyncMongoClient
from beanie import init_beanie

# Import de la classe (pas de string !)
from models.user import User


async def init_db():
    """Initialise la connexion MongoDB + Beanie"""
    client = AsyncMongoClient("mongodb://localhost:27017/")   # ← change ton URI si besoin
    
    await init_beanie(
        database=client["fastapi_beanie_db"],   # nom de ta base
        document_models=[User]                  # ← IMPORTANT : la classe, pas "models.User"
    )
    
    print("✅ Beanie + MongoDB initialisés avec succès (asynchrone)")
    return client