from database import analyze_mood

def calculate_stability():

    summary, most_common = analyze_mood()

    negative = summary["stress"] + summary["anxiety"] + summary["sadness"]
    positive = summary["happiness"]

    total = negative + positive

    if total == 0:
        return 50, "stable", "low"

    score = int((positive / total) * 100)

    if score < 40:
        trend = "declining"
        risk = "high"

    elif score < 70:
        trend = "moderate"
        risk = "medium"

    else:
        trend = "improving"
        risk = "low"

    return score, trend, risk