CRISIS_PHRASES = [
    "suicide", "suicidal", "kill myself", "end my life", "end it all",
    "take my own life", "want to die", "wanna die", "better off dead",
    "no reason to live", "can't live", "cant live", "life is pointless",
    "don't want to live", "dont want to live", "don't want to be alive",
    "dont want to be alive", "hurt myself", "harm myself", "self harm",
    "self-harm",
]


def detect_crisis(message):
    if not message:
        return False
    message = message.lower().replace("’", "'")
    return any(phrase in message for phrase in CRISIS_PHRASES)
