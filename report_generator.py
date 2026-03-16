from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def generate_pdf(summary, score, insight):

    filename = "weekly_report.pdf"

    c = canvas.Canvas(filename, pagesize=letter)

    c.setFont("Helvetica", 14)
    c.drawString(100, 750, "Mind Mitra Weekly Wellness Report")

    c.setFont("Helvetica", 12)

    c.drawString(100, 700, f"Mood Score: {score}/10")

    c.drawString(100, 660, "Emotion Summary:")

    y = 640
    for emotion, count in summary.items():
        c.drawString(120, y, f"{emotion.capitalize()}: {count}")
        y -= 20

    c.drawString(100, 560, "AI Insight:")
    c.drawString(120, 540, insight)

    c.save()

    return filename