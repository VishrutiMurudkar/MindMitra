def recommend_music(emotion):
    e = (emotion or "").strip().lower()

    if e in ["stress", "stressed", "anxiety", "anxious", "fear", "overwhelmed"]:
        return [
            "https://www.youtube.com/watch?v=inpok4MKVLM",
            "https://www.youtube.com/watch?v=2OEL4P1Rz04",
            "https://www.youtube.com/watch?v=lFcSrYw-ARY",
        ]
    elif e in ["sadness", "sad", "depressed", "lonely", "grief", "tired"]:
        return [
            "https://www.youtube.com/watch?v=1ZYbU82GVz4",
            "https://www.youtube.com/watch?v=lTRiuFIWV54",
        ]
    elif e in ["anger", "angry", "frustrated", "irritated"]:
        return [
            "https://www.youtube.com/watch?v=2OEL4P1Rz04",
            "https://www.youtube.com/watch?v=1ZYbU82GVz4",
        ]
    elif e in ["happy", "joy", "excited", "calm", "grateful"]:
        return [
            "https://www.youtube.com/watch?v=jfKfPfyJRdk",
        ]
    else:
        return [
            "https://www.youtube.com/watch?v=2OEL4P1Rz04",
            "https://www.youtube.com/watch?v=1ZYbU82GVz4",
        ]
