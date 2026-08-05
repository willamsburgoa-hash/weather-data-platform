import psycopg2

from src.database.config import DatabaseConfig
from src.utils.logger import get_logger

logger = get_logger()


class DatabaseConnection:
    """
    Manages connections to PostgreSQL.
    """

    def __init__(self):
        self.config = DatabaseConfig()

    def connect(self):
        """
        Connects to the PostgreSQL server (administration).
        """

        connection = psycopg2.connect(
            host=self.config.host,
            port=self.config.port,
            dbname="postgres",
            user=self.config.user,
            password=self.config.password,
        )

        logger.success("Connected to PostgreSQL server.")

        return connection

    def connect_to_database(self):
        """
        Connects to the project's database.
        """

        connection = psycopg2.connect(
            host=self.config.host,
            port=self.config.port,
            dbname=self.config.database,
            user=self.config.user,
            password=self.config.password,
        )

        logger.success(
            f"Connected to database '{self.config.database}'."
        )

        return connection