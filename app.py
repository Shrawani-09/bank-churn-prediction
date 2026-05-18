import streamlit as st
import pandas as pd
import numpy as np
import pickle

# Load saved model and features
with open('models/churn_model.pkl', 'rb') as f:
    model = pickle.load(f)
with open('models/feature_names.pkl', 'rb') as f:
    feature_names = pickle.load(f)

# Page config
st.set_page_config(
    page_title="Bank Churn Predictor",
    page_icon="🏦",
    layout="wide"
)

st.title("🏦 Bank Customer Churn Predictor")
st.markdown("Enter customer details to predict whether they will leave the bank.")
st.divider()

# Input form
col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Personal Info")
    age = st.slider("Age", 18, 92, 40)
    gender = st.selectbox("Gender", ["Female", "Male"])
    geography = st.selectbox("Country", ["France", "Germany", "Spain"])

with col2:
    st.subheader("Financial Info")
    credit_score = st.slider("Credit Score", 350, 850, 650)
    balance = st.number_input("Account Balance ($)", 0.0, 300000.0, 50000.0)
    estimated_salary = st.number_input("Estimated Salary ($)", 0.0, 200000.0, 80000.0)

with col3:
    st.subheader("Banking Behaviour")
    tenure = st.slider("Years with Bank", 0, 10, 5)
    num_products = st.selectbox("Number of Products", [1, 2, 3, 4])
    has_cr_card = st.selectbox("Has Credit Card?", ["Yes", "No"])
    is_active = st.selectbox("Active Member?", ["Yes", "No"])

st.divider()

# Predict button
if st.button("🔮 Predict Churn Risk", type="primary", use_container_width=True):

    # Build input dict
    input_data = {
        'creditscore': credit_score,
        'age': age,
        'tenure': tenure,
        'balance': balance,
        'numofproducts': num_products,
        'hascrcard': 1 if has_cr_card == "Yes" else 0,
        'isactivemember': 1 if is_active == "Yes" else 0,
        'estimatedsalary': estimated_salary,
        'geography_Germany': 1 if geography == "Germany" else 0,
        'geography_Spain': 1 if geography == "Spain" else 0,
        'gender_Male': 1 if gender == "Male" else 0,
        'balance_per_product': balance / (num_products + 1),
        'is_zero_balance': 1 if balance == 0 else 0,
        'age_inactive': age * (1 - (1 if is_active == "Yes" else 0))
    }

    # Create dataframe in correct feature order
    input_df = pd.DataFrame([input_data])[feature_names]

    # Predict
    churn_prob = model.predict_proba(input_df)[0][1]
    churn_pred = model.predict(input_df)[0]

    # Show results
    col_a, col_b, col_c = st.columns(3)

    with col_a:
        st.metric("Churn Probability", f"{churn_prob*100:.1f}%")

    with col_b:
        risk = "🔴 HIGH RISK" if churn_prob > 0.6 else "🟡 MEDIUM RISK" if churn_prob > 0.3 else "🟢 LOW RISK"
        st.metric("Risk Level", risk)

    with col_c:
        st.metric("Prediction", "Will Churn" if churn_pred == 1 else "Will Stay")

    # Business recommendation
    st.subheader("💡 Recommendation")
    if churn_prob > 0.6:
        st.error("""
        **High churn risk — Immediate action needed!**
        - Assign a relationship manager to this customer
        - Offer a personalised retention package
        - Consider a loyalty discount or upgraded account tier
        """)
    elif churn_prob > 0.3:
        st.warning("""
        **Medium churn risk — Monitor closely**
        - Send a customer satisfaction survey
        - Offer cross-sell products to increase engagement
        - Schedule a check-in call next month
        """)
    else:
        st.success("""
        **Low churn risk — Customer is stable**
        - Continue standard engagement
        - Good candidate for upselling premium products
        """)

    # Show input summary
    with st.expander("📋 View Input Summary"):
        st.dataframe(input_df)

st.divider()
st.caption("Built with Random Forest | ROC-AUC: 0.852 | 10,000 customer records")