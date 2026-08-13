from src.database.connection import DatabaseConnection
from src.utils.logger import logger


def run():
    logger.info("Starting Gold layer creation")

    db = DatabaseConnection()

    try:
        with db.connect_to_database() as conn:
            with conn.cursor() as cursor:

                cursor.execute("""
                    CREATE SCHEMA IF NOT EXISTS gold;
                """)

                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS gold.city_weather_summary (
                        city VARCHAR(100) PRIMARY KEY,
                        avg_temperature NUMERIC(5,2),
                        min_temperature NUMERIC(5,2),
                        max_temperature NUMERIC(5,2),
                        avg_humidity NUMERIC(5,2),
                        total_precipitation NUMERIC(10,2),
                        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    );
                """)

                cursor.execute("""
                    TRUNCATE TABLE gold.city_weather_summary;
                """)

                cursor.execute("""
                    INSERT INTO gold.city_weather_summary (
                        city,
                        avg_temperature,
                        min_temperature,
                        max_temperature,
                        avg_humidity,
                        total_precipitation
                    )
                    SELECT
                        city,
                        ROUND(AVG(temperature)::numeric, 2),
                        ROUND(MIN(temperature)::numeric, 2),
                        ROUND(MAX(temperature)::numeric, 2),
                        ROUND(AVG(humidity)::numeric, 2),
                        ROUND(SUM(precipitation)::numeric, 2)
                    FROM weather_data
                    GROUP BY city;
                """)

            conn.commit()

        logger.info("Gold layer created successfully")

    except Exception:
        logger.exception("Gold layer creation failed")
        raise