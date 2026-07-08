import streamlit as st
import pickle
import pandas as pd

# Load Model
with open("model.pkl", "rb") as file:
    model = pickle.load(file)

st.set_page_config(
    page_title="Loan Approval Prediction",
    page_icon="🏦",
    layout="centered"
)

st.title("🏦 Loan Approval Prediction")
st.write("Enter the applicant details below.")

# ==========================
# Input Fields
# ==========================

gender = st.selectbox("Gender", ["Male", "Female"])

married = st.selectbox("Married", ["Yes", "No"])

dependents = st.number_input(
    "Dependents",
    min_value=0,
    max_value=10,
    value=0
)

education = st.selectbox(
    "Education",
    ["Graduate", "Not Graduate"]
)

employment = st.selectbox(
    "Employment Status",
    ["Employed", "Self-Employed", "Unemployed"]
)

applicant_income = st.number_input(
    "Applicant Income",
    min_value=0
)

coapplicant_income = st.number_input(
    "Coapplicant Income",
    min_value=0
)

loan_amount = st.number_input(
    "Loan Amount",
    min_value=0
)

loan_term = st.number_input(
    "Loan Term (Months)",
    min_value=0
)

credit_history = st.selectbox(
    "Credit History",
    [0,1]
)

property_area = st.selectbox(
    "Property Area",
    ["Urban","Semiurban","Rural"]
)

age = st.number_input(
    "Age",
    min_value=18,
    max_value=100
)

# ==========================
# Encoding
# ==========================

gender = 1 if gender=="Male" else 0

married = 1 if married=="Yes" else 0

education = 0 if education=="Graduate" else 1

employment_map = {
    "Employed":0,
    "Self-Employed":1,
    "Unemployed":2
}

employment = employment_map[employment]

property_map = {
    "Rural":0,
    "Semiurban":1,
    "Urban":2
}

property_area = property_map[property_area]

# ==========================
# Prediction
# ==========================

if st.button("Predict"):

    input_data = pd.DataFrame([[
        gender,
        married,
        dependents,
        education,
        employment,
        applicant_income,
        coapplicant_income,
        loan_amount,
        loan_term,
        credit_history,
        property_area,
        age
    ]], columns=[
        "Gender",
        "Married",
        "Dependents",
        "Education",
        "Employment_Status",
        "Applicant_Income",
        "Coapplicant_Income",
        "Loan_Amount",
        "Loan_Term",
        "Credit_History",
        "Property_Area",
        "Age"
    ])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("✅ Loan Approved")
    else:
        st.error("❌ Loan Rejected")