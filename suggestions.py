def get_suggestions(emotion):

    if emotion == "stress":
        return [
            "Try a 2 minute breathing exercise",
            "Take a short walk",
            "Drink water and relax your shoulders"
        ]

    if emotion == "anxiety":
        return [
            "Try the 5-4-3-2-1 grounding technique",
            "Take slow deep breaths",
            "Write your thoughts in a journal"
        ]

    if emotion == "sadness":
        return [
            "Listen to calming music",
            "Talk to someone you trust",
            "Write one thing you are grateful for"
        ]

    if emotion == "anger":
        return [
            "Take 10 deep breaths",
            "Step away for a few minutes",
            "Release tension with a short walk"
        ]

    if emotion == "happiness":
        return [
            "That's wonderful! Keep doing what makes you happy",
            "Write today's positive moment in a journal",
            "Share positivity with someone"
        ]

    return [
        "Take a short break",
        "Drink water",
        "Stretch your body"
    ]