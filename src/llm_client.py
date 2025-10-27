# src/llm_client.py
import google.generativeai as genai
from src import config

# Configure Gemini with API Key
genai.configure(api_key=config.GEMINI_API_KEY)

def query_gemini(prompt: str, model: str = None) -> str:
    """
    Sends a prompt to Gemini and returns the model's response text.
    """
    model = model or config.GEMINI_MODEL

    try:
        llm = genai.GenerativeModel(model)
        response = llm.generate_content(prompt)
        return response.text.strip() if response and response.text else "⚠️ No response generated."
    except Exception as e:
        print("❌ Gemini Error:", str(e))
        return f"Error: Failed to query Gemini. {str(e)}"
