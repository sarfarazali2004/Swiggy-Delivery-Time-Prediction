import streamlit as st
import pickle
import pandas as pd

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Swiggy Delivery Time Prediction",
    page_icon="🍔",
    layout="wide"
)

# --------------------------------------------------
# Custom CSS
# --------------------------------------------------
st.markdown("""
<style>

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 700;
    margin-bottom: 35px;
}

.section-title {
    text-align: center;
    font-size: 26px;
    font-weight: 600;
    margin-bottom: 25px;
}

.predict-box {
    text-align: center;
    margin-top: 30px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# Load Model
# --------------------------------------------------
with open(
    r"C:\Users\syedm\OneDrive\Desktop\Swiggy Project\swiggy_model.pkl",
    "rb"
) as file:
    model = pickle.load(file)


# --------------------------------------------------
# Main Title
# --------------------------------------------------
st.markdown(
    '<div class="main-title">🍔 Swiggy Delivery Time Prediction</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# Create Three Columns
# --------------------------------------------------
col1, col2, col3 = st.columns(3, gap="large")


# ==================================================
# COLUMN 1 - DELIVERY PARTNER DETAILS
# ==================================================

with col1:

    st.markdown(
        '<div class="section-title">🚴 Delivery Partner Details</div>',
        unsafe_allow_html=True
    )

    age = st.number_input(
        "Age",
        min_value=18,
        max_value=60,
        value=25
    )

    ratings = st.slider(
        "Rating",
        min_value=1.0,
        max_value=5.0,
        value=4.5,
        step=0.1
    )

    vehicle_condition = st.number_input(
        "Vehicle Condition",
        min_value=0,
        max_value=3,
        value=2
    )

    multiple_deliveries = st.number_input(
        "Multiple Deliveries",
        min_value=0,
        max_value=5,
        value=1
    )


# ==================================================
# COLUMN 2 - ORDER DETAILS
# ==================================================

with col2:

    st.markdown(
        '<div class="section-title">📦 Order Details</div>',
        unsafe_allow_html=True
    )

    order_day = st.number_input(
        "Order Day",
        min_value=1,
        max_value=31,
        value=15
    )

    order_month = st.number_input(
        "Order Month",
        min_value=1,
        max_value=12,
        value=7
    )

    order_day_of_week = st.selectbox(
        "Day of Week",
        [
            "monday",
            "tuesday",
            "wednesday",
            "thursday",
            "friday",
            "saturday",
            "sunday"
        ]
    )

    order_time_of_day = st.selectbox(
        "Time of Day",
        [
            "morning",
            "afternoon",
            "evening",
            "night",
            "after_midnight"
        ]
    )

    is_weekend = st.selectbox(
        "Weekend",
        [0, 1]
    )

    pickup_time_minutes = st.number_input(
        "Pickup Time (minutes)",
        min_value=0,
        max_value=60,
        value=15
    )

    order_time_hour = st.number_input(
        "Order Hour",
        min_value=0,
        max_value=23,
        value=14
    )


# ==================================================
# COLUMN 3 - GEOGRAPHICAL DETAILS
# ==================================================

with col3:

    st.markdown(
        '<div class="section-title">📍 Geographical Details</div>',
        unsafe_allow_html=True
    )

    distance = st.number_input(
        "Distance (km)",
        min_value=0.0,
        max_value=50.0,
        value=5.0,
        step=0.1
    )

    weather = st.selectbox(
        "Weather",
        [
            "sunny",
            "stormy",
            "sandstorms",
            "cloudy",
            "fog",
            "windy"
        ]
    )

    city_name = st.selectbox(
        "City",
        [
            "HYD",
            "CHEN",
            "BANG"
        ]
    )

    traffic = st.selectbox(
        "Traffic",
        [
            "low",
            "medium",
            "high",
            "jam"
        ]
    )


# ==================================================
# PREDICTION BUTTON
# ==================================================

st.markdown("<br>", unsafe_allow_html=True)

button_col1, button_col2, button_col3 = st.columns([1, 2, 1])

with button_col2:

    predict = st.button(
        "🔮 Predict Delivery Time",
        use_container_width=True
    )


# ==================================================
# PREDICTION
# ==================================================

if predict:

    input_df = pd.DataFrame({

        "age": [age],

        "ratings": [ratings],

        "vehicle_condition": [vehicle_condition],

        "multiple_deliveries": [multiple_deliveries],

        "order_day": [order_day],

        "order_month": [order_month],

        "order_day_of_week": [order_day_of_week],

        "order_time_of_day": [order_time_of_day],

        "is_weekend": [is_weekend],

        "pickup_time_minutes": [pickup_time_minutes],

        "order_time_hour": [order_time_hour],

        "distance": [distance],

        "weather": [weather],

        "city_name": [city_name],

        "traffic": [traffic]
    })


    # Make Prediction
    prediction = model.predict(input_df)


    # Display Result
    st.markdown("<br>", unsafe_allow_html=True)

    st.success(
        f"🚚 Estimated Delivery Time: {prediction[0]:.2f} minutes"
    )