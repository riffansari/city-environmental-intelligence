import requests
import pandas as pd
from pathlib import Path

URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

params = {
    "latitude": 31.5204,
    "longitude": 74.3587,
    "start_date": "2026-09-24",
    "end_date": "2026-12-24",
    "hourly": (
        "pm2_5,"
        "pm10,"
        "carbon_monoxide,"
        "nitrogen_dioxide,"
        "sulphur_dioxide,"
        "ozone,"
        "us_aqi,"
        "european_aqi"
    ),
    "timezone": "Asia/Karachi",
    "domains": "auto"
}

response = requests.get(URL, params=params, timeout=60)
response.raise_for_status()

data = response.json()

df = pd.DataFrame(data["hourly"])

output_dir = Path("data/historical")
output_dir.mkdir(parents=True, exist_ok=True)

df.to_csv(
    output_dir / "historical_air_quality.csv",
    index=False
)

print(f"Downloaded {len(df)} air quality records.")
print("Saved to data/historical/historical_air_quality.csv")