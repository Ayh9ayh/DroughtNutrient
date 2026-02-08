from gtts import gTTS
import os

def generate_hindi_voice(
    filename,
    field_status,
    main_issue,
    healthy_pct,
    moderate_pct,
    severe_pct,
    barren_pct
):
    """
    Generate farmer-friendly Hindi voice explanation
    """

    if field_status == "Stressed":
        status_text = "आपका खेत तनाव में है।"
    else:
        status_text = "आपका खेत स्वस्थ है।"

    issue_text = (
        "मुख्य समस्या पानी की कमी है।"
        if "Drought" in main_issue
        else "मुख्य समस्या पोषक तत्वों की कमी है।"
    )

    summary_text = (
        f"आपके खेत का विश्लेषण पूरा हो गया है। "
        f"{status_text} "
        f"{issue_text} "
        f"लगभग {healthy_pct:.0f} प्रतिशत क्षेत्र स्वस्थ है। "
        f"{moderate_pct:.0f} प्रतिशत क्षेत्र को ध्यान देने की आवश्यकता है। "
        f"{severe_pct:.0f} प्रतिशत क्षेत्र गंभीर तनाव में है। "
        f"{barren_pct:.0f} प्रतिशत क्षेत्र में फसल नहीं है। "
    )

    tts = gTTS(text=summary_text, lang="hi")
    tts.save(filename)

    return filename
