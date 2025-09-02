from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import os

from app.database import engine, Base, get_db
from app.routers import chat, contexts, history
from app.services.prompts import initialize_default_contexts

# Créer les tables dans la base de données
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="LLM Writing Assistant",
    description="API pour un assistant d'écriture basé sur un LLM",
    version="1.0.0"
)

# Configuration CORS pour permettre les requêtes depuis le plugin WordPress
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # À remplacer par l'URL du site WordPress en production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inclure les routers
app.include_router(chat.router)
app.include_router(contexts.router)
app.include_router(history.router)

@app.on_event("startup")
async def startup_event():
    """
    Initialise les contextes par défaut au démarrage de l'application.
    """
    db = next(get_db())
    initialize_default_contexts(db)

@app.get("/")
def read_root():
    """
    Endpoint racine pour vérifier que l'API fonctionne.
    """
    return {
        "message": "LLM Writing Assistant API is running",
        "docs": "/docs",
        "endpoints": {
            "chat": "/chat",
            "contexts": "/contexts",
            "history": "/history"
        }
    }

# Pour exécuter l'application avec uvicorn
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)