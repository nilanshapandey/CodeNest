# users/utils.py
import requests
from django.conf import settings

def generate_ai_response(user_message):
    api_key = settings.GEMINI_API_KEY
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={api_key}"

    headers = {"Content-Type": "application/json"}
    prompt = (
        f"Write a short and professional 1-2 sentence response to this student message. "
        f"Do not use any markdown, bullets, or symbols. Keep it polite and simple:\n\n{user_message}"
    )

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }

    try:
        response = requests.post(url, headers=headers, json=payload)
        if response.status_code == 200:
            data = response.json()
            return data["candidates"][0]["content"]["parts"][0]["text"].strip()
        else:
            return "Thank you for your feedback. We'll get back to you shortly."
    except Exception:
        return "We're reviewing your query and will respond soon."
