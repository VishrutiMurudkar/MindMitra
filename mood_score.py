def calculate_mood_score(summary):

    score = 10

    score -= summary["stress"] * 1
    score -= summary["anxiety"] * 1
    score -= summary["sadness"] * 1
    score -= summary["anger"] * 1

    score += summary["happiness"] * 1

    if score < 0:
        score = 0

    if score > 10:
        score = 10

    return score