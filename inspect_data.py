import pandas as pd

try:
    df = pd.read_parquet("download/binding_affinity.parquet")
    print(df.info())
    print(df.head())
    print("Columns:", df.columns.tolist())
except Exception as e:
    print(e)
