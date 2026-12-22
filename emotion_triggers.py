import sqlite3
from database import current_owner
from collections import Counter

def detect_triggers():

    conn = sqlite3.connect("mindmitra.db")
    cursor = conn.cursor()

    cursor.execute("SELECT message, emotion FROM mood_history WHERE owner=?", (current_owner(),))
    data = cursor.fetchall()

    conn.close()

    trigger_words = {
        "exam":"Academic",
        "study":"Academic",
        "deadline":"Work",
        "boss":"Work",
        "family":"Family",
        "relationship":"Relationship",
        "friend":"Social"
    }

    triggers = []

    for message, emotion in data:

        for word in trigger_words:

            if word in message.lower():

                triggers.append((trigger_words[word], emotion))

    counter = Counter(triggers)

    results = []

    for (trigger, emotion), count in counter.most_common(5):

        results.append(f"{trigger} → {emotion}")

    return results