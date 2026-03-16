from database import analyze_mood

def generate_self_reflection():

    summary, most_common = analyze_mood()

    reflection = ""

    if most_common == "stress":
        reflection = "You often experience stress in recent interactions."

    elif most_common == "sadness":
        reflection = "Your conversations suggest emotional fatigue."

    elif most_common == "anxiety":
        reflection = "Anxiety appears frequently in your emotional patterns."

    elif most_common == "happiness":
        reflection = "Your emotional pattern shows a generally positive balance."

    else:
        reflection = "Your emotional profile appears stable."

    return reflection