import json
from pathlib import Path

import pandas as pd

from src.transform.weather_transformer import WeatherTransformer
from src.utils.logger import get_logger


logger = get_logger()


class TransformRunner:
    """
    Lee todos los JSON validados y los transforma
    en un único DataFrame.
    """

    def __init__(self):

        self.transformer = WeatherTransformer()

        self.validated_path = Path("data/validated")

    def run(self) -> pd.DataFrame:

        logger.info("Starting transformation process...")

        json_files = sorted(
            self.validated_path.glob("*.json")
        )

        if not json_files:
            raise FileNotFoundError(
                "No JSON files found in data/validated"
            )

        dataframes = []

        for file in json_files:

            logger.info(f"Processing {file.name}")

            city_name = (
                file.stem
                .split("_202")[0]
                .replace("_", " ")
                .title()
            )

            with open(file, encoding="utf-8") as f:
                data = json.load(f)

            df = self.transformer.transform(
                city_name,
                data
            )

            dataframes.append(df)

        final_df = pd.concat(
            dataframes,
            ignore_index=True
        )

        logger.success("Transformation completed.")

        logger.info(f"Rows : {len(final_df)}")

        logger.info(f"Columns : {len(final_df.columns)}")

        return final_df


def main():

    runner = TransformRunner()

    dataframe = runner.run()

    print()

    print(dataframe.head())

    print()

    print(dataframe.info())


if __name__ == "__main__":
    main()