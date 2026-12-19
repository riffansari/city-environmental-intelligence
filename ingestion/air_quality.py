import requests
from datetime import datetime
from ingestion.storage import save_json
import time

URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

PARAMS = {
    "latitude": 31.5204,
    "longitude": 74.3587,
    "current": [
        "pm10",
        "pm2_5",
        "carbon_monoxide",
        "nitrogen_dioxide",
        "sulphur_dioxide",
        "ozone",
        "us_aqi",
        "european_aqi"
    ],
    "timezone": "Asia/Karachi"
}


def fetch_air_quality():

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
                "air_quality": data
            }

        except requests.exceptions.RequestException as error:

            print(f"Attempt {attempt + 1} failed: {error}")

            if attempt < 2:
                time.sleep(5)

            else:
                raise


if __name__ == "__main__":
    air_quality_data = fetch_air_quality()
    save_json(air_quality_data, "air_quality.json")