import random

def get_coping_technique(emotion):

    techniques = {

        "stress": [
            "Stress Reset Technique:\n• Pause for a moment\n• Take 5 slow deep breaths\n• Relax your shoulders\n• Focus on one small next step"
        ],

        "anxiety": [
            "2-Minute Anxiety Reset:\n• Sit comfortably\n• Inhale for 4 seconds\n• Hold for 2 seconds\n• Exhale for 6 seconds\n• Repeat 5 times"
        ],

        "sadness": [
            "Mood Lift Technique:\n• Step outside for fresh air\n• Move your body for 2 minutes\n• Think of one small positive thing today"
        ],

        "anger": [
            "Anger Release Technique:\n• Pause and take a slow breath\n• Relax your jaw and shoulders\n• Step away from the situation briefly"
        ]

    }

    if emotion in techniques:
        return random.choice(techniques[emotion])

    return None