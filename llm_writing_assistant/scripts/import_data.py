import sys
import os
import json
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import datetime

# Ajouter le répertoire parent au chemin pour pouvoir importer les modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.models import Base, Context, Example, Interaction
from app.database import engine

def import_contexts(contexts_file):
    """
    Importe les contextes et exemples depuis un fichier JSON.
    
    Args:
        contexts_file: Chemin vers le fichier JSON contenant les contextes
    """
    # Créer une session
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()
    
    try:
        # Charger les données JSON
        with open(contexts_file, 'r', encoding='utf-8') as f:
            contexts_data = json.load(f)
        
        # Importer chaque contexte
        for context_data in contexts_data:
            # Vérifier si le contexte existe déjà
            existing_context = db.query(Context).filter_by(name=context_data['name']).first()
            
            if existing_context:
                print(f"Le contexte '{context_data['name']}' existe déjà, mise à jour...")
                existing_context.system_prompt = context_data['system_prompt']
                
                # Supprimer les exemples existants
                db.query(Example).filter_by(context_id=existing_context.id).delete()
                
                # Ajouter les nouveaux exemples
                for example_data in context_data.get('examples', []):
                    example = Example(
                        user=example_data['user'],
                        assistant=example_data['assistant'],
                        context_id=existing_context.id
                    )
                    db.add(example)
            else:
                print(f"Création du contexte '{context_data['name']}'...")
                context = Context(
                    name=context_data['name'],
                    system_prompt=context_data['system_prompt']
                )
                db.add(context)
                db.flush()  # Pour obtenir l'ID du contexte
                
                # Ajouter les exemples
                for example_data in context_data.get('examples', []):
                    example = Example(
                        user=example_data['user'],
                        assistant=example_data['assistant'],
                        context_id=context.id
                    )
                    db.add(example)
        
        # Valider les changements
        db.commit()
        print("Import des contextes terminé avec succès.")
    except Exception as e:
        db.rollback()
        print(f"Erreur lors de l'import des contextes: {e}")
    finally:
        db.close()

def import_interactions(interactions_file):
    """
    Importe les interactions depuis un fichier JSON.
    
    Args:
        interactions_file: Chemin vers le fichier JSON contenant les interactions
    """
    # Créer une session
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()
    
    try:
        # Charger les données JSON
        with open(interactions_file, 'r', encoding='utf-8') as f:
            interactions_data = json.load(f)
        
        # Créer un dictionnaire pour mapper les noms de contexte aux IDs
        context_map = {context.name: context.id for context in db.query(Context).all()}
        
        # Importer chaque interaction
        for interaction_data in interactions_data:
            context_name = interaction_data['context']
            
            # Vérifier si le contexte existe
            if context_name not in context_map:
                print(f"Le contexte '{context_name}' n'existe pas, création...")
                context = Context(name=context_name, system_prompt=f"You are an expert in {context_name}.")
                db.add(context)
                db.flush()
                context_map[context_name] = context.id
            
            # Créer l'interaction
            interaction = Interaction(
                user_message=interaction_data['user_message'],
                ai_response=interaction_data['ai_response'],
                validated=interaction_data.get('validated', True),
                created_at=datetime.datetime.fromisoformat(interaction_data['created_at']),
                context_id=context_map[context_name]
            )
            db.add(interaction)
        
        # Valider les changements
        db.commit()
        print("Import des interactions terminé avec succès.")
    except Exception as e:
        db.rollback()
        print(f"Erreur lors de l'import des interactions: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    # Créer les tables si elles n'existent pas
    Base.metadata.create_all(bind=engine)
    
    # Importer les données
    import_contexts("../contexts.json")
    import_interactions("../interactions.json")