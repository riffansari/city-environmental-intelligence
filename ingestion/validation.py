def validate_weather(data):

    required_fields = [
        "temperature_2m",
        "relative_humidity_2m",
        "wind_speed_10m",
        "surface_pressure"
    ]

    weather = data["weather"]["current"]

    for field in required_fields:
        if field not in weather or weather[field] is None:
            raise ValueError(f"Missing weather field: {field}")

    print("Weather data validation passed.")


def validate_air_quality(data):

    required_fields = [
        "pm10",
        "pm2_5",
        "carbon_monoxide",
        "nitrogen_dioxide",
        "sulphur_dioxide",
        "ozone"
    ]

    air_quality = data["air_quality"]["current"]

    for field in required_fields:
        if field not in air_quality or air_quality[field] is None:
            raise ValueError(f"Missing air quality field: {field}")

    print("Air quality data validation passed.")