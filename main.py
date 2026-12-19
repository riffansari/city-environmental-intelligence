from ingestion.weather import fetch_weather
from ingestion.air_quality import fetch_air_quality
from ingestion.storage import save_json
from ingestion.validation import validate_weather, validate_air_quality
from ingestion.logger import logger


def main():

    logger.info("Starting environmental data ingestion...")

    try:
        # Weather
        weather_data = fetch_weather()
        validate_weather(weather_data)
        save_json(weather_data, "weather.json")

        logger.info("Weather ingestion completed.")

        # Air Quality
        air_quality_data = fetch_air_quality()
        validate_air_quality(air_quality_data)
        save_json(air_quality_data, "air_quality.json")

        logger.info("Air quality ingestion completed.")
        logger.info("Pipeline completed successfully.")

    except Exception:
        logger.exception("Pipeline execution failed.")
        raise


if __name__ == "__main__":
    main()