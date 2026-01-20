import streamlit as st
import pandas as pd
import numpy as np
import re

st.title("TOPSIS Web Application")
st.write("Upload CSV file and provide weights & impacts")

# File upload
uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

# Inputs
weights_input = st.text_input("Enter Weights (comma separated)", "1,1,1,1,1")
impacts_input = st.text_input("Enter Impacts (comma separated)", "+,+,-,+,+")
email = st.text_input("Enter Email ID")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.subheader("Input Data")
    st.dataframe(df)
