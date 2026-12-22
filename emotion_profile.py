import sqlite3
from database import current_owner
from collections import Counter

def generate_user_profile():

    conn = sqlite3.connect("mindmitra.db")
    cursor = conn.cursor()

    cursor.execute("SELECT emotion FROM mood_history WHERE owner=?", (current_owner(),))
    data = cursor.fetchall()

    conn.close()

    emotions = [row[0] for row in data]

    if not emotions:
        return {
            "most_common": "No data",
            "stability": 0,
            "prediction": "Not enough data yet."
        }

    counts = Counter(emotions)

    most_common = counts.most_common(1)[0][0]

    stress = counts.get("stress",0)
    anxiety = counts.get("anxiety",0)
    sadness = counts.get("sadness",0)

    stability = 100 - (stress*5 + anxiety*5 + sadness*4)

    stability = max(0, min(stability,100))

    if stability < 40:
        prediction = "Your emotional state appears unstable recently."
    elif stability < 70:
        prediction = "Your emotional state appears moderate."
    else:
        prediction = "Your emotional state appears stable."

    return {
        "most_common": most_common,
        "stability": stability,
        "prediction": prediction
    }