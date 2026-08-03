import json
from datetime import datetime
from pathlib import Path

from src.config.cities import CITIES
from src.extract.weather_client import WeatherClient
from src.utils.logger import get_logger


logger = get_logger()


def save_raw_data(city_name, data):
    raw_path = Path("data/raw")
    raw_path.mkdir(parents=True, exist_ok=True)

    filename = f"{city_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

    file_path = raw_path / filename

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    return file_path


def main():

    logger.info("Starting weather extraction")

    client = WeatherClient()

    for city_key, city in CITIES.items():

        logger.info(f"Extracting data for {city['name']}")

        weather_data = client.get_weather(
            city["latitude"],
            city["longitude"]
        )

        file_path = save_raw_data(
            city["name"],
            weather_data
        )

        logger.info(f"Saved raw data: {file_path}")


if __name__ == "__main__":
    main()