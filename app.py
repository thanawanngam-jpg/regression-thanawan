import streamlit as st
import pandas as pd
import pickle

# Step 1: Load the trained model
model_filename = "model-67130701903.pkl"
with open(model_filename, "rb") as file:
    model = pickle.load(file)

# App title
st.title("📈 Advertising Sales Prediction App")
st.write("This app predicts estimated **sales** based on advertising budget on YouTube, TikTok, and Instagram.")

# Step 2: Create user inputs
youtube = st.number_input("YouTube Budget ($)", min_value=0.0, value=50.0)
tiktok = st.number_input("TikTok Budget ($)", min_value=0.0, value=50.0)
instagram = st.number_input("Instagram Budget ($)", min_value=0.0, value=50.0)

# Step 3: Create DataFrame for prediction
new_data = pd.DataFrame({
    "youtube": [youtube],
    "tiktok": [tiktok],
    "instagram": [instagram]
})

# Prediction button
if st.button("Predict Sales"):
    prediction = model.predict(new_data)
    st.success(f"💰 Estimated Sales: {prediction[0]:.2f} units")

# Footer
st.write("---")
st.caption("Created by กระต่ายน้อย 🐰 | Powered by Streamlit & Scikit-learn")
