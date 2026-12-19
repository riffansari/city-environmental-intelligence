SELECT
    RAW_DATA:city::VARCHAR AS city,
    RAW_DATA:extracted_at::TIMESTAMP_TZ AS extracted_at,
    RAW_DATA:weather:current:time::TIMESTAMP_NTZ AS observation_time,

    RAW_DATA:weather:current:temperature_2m::FLOAT AS temperature_c,
    RAW_DATA:weather:current:apparent_temperature::FLOAT AS feels_like_c,
    RAW_DATA:weather:current:relative_humidity_2m::NUMBER AS humidity_pct,
    RAW_DATA:weather:current:precipitation::FLOAT AS precipitation_mm,
    RAW_DATA:weather:current:wind_speed_10m::FLOAT AS wind_speed_kmh,
    RAW_DATA:weather:current:surface_pressure::FLOAT AS surface_pressure_hpa,

    LOADED_AT

FROM {{ source('bronze', 'weather_raw') }}