def recommend_music(emotion):

    if emotion in ["stress", "anxiety"]:
        return [
            "https://www.youtube.com/watch?v=inpok4MKVLM",
            "https://www.youtube.com/watch?v=2OEL4P1Rz04"
        ]

    elif emotion == "sadness":
        return [
            "https://www.youtube.com/watch?v=1ZYbU82GVz4"
        ]

    else:
        return []