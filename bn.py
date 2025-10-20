import os
import requests

API_KEY = os.getenv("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")
if not API_KEY:
    raise SystemExit("Set OPENAI_API_KEY")

url = "https://api.openai.com/v1/chat/completions"
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}

payload = {
    "model": "gpt-3.5-turbo",
    "messages": [{"role":"system","content":"You are a helpful assistant."},
                 {"role":"user","content":"Hello!"}],
    "max_tokens":150
}

r = requests.post(url, headers=headers, json=payload)
r.raise_for_status()
print(r.json()["choices"][0]["message"]["content"])
