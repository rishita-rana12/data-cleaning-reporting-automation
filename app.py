import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Data Cleaning & Reporting Automation")

st.write("Automated data cleaning and reporting dashboard")

st.markdown("---")

# Load Data
df = pd.read_csv("dirty_data.csv")

st.subheader("Original Dataset")
st.dataframe(df)

# Metrics Before Cleaning
original_rows = len(df)

# Handle Missing Values
df["Name"] = df["Name"].fillna("Unknown")
df["City"] = df["City"].fillna("Unknown")
df["Sales"] = df["Sales"].fillna(df["Sales"].mean())

# Remove Duplicates
duplicates_removed = df.duplicated().sum()
df = df.drop_duplicates()

# Metrics After Cleaning
cleaned_rows = len(df)

st.subheader("Cleaning Summary")

col1, col2, col3 = st.columns(3)

col1.metric("Original Rows", original_rows)
col2.metric("Cleaned Rows", cleaned_rows)
col3.metric("Duplicates Removed", duplicates_removed)

st.subheader("Cleaned Dataset")

st.dataframe(df)

# Visual Summary
st.subheader("Sales by City")

city_sales = df.groupby("City")["Sales"].sum().reset_index()

fig = px.bar(
    city_sales,
    x="City",
    y="Sales",
    title="Sales Distribution by City"
)

st.plotly_chart(fig)

# Report
st.subheader("Automated Report")

st.success(
    f"""
    Data cleaning completed successfully.

    Original Records: {original_rows}

    Cleaned Records: {cleaned_rows}

    Duplicates Removed: {duplicates_removed}

    Missing values handled automatically.
    """
)