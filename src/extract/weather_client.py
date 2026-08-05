import requests


class WeatherClient:
    """
    Cliente HTTP para consultar la API de Open-Meteo.
    """

    def __init__(self):
        self.base_url = "https://api.open-meteo.com/v1/forecast"
        self.session = requests.Session()

    def build_url(self, latitude: float, longitude: float):
        """
        Construye la URL de consulta.
        """

        params = {
            "latitude": latitude,
            "longitude": longitude,
            "hourly": ",".join(
                [
                    "temperature_2m",
                    "relative_humidity_2m",
                    "precipitation",
                    "cloud_cover",
                    "pressure_msl",
                    "wind_speed_10m",
                ]
            ),
            "timezone": "auto",
        }

        request = requests.Request(
            method="GET", url=self.base_url, params=params
        ).prepare()

        return request.url

    def get_weather(self, latitude: float, longitude: float):
        """
        Obtiene los datos meteorológicos.
        """

        url = self.build_url(latitude, longitude)

        response = self.session.get(url, timeout=30)

        response.raise_for_status()

        return response.json()
