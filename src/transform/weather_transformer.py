import pandas as pd


class WeatherTransformer:
    """
    Converts validated Open-Meteo JSON
    into a tabular DataFrame.
    """

    def transform(self, city_name: str, data: dict) -> pd.DataFrame:

        hourly = data["hourly"]

        dataframe = pd.DataFrame(
            {
                "timestamp": hourly["time"],
                "temperature": hourly["temperature_2m"],
                "humidity": hourly["relative_humidity_2m"],
                "precipitation": hourly["precipitation"],
                "pressure": hourly["pressure_msl"],
                "cloud_cover": hourly["cloud_cover"],
                "wind_speed": hourly["wind_speed_10m"],
            }
        )

        dataframe.insert(0, "city", city_name)

        dataframe.insert(1, "latitude", data["latitude"])

        dataframe.insert(2, "longitude", data["longitude"])

        dataframe["timestamp"] = pd.to_datetime(
            dataframe["timestamp"]
        )

        dataframe = dataframe.sort_values(
            "timestamp"
        ).reset_index(drop=True)

        return dataframe