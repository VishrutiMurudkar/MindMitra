from database import get_mood_history

def predict_emotional_risk():
    data = get_mood_history()
    emotions = [row[0] for row in data]
    if len(emotions) < 5:
        return None
    recent = emotions[-5:]

    stress_count = recent.count("stress")
    anxiety_count = recent.count("anxiety")
    sadness_count = recent.count("sadness")

    if stress_count >= 3:
        return "Your recent conversations show increasing stress levels. Taking regular breaks and managing workload may help."

    if anxiety_count >= 3:
        return "Your recent messages suggest rising anxiety. Practicing breathing or grounding techniques might help."

    if sadness_count >= 3:
        return "You seem to have experienced sadness repeatedly recently. Talking to someone you trust could be helpful."

    return None