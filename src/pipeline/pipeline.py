from src.database.manager import DatabaseManager
from src.database.repository import WeatherRepository

from src.extract.extract_weather import main as extract_main

from src.transform.transform_runner import TransformRunner
from src.transform.silver_writer import SilverWriter

from src.utils.logger import get_logger

logger = get_logger()


class PipelineRunner:

    def __init__(self):

        self.db_manager = DatabaseManager()

        self.repository = WeatherRepository()

        self.transform_runner = TransformRunner()

        self.silver_writer = SilverWriter()

    def run(self):

        logger.info("=" * 60)
        logger.info("STARTING WEATHER PIPELINE")
        logger.info("=" * 60)

        # STEP 1
        logger.info("STEP 1 - Extract")
        extract_main()

        # STEP 2
        logger.info("STEP 2 - Transform")

        dataframe = self.transform_runner.run()

        # STEP 3
        logger.info("STEP 3 - Save Silver Layer")

        self.silver_writer.save(dataframe)

        # STEP 4
        logger.info("STEP 4 - Database")

        self.db_manager.create_database()
        self.db_manager.create_tables()

        # STEP 5
        logger.info("STEP 5 - Load PostgreSQL")

        self.repository.insert_dataframe()

        logger.success("=" * 60)
        logger.success("PIPELINE FINISHED SUCCESSFULLY")
        logger.success("=" * 60)
