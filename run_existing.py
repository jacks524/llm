import openai
import os
import time

client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
job_id = "ftjob-h5wLzbiErEmiljf1uugS2Dyg"  # Remplace par ton job ID

while True:
    status = client.fine_tuning.jobs.retrieve(job_id)
    print(f"Statut: {status.status}")
    if status.fine_tuned_model:
        print(f"Modèle fine-tuned prêt: {status.fine_tuned_model}")
        try:
            import winsound
            winsound.Beep(1000, 500)
        except Exception:
            pass
        break
    if status.status in ["failed", "cancelled"]:
        print("Le fine-tuning a échoué ou a été annulé.")
        break
    time.sleep(30)