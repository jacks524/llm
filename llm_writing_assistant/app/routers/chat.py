from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Interaction
from app.schemas import ChatRequest, ChatResponse
from app.services.llm import query_llm
from app.services.prompts import get_context_by_name, get_examples_for_context

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest, db: Session = Depends(get_db)):
    """
    Endpoint pour envoyer un message au chatbot et recevoir une réponse.
    
    Args:
        request: Requête contenant le contexte et le message
        db: Session de base de données
        
    Returns:
        Réponse du chatbot
    """
    # Récupérer le contexte
    context = get_context_by_name(db, request.context)
    if not context:
        raise HTTPException(status_code=404, detail=f"Context '{request.context}' not found")
    
    # Récupérer quelques exemples pour le few-shot learning
    examples = get_examples_for_context(db, context.id, limit=5)
    
    # Interroger le modèle LLM
    ai_response = query_llm(context.system_prompt, request.message, examples)
    
    # Enregistrer l'interaction
    interaction = Interaction(
        user_message=request.message,
        ai_response=ai_response,
        context_id=context.id,
        validated=True
    )
    db.add(interaction)
    db.commit()
    
    return ChatResponse(response=ai_response)