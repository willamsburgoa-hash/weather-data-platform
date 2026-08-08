from src.transform.transform_runner import TransformRunner
from src.transform.silver_writer import SilverWriter
from src.utils.logger import get_logger

logger = get_logger()


def run():
    """
    Executes the transformation and generates the Parquet file.
    """

    logger.info("=" * 60)
    logger.info("AIRFLOW TASK - TRANSFORM")
    logger.info("=" * 60)

    runner = TransformRunner()

    dataframe = runner.run()

    writer = SilverWriter()

    writer.save(dataframe)

    logger.success("Transform task completed.")