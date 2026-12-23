import json
import os
import random
import urllib.error
import urllib.request
from collections import deque

_RECENT_TURNS = {}
_CACHED_MODEL = None
_LAST_STATUS = {"llm_configured": False, "last_mode": "not_used", "last_error": None}

_FALLBACK_VARIETY = {
    "stress": [
        "That sounds like a lot of weight to hold at once. What's the single smallest part you could pause or drop for the next 15 minutes?",
        "I hear how tense things feel right now. Try unclenching your jaw and exhaling slowly—what's pressing on you most?",
        "Pressure can make everything feel urgent at the same time. If you only had to finish one small thing today, which would it be?",
    ],
    "anxiety": [
        "Racing thoughts are exhausting. Let's anchor for a second—what's one solid thing you can feel right under your hands right now?",
        "It's completely understandable to feel on edge. Do you want to unpack what triggered this, or take a 60-second breathing pause first?",
        "Anxiety loves 'what-ifs.' Right here in this minute, what's actually true and within your control?",
    ],
    "sadness": [
        "I'm really sorry today feels heavy. You don't have to fix it right away—just taking a quiet breath here counts.",
        "It makes sense to feel worn down when things hurt. Is there someone gentle you'd feel okay texting today?",
        "Heavy days deserve extra softness, not pressure to 'cheer up.' I'm listening if you want to say more.",
    ],
    "neutral": [
        "Thanks for checking in. Even ordinary days are worth noticing—what's taking up the most headspace right now?",
        "I'm here and listening. Anything small on your mind you'd like to talk through or sort out?",
        "Glad you paused to check in today. How's your energy holding up compared to this morning?",
    ],
}

def pick_varied_fallback(emotion):
    key = (emotion or "neutral").lower()
    if key not in _FALLBACK_VARIETY:
        key = "neutral"
    return random.choice(_FALLBACK_VARIETY[key])

def get_llm_status():
    return {
        "llm_configured": bool(os.environ.get("GEMINI_API_KEY", "").strip()),
        "last_mode": _LAST_STATUS["last_mode"],
        "last_error": _LAST_STATUS["last_error"],
    }

def _discover_models(api_key):
    """Fetch active generateContent models directly from Google AI API."""
    url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
    with urllib.request.urlopen(url, timeout=8) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    candidates = []
    for m in data.get("models", []):
        methods = m.get("supportedGenerationMethods", [])
        name = m.get("name", "").replace("models/", "")
        if "generateContent" in methods and "gemini" in name.lower() and not any(b in name.lower() for b in ("tts", "image", "audio", "embedding", "live", "imagen", "veo", "whisper")):
            candidates.append(name)
    # Prefer flash models (fastest & cheapest)
    candidates.sort(key=lambda n: (0 if "flash" in n.lower() else 1, 0 if "lite" not in n.lower() else 1))
    return candidates[:8]

def generate_warm_reply(user_message, emotion, language="en", owner="guest"):
    global _CACHED_MODEL
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    _LAST_STATUS["llm_configured"] = bool(api_key)
    if not api_key or not user_message:
        _LAST_STATUS["last_mode"] = "fallback_no_key"
        return pick_varied_fallback(emotion)

    history = _RECENT_TURNS.setdefault(owner, deque(maxlen=6))
    history_text = "\n".join(f"{role}: {msg}" for role, msg in history)
    lang_name = {"hi": "Hindi", "mr": "Marathi"}.get(language, "English")

    prompt = (
        f"You are MindMitra, a calm, perceptive emotional wellness companion. "
        f"Detected mood hint: '{emotion}'. Reply in {lang_name} in 2-3 natural, varied, "
        f"non-repetitive sentences. Never repeat phrases from your previous turns. "
        f"Acknowledge what the user actually said, avoid clinical/diagnostic claims, "
        f"and ask at most one gentle follow-up question.\n\n"
        f"Recent conversation:\n{history_text}\n\n"
        f"User now says: {user_message}"
    )

    payload = json.dumps({
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.85, "maxOutputTokens": 180},
    }).encode("utf-8")

    errors = []
    models_to_try = [_CACHED_MODEL] if _CACHED_MODEL else []
    try:
        for m in _discover_models(api_key):
            if m not in models_to_try:
                models_to_try.append(m)
    except urllib.error.HTTPError as e:
        errors.append(f"list_models:HTTP_{e.code}")
    except Exception as e:
        errors.append(f"list_models:{type(e).__name__}")

    for model_name in models_to_try:
        if not model_name:
            continue
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={api_key}"
        req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"}, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=12) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                text = data["candidates"][0]["content"]["parts"][0]["text"].strip()
                if text:
                    _CACHED_MODEL = model_name
                    history.append(("User", user_message))
                    history.append(("MindMitra", text))
                    _LAST_STATUS["last_mode"] = f"gemini_live:{model_name}"
                    _LAST_STATUS["last_error"] = None
                    return text
        except urllib.error.HTTPError as e:
            errors.append(f"{model_name}:HTTP_{e.code}")
        except Exception as e:
            errors.append(f"{model_name}:{type(e).__name__}")

    _LAST_STATUS["last_mode"] = "fallback_error"
    _LAST_STATUS["last_error"] = "; ".join(errors) or "no_models_found"
    return pick_varied_fallback(emotion)
