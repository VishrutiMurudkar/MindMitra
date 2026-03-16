from database import get_mood_history

def detect_intervention_need():

    data = get_mood_history()

    emotions = [row[0] for row in data]

    if len(emotions) < 4:
        return None

    recent = emotions[-4:]

    stress_count = recent.count("stress")
    anxiety_count = recent.count("anxiety")
    sadness_count = recent.count("sadness")

    if stress_count >= 3:
        return "Your recent conversations show rising stress. Would you like to try a quick breathing exercise?"

    if anxiety_count >= 3:
        return "It looks like anxiety has appeared frequently. A short relaxation exercise may help."

    if sadness_count >= 3:
        return "You've expressed sadness several times recently. Talking about it or doing a calming activity may help."

    return None