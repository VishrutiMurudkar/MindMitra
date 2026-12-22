def detect_voice_emotion(audio_path):
    try:
        import librosa, numpy as np
        y, sr = librosa.load(audio_path, sr=None)
        energy = float(np.mean(librosa.feature.rms(y=y)))
        if energy > 0.08:
            return 'stress'
        elif energy < 0.02:
            return 'sadness'
        return 'neutral'
    except Exception:
        return 'neutral'
