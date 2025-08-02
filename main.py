import streamlit as st
import pandas as pd
import requests
import matplotlib.pyplot as plt
from datetime import date, timedelta

st.set_page_config(page_title="📊 Weather Dashboard", layout="wide")

st.title("☁️ Weather Data Dashboard")

# Sidebar - Location input
st.sidebar.header("Set Location")
latitude = st.sidebar.number_input("Latitude", value=1.29, format="%.4f")  # Singapore default
longitude = st.sidebar.number_input("Longitude", value=103.85, format="%.4f")

# Sidebar - Date range input
st.sidebar.header("Set Date Range")
end_date = date.today()
start_date = end_date - timedelta(days=7)
start = st.sidebar.date_input("Start Date", value=start_date)
end = st.sidebar.date_input("End Date", value=end_date)

# Call Open-Meteo API
st.subheader("📡 Fetching Weather Data...")
url = (
    f"https://archive-api.open-meteo.com/v1/archive?"
    f"latitude={latitude}&longitude={longitude}"
    f"&start_date={start}&end_date={end}"
    f"&daily=temperature_2m_max,temperature_2m_min"
    f"&timezone=Asia%2FSingapore"
)

response = requests.get(url)

if response.status_code != 200:
    st.error("Failed to fetch data. Please check the input values.")
else:
    data = response.json()

    # Parse into DataFrame
    df = pd.DataFrame({
        "date": data["daily"]["time"],
        "temp_max (°C)": data["daily"]["temperature_2m_max"],
        "temp_min (°C)": data["daily"]["temperature_2m_min"]
    })
    df["temp_range (°C)"] = df["temp_max (°C)"] - df["temp_min (°C)"]

    # Show DataFrame
    st.subheader("📋 Weather Data Table")
    st.dataframe(df, use_container_width=True)

    # Line chart
    st.subheader("📈 Temperature Trend")
    fig, ax = plt.subplots()
    ax.plot(df["date"], df["temp_max (°C)"], label="Max Temp", marker='o')
    ax.plot(df["date"], df["temp_min (°C)"], label="Min Temp", marker='o')
    ax.set_xlabel("Date")
    ax.set_ylabel("Temperature (°C)")
    ax.set_title("Daily Temperature")
    ax.legend()
    plt.xticks(rotation=45)
    st.pyplot(fig)
