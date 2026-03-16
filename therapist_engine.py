def therapist_followup(emotion):

    flow = {

        "stress": [
            "It sounds like you're experiencing a lot of pressure.",
            "Would you like to talk about what is causing this stress?",
            "Sometimes taking a slow breath or a short pause can help reset your mind."
        ],

        "anxiety": [
            "Anxiety can feel overwhelming at times.",
            "Do you notice any particular thoughts triggering this feeling?",
            "Grounding techniques like slow breathing may help calm the mind."
        ],

        "sadness": [
            "I'm really sorry you're feeling this way.",
            "Would you like to share what has been weighing on your mind?",
            "Sometimes expressing feelings or writing them down can help lighten the emotional load."
        ],

        "anger": [
            "It sounds like something has made you upset.",
            "Do you want to talk about what happened?",
            "Taking a moment to pause before reacting can sometimes help bring clarity."
        ],

        "happiness": [
            "I'm glad you're feeling positive.",
            "What made this moment good for you?",
            "Noticing positive moments can help strengthen emotional wellbeing."
        ],

        "neutral": [
            "Thanks for sharing how you're feeling.",
            "Is there anything specific on your mind today?",
            "I'm here to listen whenever you'd like to talk."
        ]
    }

    return " ".join(flow.get(emotion, flow["neutral"]))