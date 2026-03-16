from datetime import date
from database import save_daily_mood, get_mood_history

streak = 0
last_checkin = None

def update_streak():

    global streak, last_checkin

    today = date.today()

    if last_checkin is None:
        streak = 1

    elif (today - last_checkin).days == 1:
        streak += 1

    elif (today - last_checkin).days > 1:
        streak = 1

    last_checkin = today

    return streak


def get_daily_habit(mood):

    habits = {
        "stress":"Take a 5-minute breathing break today.",
        "anxiety":"Try a short walk and deep breathing.",
        "sadness":"Write one positive thing in your journal.",
        "happiness":"Share your positive moment with someone.",
        "anger":"Pause and relax your shoulders for one minute."
    }

    return habits.get(mood,"Take a mindful pause today.")