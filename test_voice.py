import os
from voice_emotion_detector import detect_voice_emotion

audio_file = "temp_audio.wav"

if os.path.exists(audio_file):
    emotion = detect_voice_emotion(audio_file)
    print("VOICE EMOTION:", emotion)
else:
    print("Audio file not found")