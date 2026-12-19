SELECT
    RAW_DATA:city::VARCHAR AS city,
    RAW_DATA:extracted_at::TIMESTAMP_TZ AS extracted_at,
    RAW_DATA:air_quality:current:time::TIMESTAMP_NTZ AS observation_time,

    RAW_DATA:air_quality:current:pm2_5::FLOAT AS pm2_5,
    RAW_DATA:air_quality:current:pm10::FLOAT AS pm10,
    RAW_DATA:air_quality:current:carbon_monoxide::FLOAT AS carbon_monoxide,
    RAW_DATA:air_quality:current:nitrogen_dioxide::FLOAT AS nitrogen_dioxide,
    RAW_DATA:air_quality:current:sulphur_dioxide::FLOAT AS sulphur_dioxide,
    RAW_DATA:air_quality:current:ozone::FLOAT AS ozone,
    RAW_DATA:air_quality:current:us_aqi::NUMBER AS us_aqi,
    RAW_DATA:air_quality:current:european_aqi::NUMBER AS european_aqi,

    LOADED_AT

FROM {{ source('bronze', 'air_quality_raw') }}