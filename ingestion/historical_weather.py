import requests
import pandas as pd
from pathlib import Path

URL = "https://archive-api.open-meteo.com/v1/archive"

params = {
    "latitude": 31.5204,
    "longitude": 74.3587,
    "start_date": "2026-09-24",
    "end_date": "2026-12-24",
    "hourly": (
        "temperature_2m,"
        "relative_humidity_2m,"
        "apparent_temperature,"
        "precipitation,"
        "wind_speed_10m,"
        "surface_pressure"
    ),
    "timezone": "Asia/Karachi"
}

response = requests.get(URL, params=params, timeout=60)
response.raise_for_status()

data = response.json()

df = pd.DataFrame(data["hourly"])

output_dir = Path("data/historical")
output_dir.mkdir(parents=True, exist_ok=True)

df.to_csv(output_dir / "historical_weather.csv", index=False)

print(f"Downloaded {len(df)} hourly weather records.")
print("Saved to data/historical/historical_weather.csv")
