import random

def generate_response(emotion):

    responses = {

        "stress": [
            "It sounds like you're under a lot of pressure right now.",
            "Stress can feel overwhelming sometimes.",
            "It seems like things might be weighing on your mind."
        ],

        "anxiety": [
            "Anxiety can make situations feel more intense.",
            "It sounds like you're feeling a bit anxious.",
            "You're not alone in feeling anxious sometimes."
        ],

        "sadness": [
            "I'm really sorry you're feeling this way.",
            "Sadness can be very heavy to carry.",
            "I'm here to listen if you want to share more."
        ],

        "anger": [
            "It sounds like something frustrated you.",
            "Anger can build up when things feel unfair.",
            "Taking a moment to breathe might help release some tension."
        ],

        "happiness": [
            "That's wonderful to hear!",
            "I'm glad you're feeling good today.",
            "It's great that you're experiencing positive moments."
        ],

        "neutral": [
            "Thank you for sharing that with me.",
            "I'm here to listen.",
            "Tell me more about how you're feeling."
        ]

    }

    return random.choice(responses.get(emotion, responses["neutral"]))