from collections import Counter

def calculate_emotional_state(emotion_history):

    if not emotion_history:
        return "neutral"

    counts = Counter(emotion_history)

    total = len(emotion_history)

    emotion_scores = {}

    for emotion, count in counts.items():
        emotion_scores[emotion] = count / total

    dominant_emotion = max(emotion_scores, key=emotion_scores.get)

    return dominant_emotion, emotion_scores