def detect_trigger(message):

    academic_words = ["exam","assignment","study","college","marks"]
    work_words = ["job","deadline","boss","meeting"]
    relationship_words = ["relationship","breakup","partner"]

    message = message.lower()

    for w in academic_words:
        if w in message:
            return "Academic Pressure"

    for w in work_words:
        if w in message:
            return "Work Stress"

    for w in relationship_words:
        if w in message:
            return "Relationship Conflict"

    return None