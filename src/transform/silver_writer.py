from pathlib import Path

import pandas as pd

from src.utils.logger import get_logger

logger = get_logger()


class SilverWriter:
    """
    Guarda un DataFrame en formato Parquet.
    """

    def __init__(self):

        self.output_path = Path("data/silver")

        self.output_path.mkdir(
            exist_ok=True
        )

    def save(self, dataframe: pd.DataFrame):

        output_file = (
            self.output_path /
            "weather.parquet"
        )

        dataframe.to_parquet(
            output_file,
            engine="pyarrow",
            index=False
        )

        logger.success(
            f"Silver dataset saved: {output_file}"
        )

        return output_file