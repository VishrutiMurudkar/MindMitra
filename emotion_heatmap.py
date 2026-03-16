from database import get_mood_history

def analyze_emotional_heatmap():

    data = get_mood_history()

    if not data:
        return "No emotional history yet."

    emotions = [row[0] for row in data]

    recent = emotions[-5:]

    stress_count = recent.count("stress")
    anxiety_count = recent.count("anxiety")
    sadness_count = recent.count("sadness")

    negative = stress_count + anxiety_count + sadness_count

    if negative >= 3:
        return "⚠ AI Alert: Your recent emotional pattern shows increasing stress."

    if recent.count("happiness") >= 3:
        return "✅ AI Insight: Your recent emotional pattern looks positive."

    return "Your emotional state appears stable."