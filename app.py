import streamlit as st
import pandas as pd
import pickle

# 1. Load the model and translator dictionary
with open("crop_prediction_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("label_mapping.pkl", "rb") as f:
    label_mapping = pickle.load(f)

# 2. Dashboard Layout Setup
st.set_page_config(page_title="PakAgri Precision Portal", page_icon="🌾", layout="centered")

st.title("🌾 PakAgri Precision Crop System")
st.write("Enter the raw soil and weather metrics below to predict the most optimal crop.")
st.markdown("---")

# 3. User Input Fields
col1, col2 = st.columns(2)

with col1:
    n = st.number_input("Nitrogen (N) Level", min_value=0, max_value=200, value=90)
    p = st.number_input("Phosphorus (P) Level", min_value=0, max_value=200, value=42)
    k = st.number_input("Potassium (K) Level", min_value=0, max_value=200, value=43)
    ph = st.slider("Soil pH Level", min_value=3.0, max_value=10.0, value=6.5, step=0.1)

with col2:
    temp = st.number_input("Temperature (°C)", min_value=0.0, max_value=60.0, value=25.0)
    humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=80.0)
    rainfall = st.number_input("Rainfall (mm)", min_value=0.0, max_value=500.0, value=200.0)

st.markdown("---")

# 4. Trigger Prediction Loop
if st.button("🔮 Predict Best Crop", type="primary"):
    # Group inputs in exact order: ['N','P','K','temperature','humidity','ph','rainfall']
    raw_features = [[n, p, k, temp, humidity, ph, rainfall]]
    
    # Model generates numeric prediction code
    numeric_prediction = model.predict(raw_features)
    
    # Decode the number back to real crop string name
    recommended_crop = label_mapping[numeric_prediction[0]]
    
    # Show successful output
    st.success(f"🥇 Optimal crop choice detected: **{recommended_crop.upper()}**")
