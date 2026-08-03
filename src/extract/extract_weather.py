from src.config.cities import CITIES
from src.extract.weather_client import WeatherClient
from src.utils.file_manager import FileManager
from src.utils.logger import get_logger


logger = get_logger()


def main():
    """
    Executes the extraction of meteorological data.
    """

    client = WeatherClient()

    file_manager = FileManager()

    logger.info("Starting weather extraction...")

    for city_key, city in CITIES.items():

        logger.info(f"Extracting data for {city['name']}")

        weather_data = client.get_weather(
            latitude=city["latitude"],
            longitude=city["longitude"]
        )

        filepath = file_manager.save_json(
            city["name"],
            weather_data
        )

        logger.success(
            f"{city['name']} saved successfully -> {filepath}"
        )

    logger.success("Weather extraction finished successfully.")


if __name__ == "__main__":
    main()