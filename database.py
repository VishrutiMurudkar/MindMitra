import sqlite3
import os
import uuid
from flask import session, has_request_context


def current_owner():
    """Who is using the app right now: a logged-in user, or a private per-browser guest."""
    if not has_request_context():
        return "system"
    if session.get("user"):
        return "user:" + session["user"]
    if "guest_id" not in session:
        session["guest_id"] = uuid.uuid4().hex
    return "guest:" + session["guest_id"]

DB_PATH = os.environ.get("MINDMITRA_DB_PATH", os.path.join(os.getcwd(), "mindmitra.db"))
os.makedirs(os.path.dirname(DB_PATH) or ".", exist_ok=True)


def get_connection():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def init_db():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS mood_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        message TEXT,
        emotion TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS journal_entries (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        entry TEXT,
        emotion TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS user_memory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    memory TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)



    cursor.execute("""
    CREATE TABLE IF NOT EXISTS daily_checkin(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    mood TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS community_posts(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    message TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)


    # add the owner column to older databases
    for table in ("mood_history", "journal_entries", "user_memory", "daily_checkin"):
        try:
            cursor.execute("ALTER TABLE " + table + " ADD COLUMN owner TEXT")
        except sqlite3.OperationalError:
            pass

    conn.commit()
    conn.close()


def save_mood(message, emotion):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO mood_history (message, emotion, owner) VALUES (?, ?, ?)",
        (message, emotion, current_owner())
    )

    conn.commit()
    conn.close()

def save_journal(entry, emotion):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO journal_entries (entry, emotion, owner) VALUES (?, ?, ?)",
        (entry, emotion, current_owner())
    )

    conn.commit()
    conn.close()

def get_mood_history():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT emotion, timestamp FROM mood_history WHERE owner=?", (current_owner(),))

    data = cursor.fetchall()

    conn.close()

    return data

def analyze_mood():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT emotion FROM mood_history WHERE owner=?", (current_owner(),))

    data = cursor.fetchall()

    conn.close()

    emotions = [row[0] for row in data]

    summary = {
        "stress": emotions.count("stress"),
        "anxiety": emotions.count("anxiety"),
        "sadness": emotions.count("sadness"),
        "anger": emotions.count("anger"),
        "happiness": emotions.count("happiness"),
        "neutral": emotions.count("neutral")
    }

    if data:
        most_common = max(summary, key=summary.get)
    else:
        most_common = "neutral"

    return summary, most_common

from werkzeug.security import generate_password_hash, check_password_hash


def create_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT 1 FROM users WHERE username=?", (username,))
    if cursor.fetchone():
        conn.close()
        return False
    cursor.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        (username, generate_password_hash(password))
    )
    conn.commit()
    conn.close()
    return True


def check_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT password FROM users WHERE username=?", (username,))
    row = cursor.fetchone()
    conn.close()
    if row and check_password_hash(row[0], password):
        return row
    return None

def save_memory(memory):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO user_memory (memory, owner) VALUES (?, ?)",
        (memory, current_owner())
    )
    conn.commit()
    conn.close()


def get_recent_memory():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT memory FROM user_memory WHERE owner=? ORDER BY id DESC LIMIT 1",
        (current_owner(),)
    )
    result = cursor.fetchone()

    conn.close()

    if result:
        return result[0]
    else:
        return None
    
def generate_emotion_insight():

    summary, most_common = analyze_mood()

    insight = ""

    if summary["sadness"] >= 5:
        insight = "You seem to have experienced sadness quite frequently recently. Talking to someone you trust or journaling your thoughts may help."

    elif summary["stress"] >= 5:
        insight = "Your stress levels appear high lately. Consider taking short breaks and practicing relaxation techniques."

    elif summary["anxiety"] >= 5:
        insight = "You seem to be experiencing anxiety often. Breathing exercises and grounding techniques may help."

    elif summary["happiness"] > summary["stress"]:
        insight = "Your mood trend looks positive recently. Keep doing what makes you feel good."

    else:
        insight = "Your emotional pattern appears balanced."

    return insight



def detect_emotion_patterns():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT emotion FROM mood_history WHERE owner=?", (current_owner(),))

    data = cursor.fetchall()

    conn.close()

    emotions = [row[0] for row in data]

    patterns = []

    if emotions.count("stress") >= 5:
        patterns.append("Your stress levels appear frequently in recent conversations.")

    if emotions.count("sadness") >= 5:
        patterns.append("You have experienced sadness several times recently.")

    if emotions.count("anxiety") >= 5:
        patterns.append("Your recent mood pattern shows signs of anxiety.")

    if emotions.count("happiness") >= 5:
        patterns.append("You seem to have experienced positive moods frequently.")

    if not patterns:
        patterns.append("Your emotional pattern appears balanced.")

    return patterns 


def save_daily_mood(mood):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO daily_checkin (mood, owner) VALUES (?, ?)",
        (mood, current_owner())
    )
    conn.commit()
    conn.close()



def save_theme(theme):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO user_memory (memory, owner) VALUES (?, ?)",
        (theme, current_owner())
    )
    conn.commit()
    conn.close()    

def add_community_post(message):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO community_posts(message) VALUES(?)",
        (message,)
    )
    conn.commit()
    conn.close()


def get_community_posts():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT message FROM community_posts ORDER BY id DESC LIMIT 20"
    )
    posts = cursor.fetchall()
    conn.close()

    return [p[0] for p in posts]
