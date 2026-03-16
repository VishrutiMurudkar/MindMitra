def fuse_emotions(text_emotion=None, voice_emotion=None, face_emotion=None, typing_state=None):

    weights = {
        "text": 0.4,
        "voice": 0.25,
        "face": 0.25,
        "typing": 0.1
    }

    emotion_scores = {}

    # Text emotion
    if text_emotion:
        emotion_scores[text_emotion] = emotion_scores.get(text_emotion, 0) + weights["text"]

    # Voice emotion
    if voice_emotion:
        emotion_scores[voice_emotion] = emotion_scores.get(voice_emotion, 0) + weights["voice"]

    # Face emotion
    if face_emotion:
        emotion_scores[face_emotion] = emotion_scores.get(face_emotion, 0) + weights["face"]

    # Typing stress override
    if typing_state == "stress":
        emotion_scores["stress"] = emotion_scores.get("stress", 0) + weights["typing"]

    if not emotion_scores:
        return "neutral"

    final_emotion = max(emotion_scores, key=emotion_scores.get)

    return final_emotion

    print("Emotion scores:", emotion_scores)