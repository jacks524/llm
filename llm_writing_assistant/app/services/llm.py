import os
from dotenv import load_dotenv
import openai
load_dotenv()
from typing import List, Dict, Any
client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Utiliser GPT-4o comme recommandé dans le prompt
DEFAULT_MODEL = "ft:gpt-3.5-turbo-1106:personal::CBMEXr35"

def query_llm(system_prompt: str, user_message: str, examples: List[Dict[str, str]] = None) -> str:
    """
    Interroge le modèle LLM avec un prompt système et un message utilisateur.
    
    Args:
        system_prompt: Le prompt système qui définit le comportement du LLM
        user_message: Le message de l'utilisateur
        examples: Liste optionnelle d'exemples de conversations (few-shot learning)
        
    Returns:
        La réponse du modèle LLM
    """
    messages = [
        {"role": "system", "content": system_prompt}
    ]
    # Ajouter des exemples si fournis (few-shot learning)
    if examples:
        for example in examples:
            messages.append({"role": "user", "content": example["user"]})
            messages.append({"role": "assistant", "content": example["assistant"]})
    # Ajouter le message de l'utilisateur
    messages.append({"role": "user", "content": user_message})
    try:
        response = client.chat.completions.create(
            model=DEFAULT_MODEL,
            messages=messages,
            temperature=0.7,
            max_tokens=1000
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Erreur lors de l'appel à l'API OpenAI: {e}")
        return f"Désolé, une erreur s'est produite lors de la génération de la réponse. Erreur: {str(e)}"