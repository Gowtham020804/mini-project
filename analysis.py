import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("data/weather_data.csv")

print("\nWeather Dataset\n")
print(df)

# Basic Analysis
print("\nAverage Temperature:")
print(np.mean(df["Temperature"]))

print("\nMaximum Temperature:")
print(np.max(df["Temperature"]))

print("\nMinimum Temperature:")
print(np.min(df["Temperature"]))

print("\nAverage Humidity:")
print(np.mean(df["Humidity"]))

# Hottest Day
hottest_day = df[df["Temperature"] == df["Temperature"].max()]

print("\nHottest Day:")
print(hottest_day)

# Coldest Day
coldest_day = df[df["Temperature"] == df["Temperature"].min()]

print("\nColdest Day:")
print(coldest_day)