from ingestion.s3_storage import upload_to_s3

upload_to_s3(
    "data/historical/historical_weather.csv",
    "raw/historical/weather/historical_weather.csv"
)

upload_to_s3(
    "data/historical/historical_air_quality.csv",
    "raw/historical/air_quality/historical_air_quality.csv"
)