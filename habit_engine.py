import random

def get_daily_habit(emotion):

    habits = {

        "stress":[
            "Take a 5 minute break from work",
            "Try slow deep breathing",
            "Stretch your shoulders and neck"
        ],

        "anxiety":[
            "Focus on slow breathing for 2 minutes",
            "Write down one thing worrying you",
            "Take a short walk"
        ],

        "sadness":[
            "Listen to a calming song",
            "Write one positive thought",
            "Reach out to someone you trust"
        ],

        "happiness":[
            "Write one gratitude note",
            "Share your positivity with someone",
            "Do something creative"
        ],

        "neutral":[
            "Take a mindful breath",
            "Drink some water and relax",
            "Pause for a short moment"
        ]
    }

    return random.choice(habits.get(emotion, habits["neutral"]))