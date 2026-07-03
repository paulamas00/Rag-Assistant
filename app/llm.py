import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODEL = "gtp-4o-mini"

def chat(user_message: str, system: str = "Eres un asistente útil y conciso.") -> str:
    response = client.chat.completions.create(
        model=MODEL, 
        max_tokens=1024,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user_message}
        ],
    )
    return response.choices[0].message.content