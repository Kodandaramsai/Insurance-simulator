import streamlit as st
import requests
from insurance_model import calculate_premium

st.markdown("Adjust the sliders and see your estimated premium in **Indian Rupees (₹)**.")

age = st.slider("Age", 18, 100, 30)
bmi = st.slider("BMI", 10.0, 45.0, 25.0)
smoker = st.radio("Do you smoke?", ("No", "Yes")) == "Yes"
gender = st.selectbox("Gender", ["male", "female"])
children = st.slider("Number of Children", 0, 5, 0)

premium_usd = calculate_premium(age, bmi, smoker, children, gender)

API_KEY = "72ca72ef386559025111bf9e"  # Replace with your actual API key
API_URL = f"https://v6.exchangerate-api.com/v6/{API_KEY}/pair/USD/INR"

try:
    response = requests.get(API_URL)
    data = response.json()

    if response.status_code == 200 and data["result"] == "success":
        rate = data["conversion_rate"]
        premium_inr = round(premium_usd * rate, 2)
        st.success(f"💰 Estimated Insurance Premium: ₹{premium_inr}")
    else:
        st.error("Failed to fetch conversion rate from API.")
except Exception as e:
    st.error("An error occurred while fetching exchange rate.")
    st.exception(e)
