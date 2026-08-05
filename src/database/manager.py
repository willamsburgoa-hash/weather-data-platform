import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

from src.database.connection import DatabaseConnection
from src.database.config import DatabaseConfig
from src.utils.logger import get_logger

logger = get_logger()


class DatabaseManager:

    def __init__(self):

        self.connection = DatabaseConnection()

        self.config = DatabaseConfig()

    def database_exists(self):

        conn = self.connection.connect()

        conn.set_isolation_level(
            ISOLATION_LEVEL_AUTOCOMMIT
        )

        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT 1
            FROM pg_database
            WHERE datname = %s;
            """,
            (self.config.database,)
        )

        exists = cursor.fetchone() is not None

        cursor.close()

        conn.close()

        return exists

    def create_database(self):

        if self.database_exists():

            logger.info(
                f"Database '{self.config.database}' already exists."
            )

            return

        logger.info(
            f"Creating database '{self.config.database}'..."
        )

        conn = self.connection.connect()

        conn.set_isolation_level(
            ISOLATION_LEVEL_AUTOCOMMIT
        )

        cursor = conn.cursor()

        cursor.execute(
            f'CREATE DATABASE "{self.config.database}"'
        )

        cursor.close()

        conn.close()

        logger.success(
            f"Database '{self.config.database}' created successfully."
        )
    
    def create_tables(self):

        logger.info("Creating tables...")

        conn = self.connection.connect_to_database()

        cursor = conn.cursor()

        cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS weather_data (

            id SERIAL PRIMARY KEY,

            city VARCHAR(100) NOT NULL,

            timestamp TIMESTAMP NOT NULL,

            temperature DOUBLE PRECISION,

            humidity INTEGER,

            precipitation DOUBLE PRECISION,

            pressure DOUBLE PRECISION,

            cloud_cover INTEGER,

            wind_speed DOUBLE PRECISION,

            latitude DOUBLE PRECISION,

            longitude DOUBLE PRECISION
        );
        """
        )

        conn.commit()

        cursor.close()

        conn.close()

        logger.success("Table weather_data is ready.")