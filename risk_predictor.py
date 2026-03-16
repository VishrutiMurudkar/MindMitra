from database import get_mood_history

def predict_emotional_risk():

    data = get_mood_history()

    if not data:
       return "No emotional data available yet."

    emotions = [row[0] for row in data]

    stress = emotions.count("stress")
    anxiety = emotions.count("anxiety")
    sadness = emotions.count("sadness")
    anger = emotions.count("anger")

    total = len(emotions)

    if total < 5:
        return "Insufficient data for prediction."

    if stress + anxiety + anger >= total * 0.6:
        return "⚠ Burnout risk detected due to frequent stress and anxiety."

    if sadness >= total * 0.5:
        return "⚠ Emotional fatigue detected."

    return "Your emotional pattern appears stable."