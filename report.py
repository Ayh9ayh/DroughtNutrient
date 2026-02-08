from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def generate_farmer_report(
    filename,
    field_status,
    main_issue,
    healthy_pct,
    moderate_pct,
    severe_pct,
    barren_pct
):
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4

    # Title
    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, height - 50, "FarmSpectra – Crop Health Report")

    # Summary
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 100, f"Field Status: {field_status}")
    c.drawString(50, height - 130, f"Main Issue Detected: {main_issue}")

    # Area summary
    c.drawString(50, height - 180, "Land Condition Summary:")
    c.drawString(70, height - 210, f"Healthy Area: {healthy_pct:.0f}%")
    c.drawString(70, height - 235, f"Needs Attention: {moderate_pct:.0f}%")
    c.drawString(70, height - 260, f"Serious Stress: {severe_pct:.0f}%")
    c.drawString(70, height - 285, f"No Crop Area: {barren_pct:.0f}%")

    # Recommendation
    c.drawString(50, height - 340, "Recommended Action:")
    if "Drought" in main_issue:
        c.drawString(70, height - 370, "• Improve irrigation and watering frequency")
    else:
        c.drawString(70, height - 370, "• Apply recommended fertilizer after soil test")

    c.save()
