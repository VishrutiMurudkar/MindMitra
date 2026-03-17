def detect_emotion(text):

    text = text.lower()

    if "sad" in text or "tired" in text:
        return "sadness"

    elif "anxious" in text or "worried" in text:
        return "anxiety"

    elif "happy" in text or "good" in text:
        return "happiness"

    elif "angry" in text:
        return "anger"

    return "neutral"