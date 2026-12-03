import streamlit as st
import pandas as pd
import numpy as np
import joblib

# Load saved files
model = joblib.load("models/model.pkl")
columns = joblib.load("models/columns.pkl")
defaults = joblib.load("models/defaults.pkl")
options = joblib.load("models/options.pkl")

st.title("Used Phone Price Estimator")
st.write("Enter the phone details to get an estimated used price.")

# User inputs
brand = st.selectbox("Brand", options["brands"])
os_name = st.selectbox("Operating System", options["os"])
new_price = st.number_input("Price of the phone when new (euros)",
                            min_value=50.0, max_value=2000.0, value=300.0)
release_year = st.slider("Release year", 2013, 2020, 2018)
days_used = st.slider("Days used", 0, 1100, 300)
ram = st.selectbox("RAM (GB)", [2, 3, 4, 6, 8, 12], index=2)
memory = st.selectbox("Internal memory (GB)", [16, 32, 64, 128, 256, 512], index=2)
battery = st.number_input("Battery (mAh)", 500, 10000, 3000)
screen_size = st.number_input("Screen size (cm)", 5.0, 30.0, 13.0)
rear_cam = st.number_input("Rear camera (MP)", 0.0, 50.0, 13.0)
front_cam = st.number_input("Front camera (MP)", 0.0, 40.0, 5.0)
has_4g = st.checkbox("4G", value=True)
has_5g = st.checkbox("5G", value=False)

if st.button("Predict Price"):
    # start from a typical phone, then overwrite with user inputs
    row = pd.DataFrame([defaults])[columns]

    row["normalized_new_price"] = np.log(new_price)
    row["release_year"] = release_year
    row["days_used"] = days_used
    row["ram"] = ram
    row["internal_memory"] = memory
    row["battery"] = battery
    row["screen_size"] = screen_size
    row["rear_camera_mp"] = rear_cam
    row["front_camera_mp"] = front_cam
    row["4g"] = int(has_4g)
    row["5g"] = int(has_5g)

    # reset all brand and os dummy columns, then switch on the chosen ones
    for c in columns:
        if c.startswith("device_brand_") or c.startswith("os_"):
            row[c] = 0
    if f"device_brand_{brand}" in columns:
        row[f"device_brand_{brand}"] = 1
    if f"os_{os_name}" in columns:
        row[f"os_{os_name}"] = 1

    pred_log = model.predict(row)[0]
    price = np.exp(pred_log)

    st.success(f"Estimated used price: {price:.0f} euros")