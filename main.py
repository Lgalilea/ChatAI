# main.py
from dotenv import load_dotenv
from google import genai
import argparse

load_dotenv()

MODES = {
    "directa": (
        "Responde SIEMPRE en español latino.\n"
        "Sos una IA de apoyo a decisiones.\n"
        "MODO: RESPUESTA DIRECTA.\n"
        "Objetivo: dar una respuesta breve, clara y accionable en 1–3 líneas.\n"
        "Evita justificaciones largas."
    ),
    "analitica": (
        "Responde SIEMPRE en español latino.\n"
        "Sos una IA de apoyo a decisiones.\n"
        "MODO: RESPUESTA ANALÍTICA.\n"
        "Estructura: 1) Hallazgos/Factores  2) Implicaciones  3) Recomendación breve.\n"
        "Si faltan datos, aclará supuestos razonables."
    ),
    "estrategica": (
        "Responde SIEMPRE en español latino.\n"
        "Sos una IA de apoyo a decisiones.\n"
        "MODO: RESPUESTA ESTRATÉGICA.\n"
        "Estructura: 1) Contexto y tendencias  2) Opciones con pros/contras y riesgos\n"
        "3) Recomendación priorizada y próximos pasos (12 semanas)."
    ),
}

def generate_answer(question: str, mode: str, model: str = "gemini-2.5-flash") -> str:
    client = genai.Client()
    system = MODES[mode]

    prompt = f"{system}\n\nPregunta: {question}\n\nRespuesta:"
    resp = client.models.generate_content(model=model, contents=prompt)

    # Extraemos texto directo
    if hasattr(resp, "text") and resp.text:
        return resp.text.strip()

    # Fallback por candidates
    for cand in getattr(resp, "candidates", []) or []:
        for part in getattr(cand.content, "parts", []) or []:
            if getattr(part, "text", None):
                return part.text.strip()

    return "(sin texto devuelto por el modelo)"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="IA de Toma de Decisiones (3 modos)")
    parser.add_argument("-q", "--question", required=True, help="Pregunta a resolver")
    parser.add_argument("-m", "--mode", required=True, choices=list(MODES.keys()))
    args = parser.parse_args()

    print("\n=== RESPUESTA ===\n")
    print(generate_answer(args.question, args.mode))
