from database import get_mood_history

def analyze_emotional_growth():

    data = get_mood_history()

    if not data:
        return 50, "Not enough data yet."

    emotions = [row[0] for row in data]

    # convert emotions to score values
    score_map = {
        "happiness": 5,
        "neutral": 3,
        "stress": 2,
        "anxiety": 2,
        "sadness": 1,
        "anger": 1
    }

    values = [score_map.get(e,3) for e in emotions]

    avg_score = sum(values) / len(values)

    growth_score = int((avg_score / 5) * 100)

    insight = ""

    if growth_score >= 70:
        insight = "Your emotional wellbeing appears strong and stable."

    elif growth_score >= 40:
        insight = "Your emotional state is moderate. Small self-care habits could improve it."

    else:
        insight = "Your emotional wellbeing may need attention. Consider relaxation or support."

    return growth_score, insight