def get_recommendations(emotion, trigger=None, trend=None):

    recommendations = []

    if emotion == "stress":
        recommendations = [
            "Try a short breathing exercise",
            "Break tasks into smaller steps",
            "Take a 5-minute mental break"
        ]

    elif emotion == "anxiety":
        recommendations = [
            "Practice slow breathing",
            "Try grounding techniques",
            "Focus on one small task"
        ]

    elif emotion == "sadness":
        recommendations = [
            "Consider journaling your thoughts",
            "Talk to someone you trust",
            "Take a walk outside"
        ]

    elif emotion == "anger":
        recommendations = [
            "Pause and take slow breaths",
            "Step away from the situation briefly",
            "Release tension with light physical activity"
        ]

    elif emotion == "happiness":
        recommendations = [
            "Keep doing what makes you feel good",
            "Share your positive moment with someone",
            "Reflect on what helped today"
        ]

    if trigger == "Academic Pressure":
        recommendations.append("Try planning your study schedule in small sessions")

    if trigger == "Work Stress":
        recommendations.append("Consider organizing tasks by priority")

    if trend and "increasing" in trend:
        recommendations.append("Consider taking longer relaxation breaks today")

    return recommendations