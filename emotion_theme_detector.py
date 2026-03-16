def detect_emotional_theme(message):

    message = message.lower()

    themes = {
        "academic stress": ["exam","study","assignment","college","marks","result"],
        "work pressure": ["deadline","boss","office","project","meeting"],
        "relationship stress": ["breakup","relationship","partner","love","fight"],
        "family pressure": ["family","parents","expectations","home"],
        "sleep issues": ["sleep","insomnia","tired","night","rest"]
    }

    for theme, keywords in themes.items():
        for word in keywords:
            if word in message:
                return theme

    return None