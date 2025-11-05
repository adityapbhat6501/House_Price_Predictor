import streamlit as st
import pandas as pd
import joblib

# ---- Load Model and Features ----
model = joblib.load("house_price_model.pkl")
feature_columns = joblib.load("feature_columns.pkl")

# ---- Page Configuration ----
st.set_page_config(
    page_title="🏠 Ames House Price Predictor",
    page_icon="🏡",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ---- CSS Styling for hover effects ----
st.markdown(
    """
    <style>
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 8px;
        padding: 10px 20px;
        font-size: 16px;
        transition: transform 0.2s;
    }
    .stButton>button:hover {
        transform: scale(1.05);
        background-color: #45a049;
        cursor: pointer;
    }
    .input-box {
        padding: 10px;
        border-radius: 8px;
        background-color: #f0f2f6;
    }
    </style>
    """, unsafe_allow_html=True
)

# ---- Title ----
st.title("🏠 Ames House Price Predictor")
st.subheader("Predict house prices in Indian Rupees 🇮🇳")
st.write("Enter the key house features below:")

# ---- Indian Rupee Formatter ----
def format_inr(number):
    num_str = str(int(number))
    if len(num_str) <= 3:
        return num_str
    else:
        last3 = num_str[-3:]
        rest = num_str[:-3]
        rest = list(rest)
        rest.reverse()
        grouped = [rest[i:i+2] for i in range(0, len(rest), 2)]
        grouped = [''.join(g)[::-1] for g in grouped]
        grouped.reverse()
        return ','.join(grouped) + ',' + last3

# ---- User Inputs ----
st.markdown("### House Features", unsafe_allow_html=True)
ms_subclass = st.slider("MS Subclass", min_value=20, max_value=190, value=60, step=10)
lot_area = st.number_input("Lot Area (sq ft)", min_value=500, max_value=20000, value=8000, step=100)
overall_qual = st.slider("Overall Quality", min_value=1, max_value=10, value=5)
overall_cond = st.slider("Overall Condition", min_value=1, max_value=10, value=5)
year_built = st.number_input("Year Built", min_value=1870, max_value=2025, value=2000)
full_bath = st.slider("Full Bath", min_value=0, max_value=5, value=2)
garage_cars = st.slider("Garage Cars", min_value=0, max_value=5, value=2)
fireplaces = st.slider("Fireplaces", min_value=0, max_value=5, value=1)

# ---- Create Input DataFrame ----
input_dict = {
    'MS_SUBCLASS': [ms_subclass],
    'LOT_AREA': [lot_area],
    'OVERALL_QUAL': [overall_qual],
    'OVERALL_COND': [overall_cond],
    'YEAR_BUILT': [year_built],
    'FULL_BATH': [full_bath],
    'GARAGE_CARS': [garage_cars],
    'FIREPLACES': [fireplaces]
}

input_data = pd.DataFrame(input_dict)

# Add missing columns from training features (set to 0)
for col in feature_columns:
    if col not in input_data.columns:
        input_data[col] = 0

# Reorder columns to match training data
input_data = input_data[feature_columns]

# ---- Prediction Button ----
if st.button("Predict Sale Price"):
    prediction = model.predict(input_data)
    usd_to_inr = 83
    pred_inr = prediction[0] * usd_to_inr
    pred_inr_str = format_inr(pred_inr)
    
    st.markdown(
        f"""
        <div style='background-color:#d1fae5; padding:20px; border-radius:12px; text-align:center;'>
            <h2>💰 Predicted Sale Price</h2>
            <h1 style='color:#065f46;'>₹{pred_inr_str}</h1>
        </div>
        """, unsafe_allow_html=True
    )
