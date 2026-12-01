import pandas as pd

id_series = pd.read_csv("./input.txt", header=None).squeeze("columns")

print(id_series.value_counts().sort_values(ascending=False).head(3).keys().to_series().prod())

print(id_series.value_counts().sort_values(ascending=True).head(3).keys().to_series().prod())
