import pandas as pd


class DataQualityValidator:
    """
    Valida la calidad de los datos contenidos
    en un DataFrame.
    """

    def validate(self, dataframe: pd.DataFrame):

        errors = []

        valid_df = dataframe.copy()

        # Temperatura
        invalid = (
            (valid_df["temperature"] < -60)
            |
            (valid_df["temperature"] > 60)
        )

        if invalid.any():
            errors.append(
                f"Invalid temperature rows: {invalid.sum()}"
            )

        valid_df = valid_df[~invalid]

        # Humedad

        invalid = (
            (valid_df["humidity"] < 0)
            |
            (valid_df["humidity"] > 100)
        )

        if invalid.any():
            errors.append(
                f"Invalid humidity rows: {invalid.sum()}"
            )

        valid_df = valid_df[~invalid]

        # Precipitación

        invalid = (
            valid_df["precipitation"] < 0
        )

        if invalid.any():
            errors.append(
                f"Invalid precipitation rows: {invalid.sum()}"
            )

        valid_df = valid_df[~invalid]

        # Presión

        invalid = (
            (valid_df["pressure"] < 800)
            |
            (valid_df["pressure"] > 1100)
        )

        if invalid.any():
            errors.append(
                f"Invalid pressure rows: {invalid.sum()}"
            )

        valid_df = valid_df[~invalid]

        # Nubosidad

        invalid = (
            (valid_df["cloud_cover"] < 0)
            |
            (valid_df["cloud_cover"] > 100)
        )

        if invalid.any():
            errors.append(
                f"Invalid cloud cover rows: {invalid.sum()}"
            )

        valid_df = valid_df[~invalid]

        # Velocidad del viento

        invalid = (
            valid_df["wind_speed"] < 0
        )

        if invalid.any():
            errors.append(
                f"Invalid wind speed rows: {invalid.sum()}"
            )

        valid_df = valid_df[~invalid]

        valid_df = valid_df.reset_index(drop=True)

        return valid_df, errors