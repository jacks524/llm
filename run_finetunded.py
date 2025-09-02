import openai
import os

import time

client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Lancer le fine-tuning
response = client.fine_tuning.jobs.create(
    training_file="file-Vh2RKwAVwJvk4Yvk2JzQpJ",
    model="gpt-3.5-turbo-1106"
)
job_id = response.id
print(f"Fine-tuning lancé. Job ID: {job_id}")

# Boucle d'attente pour récupérer le nom du modèle fine-tuned
while True:
    status = client.fine_tuning.jobs.retrieve(job_id)
    print(f"Statut: {status.status}")
    if status.fine_tuned_model:
        print(f"Modèle fine-tuned prêt: {status.fine_tuned_model}")
        # Notification simple (son Windows)
        try:
            import winsound
            winsound.Beep(1000, 500)
        except Exception:
            pass
        break
    if status.status in ["failed", "cancelled"]:
        print("Le fine-tuning a échoué ou a été annulé.")
        break
    time.sleep(30)  # Attendre 30 secondes avant de vérifier à nouveau