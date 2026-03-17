from transformers import pipeline

# Load model once at startup
emotion_model = pipeline(
    "text-classification",
    model="bhadresh-savani/distilbert-base-uncased-emotion",
    top_k=1
)


def detect_emotion(text):

    result = emotion_model(text[:512])

    emotion = result[0][0]["label"]

    if emotion == "joy":
        return "happiness"

    if emotion == "sadness":
        return "sadness"

    if emotion == "anger":
        return "anger"

    if emotion == "fear":
        return "anxiety"

    if emotion == "love":
        return "happiness"

    if emotion == "surprise":
        return "neutral"

    return "neutral"