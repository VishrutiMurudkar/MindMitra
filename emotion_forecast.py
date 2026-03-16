from database import get_mood_history

def predict_next_emotion():

    data = get_mood_history()

    if not data:
       return "neutral"

    emotions = [row[0] for row in data]

    if len(emotions) < 3:
        return "neutral"

    last_three = emotions[-3:]

    if last_three.count("stress") >= 2:
        return "stress"

    if last_three.count("sadness") >= 2:
        return "sadness"

    if last_three.count("anxiety") >= 2:
        return "anxiety"

    if last_three.count("happiness") >= 2:
        return "happiness"

    return last_three[-1]


def predict_trend():

    data = get_mood_history()

    emotions = [row[0] for row in data]

    if len(emotions) < 4:
        return "stable"

    negative = ["stress", "sadness", "anxiety", "anger"]

    last = emotions[-3:]

    negative_count = sum(1 for e in last if e in negative)

    if negative_count >= 2:
        return "declining"

    if last.count("happiness") >= 2:
        return "improving"

    return "stable"