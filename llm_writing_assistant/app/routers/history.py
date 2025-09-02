from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import Interaction
from app.schemas import Interaction as InteractionSchema
from app.services.prompts import get_context_by_name

router = APIRouter(prefix="/history", tags=["History"])

@router.get("/{context_name}", response_model=List[InteractionSchema])
def get_history_by_context(context_name: str, limit: int = 50, db: Session = Depends(get_db)):
    """
    Récupère l'historique des interactions pour un contexte donné.
    
    Args:
        context_name: Nom du contexte
        limit: Nombre maximum d'interactions à récupérer
        db: Session de base de données
        
    Returns:
        Liste des interactions pour le contexte demandé
    """
    # Vérifier si le contexte existe
    context = get_context_by_name(db, context_name)
    if not context:
        raise HTTPException(status_code=404, detail=f"Context '{context_name}' not found")
    
    # Récupérer les interactions
    interactions = db.query(Interaction).filter(
        Interaction.context_id == context.id
    ).order_by(Interaction.created_at.desc()).limit(limit).all()
    
    return interactions

@router.get("/", response_model=List[InteractionSchema])
def get_all_history(limit: int = 50, db: Session = Depends(get_db)):
    """
    Récupère l'historique de toutes les interactions.
    
    Args:
        limit: Nombre maximum d'interactions à récupérer
        db: Session de base de données
        
    Returns:
        Liste des interactions
    """
    return db.query(Interaction).order_by(Interaction.created_at.desc()).limit(limit).all()