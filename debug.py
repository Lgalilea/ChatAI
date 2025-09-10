from dotenv import load_dotenv; load_dotenv()
from google import genai

client = genai.Client()

resp = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Decime hola en una sola línea."
)

print("=== DEBUG ===")
print("Tipo de respuesta:", type(resp))
print("Tiene atributo .text:", hasattr(resp, "text"))
print("Contenido de .text:", repr(getattr(resp, "text", None)))
print("Tiene candidatos:", hasattr(resp, "candidates"))
print("Cantidad de candidatos:", len(getattr(resp, "candidates", [])))
print("Objeto completo:", resp)
print("=== FIN DEBUG ===")
