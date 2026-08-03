import json

from src.validation.weather_validator import WeatherValidator

validator = WeatherValidator()

with open(
    "data/raw/la_paz_20260803_142903.json",
    encoding="utf-8"
) as f:

    data = json.load(f)

valid, errors = validator.validate(data)

print(valid)

print(errors)