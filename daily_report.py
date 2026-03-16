from database import analyze_mood
from mood_score import calculate_mood_score

def generate_daily_report():

    summary, most_common = analyze_mood()

    score = calculate_mood_score(summary)

    trend = "stable"

    if summary["stress"] > summary["happiness"]:
        trend = "under pressure"

    elif summary["happiness"] > summary["stress"]:
        trend = "improving"

    report = {
        "dominant_emotion": most_common,
        "score": score,
        "trend": trend,
        "stress": summary["stress"],
        "anxiety": summary["anxiety"],
        "sadness": summary["sadness"],
        "happiness": summary["happiness"]
    }

    return report