import streamlit as st
import pandas as pd
import joblib
import streamlit as st

if not st.session_state.get("logged_in", False):
    st.warning("Please login to access crop prediction.")
    st.switch_page("login.py")

st.set_page_config(page_title="Crop Yield Prediction")

model = joblib.load("crop_model.pkl")

st.title("ML-Based Crop Yield Prediction System")
st.write("Enter agricultural details to estimate crop yield.")

crop = st.selectbox(
    "Select Crop",
    ["Paddy", "Wheat", "Maize", "Cotton"]
)

rainfall = st.number_input(
    "Rainfall (mm)", min_value=0.0, value=800.0
)

temperature = st.number_input(
    "Average Temperature (°C)",
    min_value=-10.0, max_value=60.0, value=27.0
)

soil_ph = st.number_input(
    "Soil pH", min_value=0.0, max_value=14.0, value=6.5
)

area = st.number_input(
    "Land Area (hectares)", min_value=0.01, value=1.0
)

if st.button("Predict Crop Yield"):
    inputs = pd.DataFrame([{
        "crop": crop,
        "rainfall_mm": rainfall,
        "avg_temp_c": temperature,
        "soil_ph": soil_ph,
        "area_hectares": area
    }])

    yield_per_hectare = max(
        0, float(model.predict(inputs)[0])
    )
    total_production = yield_per_hectare * area

    st.success(
        f"Estimated yield: {yield_per_hectare:.2f} "
        "tonnes per hectare"
    )

    st.info(
        f"Estimated total production: "
        f"{total_production:.2f} tonnes"
    )

    st.caption(
        "This is an estimate based on the training data, "
        "not a guarantee of actual harvest."
    )