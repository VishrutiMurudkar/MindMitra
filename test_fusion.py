from emotion_fusion import fuse_emotions

emotion = fuse_emotions(
    text_emotion="sad",
    voice_emotion="neutral",
    face_emotion="sad",
    typing_state=None
)

print("FINAL EMOTION:", emotion)