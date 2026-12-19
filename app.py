import pandas as pd
import numpy as np
import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="E-Commerce Delivery Delay Predictor",
    page_icon="🚚",
    layout="wide"
)

# Custom CSS for UI styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.3rem;
        font-weight: 700;
        color: #FFFFFF;
        margin-bottom: 0px;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #A0AAB8;
        margin-bottom: 25px;
    }
    .metric-card {
        background-color: #1E232A;
        border-radius: 10px;
        padding: 18px;
        border: 1px solid #2E3640;
        text-align: center;
    }
    .result-box-delayed {
        background-color: #3D1E24;
        border: 1px solid #E74C3C;
        border-radius: 10px;
        padding: 20px;
        color: #FADBD8;
        text-align: center;
        margin-top: 15px;
    }
    .result-box-ontime {
        background-color: #1E382B;
        border: 1px solid #2ECC71;
        border-radius: 10px;
        padding: 20px;
        color: #D4EFDF;
        text-align: center;
        margin-top: 15px;
    }
    </style>
""", unsafe_allow_html=True)

# Header Section
st.markdown('<div class="main-header">🚚 E-Commerce Delivery Delay Predictor</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">AI-Powered Logistics Analysis & Real-Time Delay Forecasting</div>', unsafe_allow_html=True)

st.divider()

# Organize Inputs into Tabs for a cleaner layout
tab1, tab2, tab3 = st.tabs(["📦 Order & Product Details", "🚚 Shipping & Carrier Info", "⚡ Route & Environment Setup"])

with tab1:
    col1, col2 = st.columns(2)
    with col1:
        product_category = st.selectbox("Product Category", ["Electronics", "Beauty_Personal_Care", "Home_Kitchen", "Apparel", "Sports_Fitness", "Books_Stationery", "Groceries_FMCG"])
        order_value = st.number_input("Order Value (INR)", min_value=0.0, value=2500.0, step=100.0)
        customer_type = st.selectbox("Customer Type", ["New", "Returning", "VIP_Member"])
    with col2:
        payment_method = st.selectbox("Payment Method", ["COD", "UPI", "Credit_Card", "Debit_Card", "Net_Banking"])
        order_priority = st.selectbox("Order Priority", ["Standard", "Express", "Same_Day", "Economy"])
        package_weight = st.number_input("Package Weight (KG)", min_value=0.0, value=2.0, step=0.5)

with tab2:
    col1, col2 = st.columns(2)
    with col1:
        shipping_method = st.selectbox("Shipping Method", ["Air", "Surface", "Express_Courier", "Hyperlocal"])
        delivery_partner = st.selectbox("Delivery Partner", ["Ecom_Express", "BlueDart", "Delhivery", "DTDC", "XpressBees", "Shadowfax"])
        delivery_area_type = st.selectbox("Delivery Area Type", ["Metro", "Urban", "Suburban", "Tier2_Tier3", "Remote"])
    with col2:
        warehouse_hours = st.number_input("Warehouse Processing (Hours)", min_value=0.0, value=8.0, step=1.0)
        transit_hours = st.number_input("Estimated Transit (Hours)", min_value=0.0, value=12.0, step=1.0)
        workload_score = st.slider("Partner Workload Score", min_value=0.0, max_value=1.0, value=0.50, step=0.01)

with tab3:
    col1, col2 = st.columns(2)
    with col1:
        distance_km = st.number_input("Distance (KM)", min_value=0.0, value=120.0, step=10.0)
        route_complexity = st.selectbox("Route Complexity", ["Low", "Medium", "High", "Very_High"])
        weather_condition = st.selectbox("Weather Condition", ["Clear", "Cloudy", "Fog", "Light_Rain", "Heavy_Rain", "Storm"])
    with col2:
        traffic_level = st.selectbox("Traffic Level", ["Low", "Moderate", "High", "Severe"])
        day_of_week = st.selectbox("Day of Week", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
        public_holiday = st.selectbox("Public Holiday", [0, 1])

st.divider()

# Action Button
if st.button("🔮 Predict Delivery Delay Status", type="primary", use_container_width=True):
    # Simulated prediction risk score calculation
    risk = 0.20
    risk += (workload_score * 0.35)
    if weather_condition in ["Heavy_Rain", "Storm"]:
        risk += 0.20
    if traffic_level in ["High", "Severe"]:
        risk += 0.15
    if transit_hours > 20:
        risk += 0.15

    is_delayed = risk > 0.50
    risk_percentage = min(99.0, risk * 100)

    # UI Output Presentation
    res_col1, res_col2 = st.columns([1, 1])

    with res_col1:
        if is_delayed:
            st.markdown(f"""
            <div class="result-box-delayed">
                <h2>⚠️ DELAY PREDICTED</h2>
                <p>High Risk Factor Detected ({risk_percentage:.1f}% Risk Score)</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="result-box-ontime">
                <h2>✅ ON-TIME DELIVERY</h2>
                <p>Low Risk Parameters Detected ({risk_percentage:.1f}% Risk Score)</p>
            </div>
            """, unsafe_allow_html=True)

    with res_col2:
        st.subheader("📋 Order Highlights")
        st.write(f"• **Delivery Partner:** {delivery_partner}")
        st.write(f"• **Total Duration:** {warehouse_hours + transit_hours:.1f} Hours")
        st.write(f"• **Distance:** {distance_km} KM ({delivery_area_type})")
