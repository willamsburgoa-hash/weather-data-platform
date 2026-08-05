from pathlib import Path

import pandas as pd
from psycopg2.extras import execute_values

from src.database.connection import DatabaseConnection
from src.utils.logger import get_logger

logger = get_logger()


class WeatherRepository:

    def __init__(self):
        self.connection = DatabaseConnection()

    def load_parquet(self):

        parquet_file = Path("data/silver/weather.parquet")

        if not parquet_file.exists():
            raise FileNotFoundError("weather.parquet not found.")

        logger.info("Reading Parquet file...")

        df = pd.read_parquet(parquet_file)

        logger.info(f"Rows loaded: {len(df)}")

        return df

    def insert_dataframe(self):

        df = self.load_parquet()

        records = list(
            df[
                [
                    "city",
                    "latitude",
                    "longitude",
                    "timestamp",
                    "temperature",
                    "humidity",
                    "precipitation",
                    "pressure",
                    "cloud_cover",
                    "wind_speed",
                ]
            ].itertuples(index=False, name=None)
        )

        conn = self.connection.connect_to_database()

        cursor = conn.cursor()

        sql = """
        INSERT INTO weather_data
        (
            city,
            latitude,
            longitude,
            timestamp,
            temperature,
            humidity,
            precipitation,
            pressure,
            cloud_cover,
            wind_speed
        )
        VALUES %s
        ON CONFLICT (city, timestamp)
        DO NOTHING;
        """

        execute_values(
            cursor,
            sql,
            records,
            page_size=500,
        )

        conn.commit()

        inserted = cursor.rowcount

        cursor.close()

        conn.close()

        logger.success(
            f"Inserted {inserted} new rows."
        )