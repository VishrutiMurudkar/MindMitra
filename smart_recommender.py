from recommendations import get_recommendations

def generate_smart_recommendations(emotion, context=None, trigger=None):

    suggestions = []

    # base emotion suggestions
    base = get_recommendations(emotion)

    if base:
        suggestions.extend(base)

    # context based suggestions
    if context == "academic":

        suggestions.append("Try a short 5 minute study break.")

        suggestions.append("Break your study into smaller tasks.")

    elif context == "work":

        suggestions.append("Try a quick productivity reset.")

        suggestions.append("Step away from the screen for a moment.")

    elif context == "relationship":

        suggestions.append("Consider expressing your thoughts calmly.")

    elif context == "family":

        suggestions.append("Family expectations can feel heavy. Take a moment for yourself.")

    # trigger based suggestions
    if trigger:

        suggestions.append("It seems something specific triggered this emotion.")

        suggestions.append("Try reflecting on what caused this feeling.")

    return suggestions[:5]