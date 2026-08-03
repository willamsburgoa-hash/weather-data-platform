from typing import Tuple, List


class WeatherValidator:
    """
    Validates the basic structure of the response
    obtained from Open-Meteo.
    """

    REQUIRED_FIELDS = [
        "latitude",
        "longitude",
        "generationtime_ms",
        "utc_offset_seconds",
        "timezone",
        "timezone_abbreviation",
        "elevation",
        "hourly_units",
        "hourly"
    ]

    REQUIRED_HOURLY_FIELDS = [
        "time",
        "temperature_2m",
        "relative_humidity_2m",
        "precipitation",
        "cloud_cover",
        "pressure_msl",
        "wind_speed_10m"
    ]

    def validate(self, data: dict) -> Tuple[bool, List[str]]:
        """
        
        Validates the JSON downloaded from Open-Meteo..

        Returns
        -------
        (is_valid, errors)
        """

        errors = []

        if not isinstance(data, dict):
            errors.append("Response is not a dictionary.")
            return False, errors

        # Validar campos principales
        for field in self.REQUIRED_FIELDS:

            if field not in data:
                errors.append(f"Missing field: {field}")

        if "hourly" not in data:
            return False, errors

        hourly = data["hourly"]

        if not isinstance(hourly, dict):
            errors.append("Field 'hourly' must be a dictionary.")
            return False, errors

        # Validar variables horarias
        for field in self.REQUIRED_HOURLY_FIELDS:

            if field not in hourly:
                errors.append(f"Missing hourly field: {field}")

        # Validar coordenadas
        latitude = data.get("latitude")
        longitude = data.get("longitude")

        if latitude is None:
            errors.append("Latitude cannot be null.")

        if longitude is None:
            errors.append("Longitude cannot be null.")

        # Validar rango de coordenadas
        if latitude is not None:

            if not (-90 <= latitude <= 90):
                errors.append("Latitude out of range.")

        if longitude is not None:

            if not (-180 <= longitude <= 180):
                errors.append("Longitude out of range.")

        return len(errors) == 0, errors