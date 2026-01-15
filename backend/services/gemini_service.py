import os
import requests


GEMINI_API_URL = (
    "https://generativelanguage.googleapis.com/v1beta/models/"
    "gemini-2.5-flash:generateContent"
)


def generate_llm_answer(question: str, context: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return "Gemini API key not configured."

    prompt = f"""
You are an assistant explaining meal recommendations.

Rules:
- Use ONLY the information in the context.
- Do NOT invent nutritional data.
- Do NOT assume missing values.

Context:
{context}

User question:
{question}

Answer clearly and concisely.
"""

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }

    response = requests.post(
        f"{GEMINI_API_URL}?key={api_key}",
        json=payload,
        timeout=15
    )

    if response.status_code != 200:
        return f"Gemini API error: {response.text}"

    data = response.json()
    return data["candidates"][0]["content"]["parts"][0]["text"].strip()
