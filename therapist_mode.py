def therapist_guide(emotion):

    if emotion == "stress":
        return {
            "title": "Stress Relief Exercise",
            "steps": [
                "Take a slow deep breath through your nose.",
                "Relax your shoulders and jaw.",
                "Focus on one small task you can complete right now."
            ]
        }

    elif emotion == "anxiety":
        return {
            "title": "Grounding Exercise",
            "steps": [
                "Look around and name 5 things you can see.",
                "Take 3 slow breaths.",
                "Remind yourself that this moment will pass."
            ]
        }

    elif emotion == "sadness":
        return {
            "title": "Emotional Support",
            "steps": [
                "Allow yourself to feel the emotion without judging it.",
                "Consider writing your thoughts in your journal.",
                "Reach out to someone you trust if possible."
            ]
        }

    elif emotion == "anger":
        return {
            "title": "Anger Release",
            "steps": [
                "Pause and take a slow breath.",
                "Relax your jaw and shoulders.",
                "Step away from the situation briefly."
            ]
        }

    else:
        return {
            "title": "Mindfulness Moment",
            "steps": [
                "Take a slow deep breath.",
                "Observe how your body feels.",
                "Focus on the present moment."
            ]
        }
    

#new one
import random

def therapist_response(emotion):

    responses = {

        "stress":[
        "It sounds like you're carrying a lot right now.",
        "Stress can feel overwhelming sometimes."
        ],

        "anxiety":[
        "Anxiety can make thoughts feel heavy.",
        "I hear that something is making you uneasy."
        ],

        "sadness":[
        "I'm really sorry you're feeling this way.",
        "It sounds like you're going through a difficult moment."
        ],

        "anger":[
        "That sounds frustrating.",
        "It seems something really bothered you."
        ],

        "happiness":[
        "That's wonderful to hear!",
        "I'm glad something made you feel good."
        ]
    }

    followups = [
        "Would you like to tell me more about it?",
        "What part of this situation feels hardest?",
        "When did you start feeling this way?"
    ]

    encouragement = [
        "You're not alone in this.",
        "It's okay to take things one step at a time.",
        "You're doing the right thing by talking about it."
    ]

    response = ""

    if emotion in responses:
        response += random.choice(responses[emotion]) + " "

    response += random.choice(followups) + " "

    response += random.choice(encouragement)

    return response