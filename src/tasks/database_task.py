from src.database.manager import DatabaseManager
from src.utils.logger import get_logger

logger = get_logger()


def run():
    """
    Creates the database and tables.
    """

    logger.info("=" * 60)
    logger.info("AIRFLOW TASK - DATABASE")
    logger.info("=" * 60)

    manager = DatabaseManager()

    manager.create_database()

    manager.create_tables()

    logger.success("Database task completed.")