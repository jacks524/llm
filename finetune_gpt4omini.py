import json

# Charger contexts.json
with open('contexts.json', 'r', encoding='utf-8') as f:
    contexts = json.load(f)

# Générer le fichier JSONL pour le fine-tuning
with open('finetune_data.jsonl', 'w', encoding='utf-8') as out:
    for ctx in contexts:
        system_prompt = ctx['system_prompt']
        for ex in ctx['examples']:
            user = ex['user']
            assistant = ex['assistant']
            obj = {
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user},
                    {"role": "assistant", "content": assistant}
                ]
            }
            out.write(json.dumps(obj, ensure_ascii=False) + '\n')

print("Fichier finetune_data.jsonl généré.")

# Pour lancer le fine-tuning, utilise l'API OpenAI en ligne de commande :
# openai api fine_tunes.create -t finetune_data.jsonl -m gpt-4o-mini
