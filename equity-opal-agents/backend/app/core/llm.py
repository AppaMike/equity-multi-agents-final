import os
from openai import OpenAI
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
mdl = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

client = OpenAI(api_key=api_key)

def call_llm(messages):
    resp = client.chat.completions.create(
        model=mdl,
        messages=messages
    )
    return resp.choices[0].message.content
