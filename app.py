
import streamlit as st
import cv2
import numpy as np
import os


from utils.ndvi import calculate_ndvi, ndvi_heatmap, ndvi_stress_map
from utils.normalize import normalize, confidence_percentage
from utils.report import generate_farmer_report
from utils.voice import generate_hindi_voice



from main_farmspectra_code import classify_stress
from drought import drought_score
from nutrient import nutrient_score



# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="FarmSpectra – Crop Stress Detection",
    layout="centered"
)

st.title("🌱 FarmSpectra – Crop Stress Detection System")


# ---------------- FILE UPLOAD ----------------
rgb_file = st.file_uploader("📷 Upload RGB Image", ["png", "jpg", "jpeg"])
nir_file = st.file_uploader("📡 Upload NIR Image", ["png", "jpg", "jpeg"])


# ---------------- PROCESSING ----------------
if rgb_file and nir_file:
    rgb = cv2.imdecode(
        np.frombuffer(rgb_file.read(), np.uint8),
        cv2.IMREAD_COLOR
    )
    nir = cv2.imdecode(
        np.frombuffer(nir_file.read(), np.uint8),
        cv2.IMREAD_GRAYSCALE
    )

    ndvi = calculate_ndvi(rgb, nir)
    ndvi_mean = float(ndvi.mean())

    # ---------------- FIELD SUMMARY ----------------
    status = classify_stress(ndvi_mean)

    st.markdown("## 🌾 Field Health Summary")

    if status == "Stressed":
        st.error("❌ Your field is under stress")
    else:
        st.success("✅ Your field is healthy")

    # ---------------- MAPS ----------------
    st.markdown("## 🗺️ Field Health Map")

    stress_fig, stress_map = ndvi_stress_map(ndvi)
    st.pyplot(stress_fig)

    # ---------------- AREA CALCULATION ----------------
    total_pixels = stress_map.size

    barren_pct = (stress_map == 0).sum() / total_pixels * 100
    severe_pct = (stress_map == 1).sum() / total_pixels * 100
    moderate_pct = (stress_map == 2).sum() / total_pixels * 100
    healthy_pct = (stress_map == 3).sum() / total_pixels * 100

    st.markdown("## 📊 How Your Land Is Doing")

    col1, col2 = st.columns(2)
    col1.metric("🌾 Healthy Area", f"{healthy_pct:.0f}%")
    col1.metric("⚠️ Needs Attention", f"{moderate_pct:.0f}%")
    col2.metric("❌ Serious Stress", f"{severe_pct:.0f}%")
    col2.metric("🟤 No Crop Area", f"{barren_pct:.0f}%")

    # ---------------- DIAGNOSIS ----------------
    if status == "Stressed":
        drought_val = normalize(drought_score(ndvi))
        nutrient_val = normalize(nutrient_score(ndvi))

        st.markdown("## 🔍 Why is this happening?")

        if drought_val > nutrient_val:
            main_issue = "Drought Stress (Water Shortage)"
            st.info("💧 Water shortage is the main issue affecting your crops.")
        else:
            main_issue = "Nutrient Deficiency"
            st.info("🧪 Lack of nutrients is affecting your crops.")

        # ---------------- CONFIDENCE ----------------
        confidence = confidence_percentage(drought_val, nutrient_val)

        st.markdown("## 🤝 How sure is this result?")
        if confidence > 20:
            st.success("🟢 High confidence")
        else:
            st.warning("🟡 Low confidence – try images from another date")

        st.progress(confidence / 100)

        # ---------------- ACTION ADVICE ----------------
        with st.expander("🧑‍🌾 What should I do now?"):
            if "Drought" in main_issue:
                st.markdown("""
                - 🚿 Improve irrigation coverage  
                - 🕒 Increase watering frequency  
                - 🌱 Avoid fertilizer until water stress reduces  
                """)
            else:
                st.markdown("""
                - 🧪 Conduct soil testing  
                - 🌾 Apply recommended fertilizer  
                - 🚫 Avoid over-watering  
                """)

        # ---------------- PDF DOWNLOAD ----------------
        st.markdown("## 📄 Download Report")

        if st.button("Download Farmer Report (PDF)"):
            report_path = "FarmSpectra_Report.pdf"

            generate_farmer_report(
                report_path,
                status,
                main_issue,
                healthy_pct,
                moderate_pct,
                severe_pct,
                barren_pct
            )

            with open(report_path, "rb") as f:
                st.download_button(
                    "⬇️ Click here to download",
                    f,
                    file_name="FarmSpectra_Report.pdf"
                )

      

# ---------------- HINDI VOICE EXPLANATION ----------------
st.markdown("## 🔊 हिंदी में सुनें (Listen in Hindi)")

if st.button("▶️ खेत की स्थिति सुनें"):
    audio_file = "farm_voice_hindi.mp3"

    generate_hindi_voice(
        audio_file,
        status,
        main_issue,
        healthy_pct,
        moderate_pct,
        severe_pct,
        barren_pct
    )

    audio_bytes = open(audio_file, "rb").read()
    st.audio(audio_bytes, format="audio/mp3")

