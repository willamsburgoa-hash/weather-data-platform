import requests


class WeatherClient:

    def __init__(self):
        self.base_url = "https://api.open-meteo.com/v1/forecast"
        self.session = requests.Session()

    def build_url(self, latitude, longitude):
        return (
            f"{self.base_url}"
            f"?latitude={latitude}"
            f"&longitude={longitude}"
            f"&current_weather=true"
        )

    def get_weather(self, latitude, longitude):
        url = self.build_url(latitude, longitude)

        response = self.session.get(url)

        response.raise_for_status()
        return response.json()
