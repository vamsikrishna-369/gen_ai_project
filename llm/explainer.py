import openai
from config import LLM_MODEL, LLM_TEMPERATURE

openai.api_key = "YOUR_API_KEY"

def explain_clause(clause):
    prompt = f"""
You are a legal assistant for Indian SMEs.
Explain the clause in simple business English.
Mention risks briefly. Do NOT give legal advice.

Clause:
{clause}
"""

    response = openai.ChatCompletion.create(
        model=LLM_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=LLM_TEMPERATURE
    )

    return response.choices[0].message.content.strip()
