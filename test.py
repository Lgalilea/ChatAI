from dotenv import load_dotenv
from google import genai
import os

load_dotenv()
print("Clave cargada:", os.getenv("GEMINI_API_KEY")[:10], "...")

client = genai.Client()
resp = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Dame un consejo breve para organizar mi tiempo."
)
print("Respuesta:", resp.text)
