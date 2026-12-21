"""
Text emotion detection for MindMitra.

1. A short list of stress words (the training dataset has no "stress" label).
2. A trained model (TF-IDF + linear classifier) for the other emotions.
3. If the model file is missing, it falls back to the old simple keyword rules.
"""
import os
import re

MODEL_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "text_emotion_model.joblib")

# The dataset uses joy/love/fear/surprise; the app uses these names
LABEL_TO_APP = {
    "sadness": "sadness",
    "joy": "happiness",
    "love": "happiness",
    "anger": "anger",
    "fear": "anxiety",
    "surprise": "neutral",
}

STRESS_PATTERN = re.compile(
    r"\b(stress\w*|overwhelm\w*|pressure|burn(?:ed|t)?[ -]?out|burnout|deadlines?)\b"
)

_model = None


def _load_model():
    global _model
    if _model is None and os.path.exists(MODEL_FILE):
        import joblib
        _model = joblib.load(MODEL_FILE)
    return _model


def keyword_fallback(text):
    if "sad" in text or "tired" in text:
        return "sadness"
    if "anxious" in text or "worried" in text:
        return "anxiety"
    if "happy" in text or "good" in text:
        return "happiness"
    if "angry" in text:
        return "anger"
    return "neutral"


def detect_emotion(text):
    text = (text or "").lower().strip()
    if not text:
        return "neutral"

    if STRESS_PATTERN.search(text):
        return "stress"

    model = _load_model()
    if model is None:
        return keyword_fallback(text)

    try:
        label = model.predict([text])[0]
        return LABEL_TO_APP.get(label, "neutral")
    except Exception as error:
        print("Text emotion error:", error)
        return keyword_fallback(text)
