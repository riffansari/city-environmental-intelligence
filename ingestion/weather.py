from ingestion.storage import save_json
import requests
from datetime import datetime
import time

URL = "https://api.open-meteo.com/v1/forecast"

PARAMS = {
    "latitude": 31.5204,
    "longitude": 74.3587,
    "current": [
        "temperature_2m",
        "relative_humidity_2m",
        "apparent_temperature",
        "precipitation",
        "wind_speed_10m",
        "surface_pressure"
    ],
    "timezone": "Asia/Karachi"
}


def fetch_weather():

    for attempt in range(3):

        try:
            response = requests.get(
                URL,
                params=PARAMS,
                timeout=30
            )

            response.raise_for_status()

            data = response.json()

            return {
                "city": "Lahore",
                "extracted_at": datetime.now().astimezone().isoformat(),
                "weather": data
            }

        except requests.exceptions.RequestException as error:

            print(f"Attempt {attempt + 1} failed: {error}")

            if attempt < 2:
                time.sleep(5)

            else:
                raise


if __name__ == "__main__":
    weather_data = fetch_weather()
    save_json(weather_data, "weather.json")