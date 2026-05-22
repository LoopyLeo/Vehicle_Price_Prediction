import streamlit as st
import pickle
import pandas as pd
from datetime import datetime

model = pickle.load(open("model.pkl", "rb"))

st.title("🚗 Vehicle Price Prediction")

make = st.text_input("Make")
model_name = st.text_input("Model")
year = st.number_input("Year", 2000, 2025)
mileage = st.number_input("Mileage")
fuel = st.selectbox("Fuel", ["Gasoline", "Diesel"])
transmission = st.selectbox("Transmission", ["Automatic", "Manual"])
trim = st.text_input("Trim")
body = st.selectbox("Body", ["Sedan", "SUV", "Hatchback"])
doors = st.number_input("Doors", 2, 6)
exterior_color = st.text_input("Exterior Color")
interior_color = st.text_input("Interior Color")
drivetrain = st.selectbox("Drivetrain", ["Front-wheel Drive", "Rear-wheel Drive"])
cylinders = st.number_input("Cylinders", 2, 12)

vehicle_age = datetime.now().year - year

if st.button("Predict Price"):

    input_df = pd.DataFrame({
        "year": [year],
        "cylinders": [cylinders],
        "mileage": [mileage],
        "doors": [doors],
        "vehicle_age": [vehicle_age],
        "make": [make],
        "model": [model_name],
        "fuel": [fuel],
        "transmission": [transmission],
        "trim": [trim],
        "body": [body],
        "exterior_color": [exterior_color],
        "interior_color": [interior_color],
        "drivetrain": [drivetrain]
    })

    prediction = model.predict(input_df)

    prediction_usd = prediction[0]
prediction_inr = prediction_usd * 83   # USD → INR

st.success(f"Estimated Price: ₹ {prediction_inr:,.2f}")