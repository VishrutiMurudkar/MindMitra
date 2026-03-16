from database import get_mood_history

def generate_emotional_personality():

    data = get_mood_history()

    if not data:
        return "Not enough emotional history to generate personality insight."

    emotions = [row[0] for row in data]

    stress = emotions.count("stress")
    anxiety = emotions.count("anxiety")
    sadness = emotions.count("sadness")
    happiness = emotions.count("happiness")

    total = len(emotions)

    insight = ""

    # personality patterns
    if stress > total * 0.3:
        insight += "You seem to experience pressure or workload frequently. "

    if anxiety > total * 0.25:
        insight += "Your emotional pattern suggests occasional overthinking or worry. "

    if sadness > total * 0.25:
        insight += "You appear emotionally reflective and sensitive to difficult situations. "

    if happiness > total * 0.3:
        insight += "You show strong positive emotional recovery and resilience. "

    if insight == "":
        insight = "Your emotional pattern appears balanced and stable."

    insight += " Recognizing these emotional patterns can help improve self-awareness and wellbeing."

    return insight