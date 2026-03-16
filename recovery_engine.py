def get_recovery_plan(emotion):

    plans = {

        "stress": {
            "title": "2-Minute Stress Reset",
            "steps": [
                "Take a slow deep breath for 4 seconds",
                "Hold your breath for 3 seconds",
                "Release slowly for 5 seconds",
                "Relax your shoulders and neck"
            ]
        },

        "anxiety": {
            "title": "Quick Anxiety Grounding",
            "steps": [
                "Look around and name 3 things you see",
                "Take 3 slow deep breaths",
                "Focus on your feet touching the ground"
            ]
        },

        "sadness": {
            "title": "Mood Lift Exercise",
            "steps": [
                "Stand up and stretch your arms",
                "Take 3 slow breaths",
                "Think about one thing you are grateful for"
            ]
        },

        "anger": {
            "title": "Anger Release Technique",
            "steps": [
                "Pause and take a slow breath",
                "Relax your jaw and shoulders",
                "Step away from the situation briefly"
            ]
        }

    }

    return plans.get(emotion, None)