from datetime import datetime
from airflow.sdk import dag, task


@dag(
    dag_id="snowflake_connection_test",
    start_date=datetime(2026, 12, 19),
    schedule=None,
    catchup=False,
)
def snowflake_connection_test():

    @task
    def test_connection():
        from airflow.providers.snowflake.hooks.snowflake import SnowflakeHook

        hook = SnowflakeHook(snowflake_conn_id="snowflake_city")

        result = hook.get_first(
            "SELECT CURRENT_DATABASE(), CURRENT_SCHEMA(), CURRENT_WAREHOUSE()"
        )

        print(f"Snowflake connection successful: {result}")

    test_connection()


snowflake_connection_test()