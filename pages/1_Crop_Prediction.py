import streamlit as st

if not st.session_state.get("logged_in", False):
    st.warning("Please login first.")
    st.switch_page("login.py")
    
import streamlit as st
import pandas as pd
import joblib
st.set_page_config(page_title="Crop Yield Prediction")




# Agricultural background
st.markdown("""
<style>
.stApp {
    background:
        linear-gradient(
            rgba(12, 45, 20, 0.55),
            rgba(12, 45, 20, 0.65)
        ),
        url("https://images.unsplash.com/photo-1500382017468-9049fed747ef");

    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

h1, h2, h3 {
    color: white !important;
}

.stApp p,
.stApp label {
    color: white;
}

.crop-details {
    background: rgba(255, 255, 255, 0.90);
    padding: 20px;
    border-radius: 15px;
    margin-top: 20px;
    box-shadow: 0 5px 20px rgba(0, 0, 0, 0.2);
}

.crop-details h3,
.crop-details p {
    color: #185c37 !important;
}
</style>
""", unsafe_allow_html=True)



model = joblib.load("crop_model.pkl")

st.title("ML-Based Crop Yield Prediction System")


st.info(
    "Enter the agricultural details below "
    "to predict crop yield."
)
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