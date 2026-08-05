from src.database.repository import WeatherRepository

repo = WeatherRepository()

repo.insert_dataframe()

print()

print("=" * 60)
print("CARGA FINALIZADA")
print("=" * 60)