import streamlit as st
import pickle
import pandas as pd

# ==============================
# Load trained Random Forest model
# ==============================
model = pickle.load(open("rf_model.pkl", "rb"))

st.set_page_config(page_title="Credit Card Fraud Detection", layout="wide")
st.title("💳 Credit Card Fraud Detection (Random Forest)")
st.write("Enter PCA-based transaction features (V1 to V28)")

# ==============================
# Input fields
# ==============================
cols = st.columns(4)
inputs = {}

for i in range(1, 29):
    with cols[(i - 1) % 4]:
        inputs[f"V{i}"] = st.number_input(f"V{i}", value=0.0)

# Convert inputs to DataFrame
input_df = pd.DataFrame([inputs])

# ==============================
# Prediction
# ==============================
if st.button("🔍 Predict"):
    prediction = model.predict(input_df)

    if prediction[0] == 1:
        st.error("⚠️ Fraud Transaction Detected")
    else:
        st.success("✅ Normal Transaction")
