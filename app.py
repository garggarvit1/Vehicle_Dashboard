import streamlit as st
import pandas as pd
import plotly.express as px
from utils.data_processing import load_data, calculate_growth

st.set_page_config(page_title="Vehicle Growth Dashboard", layout="wide")

# Load data
df = load_data("data/sample_data.csv")
yoy, qoq = calculate_growth(df)

# Sidebar filters
st.sidebar.header("Filters")
vehicle_types = st.sidebar.multiselect(
    "Select Vehicle Type", options=df["vehicle_type"].unique(), default=df["vehicle_type"].unique())
manufacturers = st.sidebar.multiselect(
    "Select Manufacturer", options=df["manufacturer"].unique(), default=df["manufacturer"].unique())

# Filter data
yoy_filtered = yoy[(yoy["vehicle_type"].isin(vehicle_types))
                   & (yoy["manufacturer"].isin(manufacturers))]
qoq_filtered = qoq[(qoq["vehicle_type"].isin(vehicle_types))
                   & (qoq["manufacturer"].isin(manufacturers))]

st.title("📊 Vehicle Registration Growth Dashboard")

st.subheader("📈 Year-over-Year Growth")
fig1 = px.line(yoy_filtered, x="year", y="registrations",
               color="manufacturer", line_dash="vehicle_type", markers=True)
st.plotly_chart(fig1, use_container_width=True)

st.dataframe(yoy_filtered[["year", "vehicle_type",
             "manufacturer", "registrations", "YoY Growth %"]])

st.subheader("📉 Quarter-over-Quarter Growth")
fig2 = px.line(qoq_filtered, x="quarter", y="registrations",
               color="manufacturer", line_dash="vehicle_type", markers=True)
st.plotly_chart(fig2, use_container_width=True)

st.dataframe(qoq_filtered[["quarter", "vehicle_type",
             "manufacturer", "registrations", "QoQ Growth %"]])
