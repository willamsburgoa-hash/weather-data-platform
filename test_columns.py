import pandas as pd

df = pd.read_parquet("data/silver/weather.parquet")

print(df.columns.tolist())