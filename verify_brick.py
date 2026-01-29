import pandas as pd
import sys

try:
    df = pd.read_parquet("brick/data.parquet")
    print(f"Read {len(df)} rows.")
    print(f"Columns: {df.columns.tolist()}")
    # check types
    print(df.dtypes)
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
