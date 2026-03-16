def detect_burnout(message):

    message = message.lower()

    burnout_keywords = [
        "tired",
        "exhausted",
        "burnt out",
        "burnout",
        "overwhelmed",
        "can't focus",
        "no energy",
        "mentally tired"
    ]

    for word in burnout_keywords:
        if word in message:
            return True

    return False