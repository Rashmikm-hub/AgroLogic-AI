import streamlit as st
from pathlib import Path

st.set_page_config(page_title="AgroLogic AI", page_icon="🌱", layout="wide")

st.title("🌱 AgroLogic AI")
st.caption("Crop Disease Diagnosis using SWI-Prolog")

col1, col2 = st.columns([1, 1], gap="large")

with col1:
    crops = ["Tomato", "Chilli", "Rice", "Potato"]
    selected_crop = st.selectbox("Select Crop", crops)

    img_path = Path(__file__).parent / "frontend" / "images" / f"{selected_crop.lower()}.jpeg"
    if img_path.exists():
        st.image(str(img_path), use_container_width=True)

with col2:
    st.subheader("Symptom Checker")
    symptoms = st.multiselect(
        "Select Observed Symptoms",
        ["Yellow leaves", "Leaf spots", "Wilting", "Brown edges"]
    )
    if st.button("Run Diagnosis", type="primary", use_container_width=True):
        if not symptoms:
            st.warning("Please select at least one symptom.")
        else:
            st.success(f"Running diagnosis for **{selected_crop}** with: {', '.join(symptoms)}")
