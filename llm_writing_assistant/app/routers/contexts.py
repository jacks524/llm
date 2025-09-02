from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import Context, Example
from app.schemas import Context as ContextSchema, ContextCreate
from app.services.prompts import get_context_by_name

router = APIRouter(prefix="/contexts", tags=["Contexts"])

@router.get("/", response_model=List[ContextSchema])
def list_contexts(db: Session = Depends(get_db)):
    """
    Récupère la liste de tous les contextes disponibles.
    
    Args:
        db: Session de base de données
        
    Returns:
        Liste des contextes
    """
    return db.query(Context).all()

@router.get("/{context_name}", response_model=ContextSchema)
def get_context(context_name: str, db: Session = Depends(get_db)):
    """
    Récupère un contexte par son nom.
    
    Args:
        context_name: Nom du contexte
        db: Session de base de données
        
    Returns:
        Le contexte demandé
    """
    context = get_context_by_name(db, context_name)
    if not context:
        raise HTTPException(status_code=404, detail=f"Context '{context_name}' not found")
    return context

@router.post("/", response_model=ContextSchema)
def create_context(context: ContextCreate, db: Session = Depends(get_db)):
    """
    Crée un nouveau contexte.
    
    Args:
        context: Données du contexte à créer
        db: Session de base de données
        
    Returns:
        Le contexte créé
    """
    # Vérifier si le contexte existe déjà
    existing_context = get_context_by_name(db, context.name)
    if existing_context:
        raise HTTPException(status_code=400, detail=f"Context '{context.name}' already exists")
    
    # Créer le contexte
    db_context = Context(name=context.name, system_prompt=context.system_prompt)
    db.add(db_context)
    db.commit()
    db.refresh(db_context)
    
    # Ajouter les exemples si fournis
    for example in context.examples:
        db_example = Example(
            user=example.user,
            assistant=example.assistant,
            context_id=db_context.id
        )
        db.add(db_example)
    
    db.commit()
    db.refresh(db_context)
    
    return db_context