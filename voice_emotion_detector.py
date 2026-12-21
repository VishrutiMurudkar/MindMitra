import librosa
import numpy as np

def detect_voice_emotion(audio_path):

    y, sr = librosa.load(audio_path)

    energy = np.mean(librosa.feature.rms(y=y))
    pitch = np.mean(librosa.yin(y, fmin=50, fmax=300))

    if energy > 0.1 and pitch > 200:
        return "stress"

    if pitch < 120:
        return "sadness"

    if energy < 0.05:
        return "calm"

    return "neutral"