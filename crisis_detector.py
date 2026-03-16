def detect_crisis(message):

    message = message.lower()

    crisis_keywords = [
        "suicide",
        "kill myself",
        "end my life",
        "can't live",
        "want to die",
        "no reason to live",
        "life is pointless"
    ]

    for word in crisis_keywords:
        if word in message:
            return True

    return False