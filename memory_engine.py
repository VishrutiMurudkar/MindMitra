from database import get_mood_history, get_recent_memory


def analyze_emotional_memory():

    data = get_mood_history()

    if not data:
        return {}

    emotions = [row[0] for row in data]

    memory = {
        "stress": emotions.count("stress"),
        "anxiety": emotions.count("anxiety"),
        "sadness": emotions.count("sadness"),
        "anger": emotions.count("anger"),
        "happiness": emotions.count("happiness"),
        "neutral": emotions.count("neutral")
    }

    return memory



def detect_emotional_pattern():

    memory = analyze_emotional_memory()

    if not memory:
        return None

    if memory["stress"] >= 3:
        return "You seem to be experiencing stress quite frequently."

    if memory["sadness"] >= 3:
        return "You've been feeling sad multiple times recently."

    if memory["anxiety"] >= 3:
        return "Anxiety appears to come up often for you."

    if memory["happiness"] > memory["stress"]:
        return "You seem to maintain a generally positive emotional balance."

    return None



def recall_emotional_context():

    memory = get_recent_memory()

    if not memory:
        return None

    memory = memory.lower()

    if "exam" in memory:
        return "Earlier you mentioned exam stress. Is that still affecting you?"

    if "work" in memory:
        return "You previously talked about work pressure. How is that situation now?"

    if "family" in memory:
        return "You mentioned family pressure earlier. Would you like to talk more about it?"

    if "relationship" in memory:
        return "Earlier you mentioned relationship concerns. Is that still on your mind?"

    return None