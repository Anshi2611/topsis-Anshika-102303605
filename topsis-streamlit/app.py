import streamlit as st
import pandas as pd
import numpy as np
import re

st.title("TOPSIS Web Application")
st.write("Upload CSV file and provide weights & impacts")

# Upload file
uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

# Inputs
weights_input = st.text_input("Enter Weights (comma separated)", "1,1,1,1,1")
impacts_input = st.text_input("Enter Impacts (comma separated)", "+,+,-,+,+")
email = st.text_input("Enter Email ID")

def is_valid_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

def topsis(data, weights, impacts):
    matrix = data.iloc[:, 1:].astype(float)

    norm = matrix / np.sqrt((matrix ** 2).sum())
    weighted = norm * weights

    ideal_best = []
    ideal_worst = []

    for i in range(len(impacts)):
        if impacts[i] == '+':
            ideal_best.append(weighted.iloc[:, i].max())
            ideal_worst.append(weighted.iloc[:, i].min())
        else:
            ideal_best.append(weighted.iloc[:, i].min())
            ideal_worst.append(weighted.iloc[:, i].max())

    ideal_best = np.array(ideal_best)
    ideal_worst = np.array(ideal_worst)

    d_pos = np.sqrt(((weighted - ideal_best) ** 2).sum(axis=1))
    d_neg = np.sqrt(((weighted - ideal_worst) ** 2).sum(axis=1))

    score = d_neg / (d_pos + d_neg)

    data["Topsis Score"] = score
    data["Rank"] = data["Topsis Score"].rank(ascending=False).astype(int)

    return data

# Show input data
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.subheader("Input Data")
    st.dataframe(df)

# ✅ SUBMIT BUTTON (TOP LEVEL)
if st.button("Submit"):
    if uploaded_file is None:
        st.error("Please upload a CSV file")
    elif not is_valid_email(email):
        st.error("Invalid Email ID")
    else:
        weights = list(map(float, weights_input.split(",")))
        impacts = impacts_input.split(",")

        if len(weights) != len(impacts):
            st.error("Weights and impacts count must be equal")
        else:
            result = topsis(df, weights, impacts)

            st.subheader("Result")
            st.dataframe(result)

            csv = result.to_csv(index=False).encode("utf-8")
            st.download_button(
                "Download Result CSV",
                csv,
                "topsis_result.csv",
                "text/csv"
            )

            st.success("TOPSIS executed successfully (email simulated)")
