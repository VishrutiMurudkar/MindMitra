import os
import re
import joblib

MODEL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "text_emotion_model.joblib")

# The dataset's 6 emotions -> MindMitra's labels
LABEL_TO_APP = {
    "sadness": "sadness",
    "joy": "happiness",
    "love": "happiness",
    "anger": "anger",
    "fear": "anxiety",
    "surprise": "neutral",
}

# The dataset has no "stress" label, so stress comes from a word list.
STRESS_PATTERN = re.compile(
    r"stress\w*|overwhelm\w*|pressure|burn(ed|t)?[ -]?out|burnout|deadlines?"
)

# Words that usually mean the person is asking for something, not describing a feeling.
REQUEST_PATTERN = re.compile(
    r"\b(tips?|exercises?|techniques?|suggest\w*|recommend\w*|give me|show me)\b"
)

NO_EMOTION_BELOW = 0.0      # model score below this = "none of the 6 emotions fits"
REQUEST_UNSURE_BELOW = 0.5  # a request word + low confidence = treat as a request

try:
    _obj = joblib.load(MODEL_PATH)
    _model = _obj if hasattr(_obj, "predict") else _obj.get("model")
except Exception as e:
    print("Text emotion model not loaded:", e)
    _model = None


def _keyword_fallback(text):
    if any(w in text for w in ("sad", "tired", "lonely")):
        return "sadness"
    if any(w in text for w in ("anxious", "worried", "nervous")):
        return "anxiety"
    if any(w in text for w in ("happy", "good", "great")):
        return "happiness"
    if any(w in text for w in ("angry", "mad", "furious")):
        return "anger"
    return "neutral"


def detect_emotion(text):
    if not text or not str(text).strip():
        return "neutral"
    text = str(text).lower().strip()

    if STRESS_PATTERN.search(text):
        return "stress"

    if _model is None:
        return _keyword_fallback(text)

    try:
        scores = _model.decision_function([text])[0]
        best = scores.max()
        if best < NO_EMOTION_BELOW:
            return "neutral"
        if REQUEST_PATTERN.search(text) and best < REQUEST_UNSURE_BELOW:
            return "neutral"
        label = _model.classes_[scores.argmax()]
        return LABEL_TO_APP.get(label, "neutral")
    except Exception as e:
        print("Text emotion error:", e)
        return _keyword_fallback(text)
