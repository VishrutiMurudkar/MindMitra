def get_personality_response(emotion, mode="auto"):

    responses = {

        "calm": {
            "stress": "Let's slow down together. Take a deep breath. I'm here with you.",
            "anxiety": "It's okay to feel anxious sometimes. Let's take things one step at a time.",
            "sadness": "I'm really sorry you're feeling this way. You are not alone.",
            "anger": "Strong emotions can be overwhelming. Let's pause and breathe for a moment.",
            "happiness": "That's wonderful to hear. I'm glad you're feeling good.",
            "neutral": "I'm here to listen. Tell me what's on your mind."
        },

        "motivational": {
            "stress": "You are stronger than this stress. Let's tackle things step by step.",
            "anxiety": "You've overcome difficult moments before. You can handle this too.",
            "sadness": "Even difficult days pass. Better moments will come again.",
            "anger": "Use this energy to reset and refocus.",
            "happiness": "Keep that positive energy going!",
            "neutral": "Let's turn today into a productive and positive one."
        },

        "friendly": {
            "stress": "That sounds stressful. Want to talk about what's causing it?",
            "anxiety": "I understand. Anxiety can feel heavy sometimes.",
            "sadness": "I'm here for you. You can share anything.",
            "anger": "Sounds frustrating. Let's figure it out together.",
            "happiness": "That's great! What made your day better?",
            "neutral": "I'm listening. What's going on?"
        }
    }

    # AUTO personality selection
    if mode == "auto":

        if emotion in ["stress", "anxiety"]:
            mode = "calm"

        elif emotion == "sadness":
            mode = "friendly"

        elif emotion == "anger":
            mode = "calm"

        elif emotion == "happiness":
            mode = "friendly"

        else:
            mode = "calm"

    return responses.get(mode, responses["calm"]).get(emotion, "I'm here to support you.")