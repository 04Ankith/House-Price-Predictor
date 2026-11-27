import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Configure the webpage
st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠",
    layout="centered"
)

# Get the project directory
BASE_DIR = Path(__file__).resolve().parent

# Load the saved model
MODEL_PATH = BASE_DIR / "models" / "linear_regression_model.pkl"

@st.cache_resource
def load_model():
    if not MODEL_PATH.exists():
        st.error("Model file not found. Please check the models folder.")
        st.stop()
    return joblib.load(MODEL_PATH)

model = load_model()


st.title("🏠 House Price Predictor")

st.write(
    "Enter the details of your house below "
    "to get an estimated selling price."
)

st.divider()

with st.form("house_details_form"):

    st.subheader("House Details")

    # Numerical inputs
    area = st.number_input(
        "Area (sq. ft.)",
        min_value=1,
        value=1000,
        step=100
    )

    col1, col2 = st.columns(2)

    with col1:
        bedrooms = st.number_input(
            "Bedrooms",
            min_value=0,
            value=3,
            step=1
        )

        bathrooms = st.number_input(
            "Bathrooms",
            min_value=0,
            value=2,
            step=1
        )

        stories = st.number_input(
            "Stories",
            min_value=0,
            value=2,
            step=1
        )

    with col2:
        parking = st.number_input(
            "Parking spaces",
            min_value=0,
            value=1,
            step=1
        )

    st.divider()

    # Categorical inputs
    st.subheader("Additional Features")

    col3, col4 = st.columns(2)

    with col3:
        mainroad = st.selectbox(
            "Main road access",
            ["yes", "no"]
        )

        guestroom = st.selectbox(
            "Guestroom",
            ["yes", "no"]
        )

        basement = st.selectbox(
            "Basement",
            ["yes", "no"]
        )

        hotwaterheating = st.selectbox(
            "Hot water heating",
            ["yes", "no"]
        )

    with col4:
        airconditioning = st.selectbox(
            "Air conditioning",
            ["yes", "no"]
        )

        prefarea = st.selectbox(
            "Preferred area",
            ["yes", "no"]
        )

        furnishingstatus = st.selectbox(
            "Furnishing status",
            ["furnished", "semi-furnished", "unfurnished"]
        )

    submit_button = st.form_submit_button(
        "Predict House Price"
    )

if submit_button:

    input_data = pd.DataFrame([{
        "area": area,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "stories": stories,
        "mainroad": mainroad,
        "guestroom": guestroom,
        "basement": basement,
        "hotwaterheating": hotwaterheating,
        "airconditioning": airconditioning,
        "parking": parking,
        "prefarea": prefarea,
        "furnishingstatus": furnishingstatus
    }])

    # Make prediction
    prediction = model.predict(input_data)

    predicted_price = prediction[0]

    st.success("Prediction completed!")

    st.metric(
        label="Estimated House Price",
        value=f"{predicted_price:,.0f}"
    )