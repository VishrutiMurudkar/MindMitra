from database import get_mood_history

def generate_behavioral_insight():

    data = get_mood_history()

    if not data:
        return None

    emotions = [row[0] for row in data]

    stress = emotions.count("stress")
    anxiety = emotions.count("anxiety")
    sadness = emotions.count("sadness")
    happiness = emotions.count("happiness")

    total = len(emotions)

    if total < 3:
        return None

    if stress > happiness:
        return "I've noticed stress appears quite often in your recent emotional pattern."

    if sadness >= 3:
        return "You seem to have experienced sadness multiple times recently."

    if happiness > stress and happiness > sadness:
        return "Your emotional pattern shows many positive moments recently."

    if anxiety >= 3:
        return "Anxiety appears to be a recurring emotion in your recent experiences."

    return None