import sqlite3
from database import current_owner

def detect_drift():
    """
    Checks recent emotions and detects if there is a sudden emotional shift.
    Returns a short insight string or None.
    """

    conn = sqlite3.connect("mindmitra.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT emotion FROM mood_history WHERE owner=? ORDER BY id DESC LIMIT 3",
        (current_owner(),)
    )
    rows = cursor.fetchall()
    conn.close()

    emotions = [r[0] for r in rows][::-1]  # oldest → newest

    if len(emotions) < 2:
        return None

    prev = emotions[-2]
    last = emotions[-1]

    if prev == "happiness" and last in ["stress", "anxiety", "sadness"]:
        return "Your mood seems to have shifted recently from positive to difficult emotions."

    if prev in ["stress", "anxiety", "sadness"] and last == "happiness":
        return "Your emotional state seems to be improving."

    if prev != last:
        return f"Your emotion changed from {prev} to {last}."

    return None