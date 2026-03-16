from database import get_recent_memory

def analyze_triggers():

    triggers = {
        "exam":0,
        "work":0,
        "family":0,
        "relationship":0
    }

    memory = get_recent_memory()

    if not memory:
        return triggers

    text = memory.lower()

    if "exam" in text:
        triggers["exam"] += 1

    if "work" in text:
        triggers["work"] += 1

    if "family" in text:
        triggers["family"] += 1

    if "relationship" in text:
        triggers["relationship"] += 1

    return triggers