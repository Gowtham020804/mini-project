import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/weather_data.csv")

# Title
st.title("🌦️ Weather Data Analyzer")

st.write("Analyze weather data using Pandas and NumPy")

# Show Dataset
st.header("📊 Weather Dataset")
st.dataframe(df)

# Statistics
st.header("📈 Weather Statistics")

avg_temp = np.mean(df["Temperature"])
max_temp = np.max(df["Temperature"])
min_temp = np.min(df["Temperature"])

avg_humidity = np.mean(df["Humidity"])

st.write(f"✅ Average Temperature: {avg_temp:.2f} °C")
st.write(f"🔥 Maximum Temperature: {max_temp} °C")
st.write(f"❄️ Minimum Temperature: {min_temp} °C")
st.write(f"💧 Average Humidity: {avg_humidity:.2f}%")

# Hottest Day
st.header("☀️ Hottest Day")

hottest_day = df[df["Temperature"] == max_temp]
st.dataframe(hottest_day)

# Coldest Day
st.header("🌧️ Coldest Day")

coldest_day = df[df["Temperature"] == min_temp]
st.dataframe(coldest_day)

# Temperature Chart
st.header("📉 Temperature Trend")

fig, ax = plt.subplots()

ax.plot(df["Day"], df["Temperature"], marker='o')

ax.set_xlabel("Day")
ax.set_ylabel("Temperature")
ax.set_title("Temperature Over 30 Days")

st.pyplot(fig)

# Humidity Chart
st.header("💧 Humidity Trend")

fig2, ax2 = plt.subplots()

ax2.bar(df["Day"], df["Humidity"])

ax2.set_xlabel("Day")
ax2.set_ylabel("Humidity")
ax2.set_title("Humidity Over 30 Days")

st.pyplot(fig2)