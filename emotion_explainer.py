def explain_emotion(emotion):

    explanations = {

        "stress": "Your message suggests you might be feeling pressure or tension from responsibilities.",

        "anxiety": "Your words indicate feelings of worry or nervousness about a situation.",

        "sadness": "Your message shows signs of emotional heaviness or sadness.",

        "anger": "Your message suggests frustration or irritation about something.",

        "happiness": "Your message reflects positive or happy emotions.",

        "neutral": "Your message seems emotionally balanced."
    }

    return explanations.get(emotion, "")