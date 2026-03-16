from database import get_mood_history
import numpy as np

emotion_map = {
    "happiness":5,
    "neutral":3,
    "stress":2,
    "anxiety":2,
    "sadness":1,
    "anger":1
}

def analyze_growth(summary):

    data = get_mood_history()

    if len(data) < 5:
        return 50, "Not enough data yet to analyze emotional trends."

    emotions = [row[0] for row in data]

    values = [emotion_map.get(e,3) for e in emotions]

    avg_score = int(np.mean(values) * 20)

    insight = ""

    if avg_score < 40:
        insight = "Your emotional patterns suggest high stress or sadness recently."

    elif avg_score < 70:
        insight = "Your emotional state appears moderate with some fluctuations."

    else:
        insight = "Your emotional balance appears healthy and stable."

    return avg_score, insight



def predict_trend():

    data = get_mood_history()

    if len(data) < 6:
        return None

    emotions = [row[0] for row in data]

    recent = emotions[-5:]

    stress = recent.count("stress")
    anxiety = recent.count("anxiety")
    sadness = recent.count("sadness")

    if stress >= 3:
        return "Trend Prediction: Stress levels appear to be increasing."

    if anxiety >= 3:
        return "Trend Prediction: Anxiety patterns appear frequently."

    if sadness >= 3:
        return "Trend Prediction: Sadness has appeared multiple times recently."

    return "Trend Prediction: Emotional patterns appear stable."