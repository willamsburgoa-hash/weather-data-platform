from src.database.repository import WeatherRepository
from src.utils.logger import get_logger

logger = get_logger()


def run():
    """
    Carga los datos del archivo Parquet a PostgreSQL.
    """

    logger.info("=" * 60)
    logger.info("AIRFLOW TASK - LOAD")
    logger.info("=" * 60)

    repository = WeatherRepository()

    repository.insert_dataframe()

    logger.success("Load task completed.")