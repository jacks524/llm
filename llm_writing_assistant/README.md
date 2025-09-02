# LLM Writing Assistant

Un assistant d'écriture basé sur l'IA pour aider les auteurs avec la critique littéraire, le développement de personnages et la conception d'intrigue.

## Fonctionnalités

- **3 modes spécialisés** : Review, Character Development, Plot Design
- **Backend FastAPI** : API REST pour la communication avec le modèle LLM
- **Plugin WordPress** : Interface utilisateur intégrée à WordPress
- **Base de données** : Stockage des contextes et des interactions

## Architecture

Le projet est divisé en deux parties principales :

1. **Backend FastAPI** : Gère la communication avec le modèle LLM et la base de données
2. **Plugin WordPress** : Interface utilisateur pour les auteurs

## Installation

### Prérequis

- Python 3.8+
- WordPress 5.0+
- Clé API OpenAI

### Backend FastAPI

1. Cloner le dépôt
2. Installer les dépendances :
   ```
   pip install -r requirements.txt
   ```
3. Copier le fichier `.env.example` vers `.env` et configurer les variables d'environnement
4. Lancer le serveur :
   ```
   uvicorn app.main:app --reload
   ```

### Plugin WordPress

1. Copier le dossier `wordpress_plugin` dans le répertoire `wp-content/plugins/` de votre installation WordPress
2. Activer le plugin dans l'interface d'administration WordPress
3. Configurer l'URL de l'API dans les paramètres du plugin

## Utilisation

1. Ajouter le shortcode `[llm_writing_assistant]` à n'importe quelle page ou article WordPress
2. Sélectionner le mode souhaité (Review, Character, Plot)
3. Saisir votre texte ou question
4. Recevoir les suggestions de l'assistant

## Importation des données

Pour importer les contextes et interactions depuis les fichiers JSON :

```
python scripts/import_data.py
```

## Licence

Ce projet est sous licence MIT.