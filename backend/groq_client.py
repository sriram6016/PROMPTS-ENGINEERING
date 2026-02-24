import os
import requests
import time
import re
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL_NAME = "llama-3.1-8b-instant"


# ---------------------------------
# ROBUST FINAL ANSWER EXTRACTION
# ---------------------------------

def extract_final_answer(text):
    if not text:
        return None

    # Try strict match first
    match = re.search(r"Final Answer:\s*\$?(-?\d+\.?\d*)", text, re.IGNORECASE)
    if match:
        value = float(match.group(1))
    else:
        numbers = re.findall(r"-?\d+\.?\d*", text)
        if not numbers:
            return None
        value = float(numbers[-1])

    # Convert decimal percentage like 0.7 → 70
    if 0 < value < 1:
        value = value * 100

    if value.is_integer():
        return str(int(value))

    return str(round(value, 2))


# ---------------------------------
# GROQ CALL
# ---------------------------------

def call_groq(prompt, max_tokens=500):

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL_NAME,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0,
        "max_tokens": max_tokens
    }

    start_time = time.time()

    response = requests.post(
        GROQ_URL,
        headers=headers,
        json=payload,
        timeout=40
    )

    latency = round(time.time() - start_time, 3)

    if response.status_code != 200:
        raise Exception(f"Groq API Error: {response.text}")

    data = response.json()
    output_text = data["choices"][0]["message"]["content"]
    final_answer = extract_final_answer(output_text)
    token_usage = data.get("usage", {}).get("total_tokens", 0)

    return {
        "output": output_text,
        "final_answer": final_answer,
        "latency": latency,
        "tokens": token_usage
    }
