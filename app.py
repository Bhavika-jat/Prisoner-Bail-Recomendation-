import streamlit as st
import pandas as pd

st.title("AI Undertrial Case Review Dashboard")

uploaded_file = st.file_uploader("Upload Prisoner Dataset (CSV)")

if uploaded_file:

    data = pd.read_csv(uploaded_file)

    st.subheader("Prisoner Dataset")
    st.dataframe(data)

    results = []

    for i,row in data.iterrows():

        status = "Normal"

        if row["Bailable"] == "Yes" and "month" in row["Detention"]:
            status = "⚠️ Bail Review"

        if "year" in row["Detention"]:
            status = "⚠️ Long Detention"

        results.append(status)

    data["AI Recommendation"] = results

    st.subheader("AI Recommendations")
    st.dataframe(data)