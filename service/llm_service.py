from openai import OpenAI
import os

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",   # ✅ CRITICAL FIX
    api_key=""   # or paste temporarily
)

def ask_llm(prompt):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b:free",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content