from database import get_mood_history

def emotional_memory_analysis():

    data = get_mood_history()

    if not data:
        return "No emotional memory yet"

    emotions = [row[0] for row in data]

    stress = emotions.count("stress")
    anxiety = emotions.count("anxiety")
    sadness = emotions.count("sadness")
    happiness = emotions.count("happiness")

    if stress + anxiety > happiness:
        return "Your recent emotional history suggests elevated stress levels."

    if happiness > stress:
        return "Your emotional history shows a generally positive pattern."

    return "Your emotional state appears balanced."