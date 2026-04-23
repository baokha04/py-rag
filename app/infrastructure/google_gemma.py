import google.generativeai as genai
from app.core.config import settings

def get_embedding(text: str):
    genai.configure(api_key=settings.GOOGLE_API_KEY)
    # Assuming text-embedding-004 or similar exists for Gemma 4 era
    # Using 'models/text-embedding-004' as a placeholder for the future model
    result = genai.embed_content(
        model="models/text-embedding-004",
        content=text,
        task_type="retrieval_document"
    )
    return result['embedding']

def get_chat_model():
    genai.configure(api_key=settings.GOOGLE_API_KEY)
    # Using 'gemma-4-31b' as a placeholder
    return genai.GenerativeModel('gemma-4-31b')
