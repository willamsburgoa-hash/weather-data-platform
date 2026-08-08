from src.extract.extract_weather import main as extract_main
from src.utils.logger import get_logger

logger = get_logger()


def run():
    """
    Executes the extraction task.
    """

    logger.info("=" * 60)
    logger.info("AIRFLOW TASK - EXTRACT")
    logger.info("=" * 60)

    extract_main()

    logger.success("Extract task completed.")