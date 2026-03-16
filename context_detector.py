def detect_context(message):

    message = message.lower()

    if "exam" in message or "study" in message or "assignment" in message:
        return "academic"

    elif "work" in message or "job" in message or "deadline" in message:
        return "work"

    elif "family" in message or "parents" in message:
        return "family"

    elif "relationship" in message or "partner" in message:
        return "relationship"

    else:
        return None