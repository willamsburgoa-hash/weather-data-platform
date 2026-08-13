from src.database.connection import DatabaseConnection
from src.utils.logger import logger


def run():
    logger.info("Starting Analytics layer creation")

    db = DatabaseConnection()

    try:
        with db.connect_to_database() as conn:
            with conn.cursor() as cursor:

                cursor.execute("""
                    CREATE SCHEMA IF NOT EXISTS analytics;
                """)

                cursor.execute("""
                    CREATE OR REPLACE VIEW analytics.city_temperature_ranking AS
                    SELECT
                        city,
                        avg_temperature,
                        min_temperature,
                        max_temperature,
                        RANK() OVER (
                            ORDER BY avg_temperature DESC
                        ) AS temperature_rank
                    FROM gold.city_weather_summary;
                """)

                cursor.execute("""
                    CREATE OR REPLACE VIEW analytics.city_precipitation_ranking AS
                    SELECT
                        city,
                        total_precipitation,
                        RANK() OVER (
                            ORDER BY total_precipitation DESC
                        ) AS precipitation_rank
                    FROM gold.city_weather_summary;
                """)

                cursor.execute("""
                    DROP VIEW IF EXISTS analytics.city_weather_classification;
                """)

                cursor.execute("""
                    CREATE VIEW analytics.city_weather_classification AS
                    SELECT
                        city,
                        avg_temperature,
                        avg_humidity,
                        total_precipitation,
                        CASE
                            WHEN avg_temperature >= 25
                                 AND total_precipitation >= 10
                                THEN 'Hot & Wet'

                            WHEN avg_temperature >= 25
                                THEN 'Hot & Dry'

                            WHEN avg_temperature < 10
                                THEN 'Cold'

                            ELSE 'Moderate'
                        END AS weather_profile
                    FROM gold.city_weather_summary;
                """)

            conn.commit()

        logger.info("Analytics layer created successfully")

    except Exception:
        logger.exception("Analytics layer creation failed")
        raise