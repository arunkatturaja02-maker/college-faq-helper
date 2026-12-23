
import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL")
if not api_key or api_key == "PASTE_YOUR_API_KEY_HERE":
    print("API key missing!")
    exit()

url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"

response = requests.post(
    url,
    headers={"Content-Type": "application/json"},
    params={"key": api_key},
    json={
        "contents": [{
            "parts": [{
               "text": "Explain Machine Learning with a real-time example."
            }]
        }]
    },
    timeout=30
)

print("Status:", response.status_code)

if response.ok:
    print(response.json()["candidates"][0]["content"]["parts"][0]["text"])
else:
    print("Error:", response.text)
