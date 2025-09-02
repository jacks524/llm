from sqlalchemy.orm import Session
from app.models import Context, Example
from typing import List, Dict, Any, Optional

def get_context_by_name(db: Session, context_name: str) -> Optional[Context]:
    """
    Récupère un contexte par son nom depuis la base de données.
    
    Args:
        db: Session de base de données
        context_name: Nom du contexte à récupérer
        
    Returns:
        Le contexte s'il existe, None sinon
    """
    return db.query(Context).filter(Context.name == context_name).first()

def get_examples_for_context(db: Session, context_id: int, limit: int = 5) -> List[Dict[str, str]]:
    """
    Récupère les exemples pour un contexte donné.
    
    Args:
        db: Session de base de données
        context_id: ID du contexte
        limit: Nombre maximum d'exemples à récupérer
        
    Returns:
        Liste d'exemples au format {"user": "...", "assistant": "..."}
    """
    examples = db.query(Example).filter(Example.context_id == context_id).limit(limit).all()
    return [{"user": example.user, "assistant": example.assistant} for example in examples]

def get_all_contexts(db: Session) -> List[Context]:
    """
    Récupère tous les contextes disponibles.
    
    Args:
        db: Session de base de données
        
    Returns:
        Liste de tous les contextes
    """
    return db.query(Context).all()

def initialize_default_contexts(db: Session) -> None:
    """
    Initialise les contextes par défaut si la base de données est vide.
    
    Args:
        db: Session de base de données
    """
    # Vérifier si des contextes existent déjà
    existing_contexts = db.query(Context).count()
    if existing_contexts > 0:
        return
    
    # Définir les contextes par défaut
    default_contexts = [
        {
            "name": "review",
            "system_prompt": "You are a professional literary critic. Provide constructive and insightful reviews on writing samples."
        },
        {
            "name": "character",
            "system_prompt": "You are an expert in character development. Help writers create complex, believable characters."
        },
        {
            "name": "plot",
            "system_prompt": "You are a creative writing assistant. Suggest improvements and twists for story plots."
        }
    ]
    
    # Ajouter les contextes à la base de données
    for context_data in default_contexts:
        context = Context(**context_data)
        db.add(context)
    
    db.commit()