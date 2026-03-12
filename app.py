
import streamlit as st
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

st.title("AI Data Analyst Agent")

uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.write(df.head())

    st.subheader("Basic Statistics")
    st.write(df.describe())

    numeric_cols = df.select_dtypes(include=['int64','float64']).columns

    if len(numeric_cols) > 0:
        column = st.selectbox("Select column for visualization", numeric_cols)

        fig, ax = plt.subplots()
        df[column].hist(ax=ax)
        st.pyplot(fig)

    conn = sqlite3.connect(':memory:')
    df.to_sql("data", conn, index=False, if_exists="replace")

    query = st.text_input("Ask query (SQL format)")

    if query:
        try:
            result = pd.read_sql(query, conn)
            st.write(result)
        except Exception as e:
            st.error(f"Query error: {e}")
