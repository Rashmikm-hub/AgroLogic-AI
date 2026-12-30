import streamlit as st
from pathlib import Path

# Replace this import with your actual Prolog bridge function
# e.g., from backend.prolog_bridge import diagnose_crop, get_crops, get_symptoms

st.set_page_config(page_title="AgroLogic AI", page_icon="🌱", layout="centered")
st.title("AgroLogic AI")
st.write("Crop Disease Diagnosis using SWI-Prolog")

# Example UI layout (connect these to your backend functions)
crops = ["Tomato", "Chilli", "Rice", "Potato"]
selected_crop = st.selectbox("Select Crop", crops)

# Show crop image if it exists in frontend/images/
img_path = Path(__file__).parent / "frontend" / "images" / f"{selected_crop.lower()}.jpeg"
if img_path.exists():
    st.image(str(img_path), width=350)

# Placeholder symptoms list — replace with your get_symptoms(selected_crop)
symptoms = st.multiselect("Select Observed Symptoms", ["Yellow leaves", "Leaf spots", "Wilting", "Brown edges"])

if st.button("Run Diagnosis"):
    if not symptoms:
        st.warning("Please select at least one symptom.")
    else:
        # Call your Prolog diagnosis function here and display the result
        st.success(f"Running diagnosis for {selected_crop} with: {', '.join(symptoms)}")
