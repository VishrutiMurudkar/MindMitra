import json
import os
import urllib.request

def generate_warm_reply(user_message, emotion, language="en"):
    """
    Uses GEMINI_API_KEY if set in environment variables (e.g., on Render).
    Returns None when not configured or on error so app.py falls back cleanly
    to its existing rule-based reply.
    """
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key or not user_message:
        return None

    lang_name = {"hi": "Hindi", "mr": "Marathi"}.get(language, "English")
    prompt = (
        f"You are MindMitra, a calm, warm, empathetic emotional wellness companion. "
        f"The user feels roughly '{emotion}'. Reply in {lang_name} in 2-3 short, gentle, "
        f"grounded sentences. Validate their feeling and offer one tiny, non-preachy next step. "
        f"Never diagnose or give medical advice.\n\nUser message: {user_message}"
    )
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={api_key}"
    payload = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode("utf-8")
    req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            text = data["candidates"][0]["content"]["parts"][0]["text"].strip()
            return text if text else None
    except Exception:
        return None
