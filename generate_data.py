import pandas as pd
import numpy as np

# Generate random weather data
np.random.seed(42)

days = 30

temperature = np.random.randint(20, 40, days)
humidity = np.random.randint(40, 90, days)
wind_speed = np.random.randint(5, 25, days)

weather_data = pd.DataFrame({
    "Day": np.arange(1, days + 1),
    "Temperature": temperature,
    "Humidity": humidity,
    "Wind Speed": wind_speed
})

# Save dataset
weather_data.to_csv("data/weather_data.csv", index=False)

print("Weather dataset generated successfully!")