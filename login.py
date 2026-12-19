
import streamlit as st

# Configure the page
st.set_page_config( 

    page_title="Crop Yield Prediction System",
    page_icon="🌾",
    layout="centered"
)



# Background image and styling

st.markdown("""
<style>

/* Full-screen agricultural background */
.stApp {
    background:
        linear-gradient(
            rgba(10, 35, 20, 0.35),
            rgba(10, 35, 20, 0.45)
        ),
        url("https://images.unsplash.com/photo-1500382017468-9049fed747ef");

    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    background-attachment: fixed;
}

/* Center the application content */
.block-container {
    padding-top: 3rem;
    padding-bottom: 3rem;
    max-width: 850px;
}

/* Project heading */
h1, h2, h3 {
    color: white !important;
    text-align: center;
    text-shadow: 1px 2px 5px #183b20;
}

/* Supporting text */
.stApp p,
.stApp label {
    color: white;
    font-weight: 500;
}

/* Text input fields */
.stTextInput input,
.stTextInput input:focus {
    background-color: rgba(255, 255, 255, 0.95);
    color: #173b22;
    border: 2px solid #b7d9b5;
    border-radius: 10px;
}

/* Login and register buttons */
.stButton > button,
.stFormSubmitButton > button {
    background-color: #238344;
    color: white;
    border: none;
    border-radius: 10px;
    width: 100%;
    min-height: 45px;
    font-weight: bold;
}

/* Button hover */
.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background-color: #14552b;
    color: white;
    border: 1px solid white;
}

/* Form background: transparent */
div[data-testid="stForm"] {
    background-color: rgba(255, 255, 255, 0.10);
    padding: 25px;
    border: 1px solid rgba(255, 255, 255, 0.55);
    border-radius: 18px;
    backdrop-filter: blur(5px);
}

/* Remove the default top decoration */
[data-testid="stHeader"] {
    background-color: transparent;
}

/* Mobile responsiveness */
@media (max-width: 768px) {
    .block-container {
        padding: 1rem;
    }
}

</style>
""", unsafe_allow_html=True)



# Initialize login session
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# Display the login page
st.title("🌾 Crop Yield Prediction System")
st.subheader("User Login")

st.write("Login to access the crop yield prediction system.")

# Login form

st.title("🌾 Crop Yield Prediction System")

st.subheader("Smart Agriculture Using Machine Learning")

st.write(
    "Predict crop yield using machine learning "
    "and make better agricultural decisions."
)


st.divider()


with st.form("login_form"):
    username = st.text_input("Username")
    password = st.text_input(
        "Password",
        type="password"
    )

    login_button = st.form_submit_button("Login")

# Verify credentials
if login_button:
    if username == "admin" and password == "admin123":

        st.session_state.logged_in = True

        st.success("Login successful!")

        # Navigate to the prediction page
        st.switch_page("pages/1_Crop_Prediction.py")

    else:
        st.error("Invalid username or password.")

# Display information
st.caption("ML-Based Crop Yield Prediction System")

