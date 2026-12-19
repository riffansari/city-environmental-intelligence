from datetime import datetime
from airflow.sdk import dag, task


@dag(
    dag_id="city_environment_pipeline",
    schedule="0 1 * * *",
    start_date=datetime(2026, 12, 19),
    catchup=False,
    tags=["environment", "lahore"],
)
def city_environment_pipeline():

    @task
    def run_ingestion():
        import sys
        sys.path.insert(0, "/opt/airflow/project")

        from main import main
        main()

    @task
    def load_to_snowflake():
        from airflow.providers.snowflake.hooks.snowflake import SnowflakeHook

        hook = SnowflakeHook(snowflake_conn_id="snowflake_city")

        weather_sql = """
            COPY INTO CITY_ENVIRONMENT_DB.BRONZE.WEATHER_RAW (RAW_DATA)
            FROM (
                SELECT $1
                FROM @CITY_ENVIRONMENT_DB.BRONZE.CITY_S3_STAGE/weather/
            )
            FILE_FORMAT = (
                FORMAT_NAME = 'CITY_ENVIRONMENT_DB.BRONZE.CITY_JSON_FORMAT'
            )
            ON_ERROR = 'ABORT_STATEMENT';
        """

        air_quality_sql = """
            COPY INTO CITY_ENVIRONMENT_DB.BRONZE.AIR_QUALITY_RAW (RAW_DATA)
            FROM (
                SELECT $1
                FROM @CITY_ENVIRONMENT_DB.BRONZE.CITY_S3_STAGE/air_quality/
            )
            FILE_FORMAT = (
                FORMAT_NAME = 'CITY_ENVIRONMENT_DB.BRONZE.CITY_JSON_FORMAT'
            )
            ON_ERROR = 'ABORT_STATEMENT';
        """

        hook.run(weather_sql)
        hook.run(air_quality_sql)

        print("Weather and air quality data loaded into Snowflake.")

    ingestion = run_ingestion()
    snowflake_loading = load_to_snowflake()

    ingestion >> snowflake_loading


city_environment_pipeline()