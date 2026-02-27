from openai import OpenAI
from app.config import OPENAI_API_KEY, MODEL_NAME, TEMPERATURE

client = OpenAI(api_key=OPENAI_API_KEY)

def generate_explanation(decision_input, retrieved_policies):
    policy_context = "\n\n".join(
        [f"{p['id']}: {p['text']}" for p in retrieved_policies]
    )

    prompt = f"""
You are a credit decision explanation system.

Use ONLY the provided policies.
Return valid JSON with:
- explanation
- referenced_policies (list of policy IDs)
- confidence_score (0 to 1)

Policies:
{policy_context}

Decision Data:
{decision_input}
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        temperature=TEMPERATURE,
        messages=[
            {"role": "system", "content": "You generate structured explanations."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content