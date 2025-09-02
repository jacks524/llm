# LLM Writing Assistant

This project is an AI-powered writing assistant for authors, built as a Python backend (FastAPI/Django) and a WordPress plugin frontend. It helps writers with review, character development, and general plot design, using a fine-tuned OpenAI model.

## Features
- Chatbot specialized for creative writing (review, character development, plot design)
- Fine-tuned OpenAI model (GPT-3.5-turbo) for personalized responses
- WordPress plugin for easy integration on author websites
- Database for storing contexts and interactions
- Automated fine-tuning workflow using your own data

## Structure
- `llm_writing_assistant/app/` — Python backend (API, services, models)
- `llm_writing_assistant/wordpress_plugin/` — WordPress plugin (PHP, JS, CSS)
- `contexts.json` — Contexts and examples for prompt engineering and fine-tuning
- `interactions.json` — User/AI chat history
- `.env` — API keys and secrets (not tracked in Git)

## Setup
1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/your-repo.git
   ```
2. **Install Python dependencies**
   ```bash
   pip install -r llm_writing_assistant/requirements.txt
   ```
3. **Configure environment variables**
   - Create a `.env` file with your OpenAI API key:
     ```
     OPENAI_API_KEY=sk-...your_key...
     ```
4. **Run the backend**
   ```bash
   cd llm_writing_assistant/app
   uvicorn main:app --reload
   ```
5. **Install WordPress and activate the plugin**
   - Copy `wordpress_plugin` to your WordPress `wp-content/plugins/` folder
   - Activate in the WordPress admin

## Fine-tuning
- Use `finetune_gpt4omini.py` to convert contexts to JSONL
- Upload and fine-tune your model via OpenAI CLI or API
- Update `DEFAULT_MODEL` in `llm.py` with your fine-tuned model name

## Security
- Do **not** commit your `.env` file or API keys
- Use `.gitignore` to exclude sensitive files

## License
MIT

## Author
Your Name — [your.email@example.com](mailto:your.email@example.com)
