import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import os

def build_brick():
    print("Loading data...")
    df = pd.read_parquet("download/binding_affinity.parquet")
    
    print(f"Original shape: {df.shape}")
    
    # Use smiles_can as the primary smiles if available
    if 'smiles_can' in df.columns:
        # Keep original smiles just in case
        if 'smiles' in df.columns:
            df = df.rename(columns={'smiles': 'smiles_raw'})
        df = df.rename(columns={'smiles_can': 'smiles'})
    
    # Standardize column names
    # The dataset has 'seq', 'smiles', 'neg_log10_affinity_M', 'affinity_uM'
    
    # Ensure no duplicates
    df = df.drop_duplicates(subset=['smiles', 'seq'])
    
    # Drop rows with missing essential data
    df = df.dropna(subset=['smiles', 'seq', 'neg_log10_affinity_M'])
    
    print(f"Shape after cleaning: {df.shape}")
    
    # Select final columns
    final_cols = ['smiles', 'seq', 'neg_log10_affinity_M', 'affinity_uM']
    # Add raw smiles if exists
    if 'smiles_raw' in df.columns:
        final_cols.append('smiles_raw')
        
    df = df[final_cols]
    
    os.makedirs("brick", exist_ok=True)
    output_path = "brick/data.parquet"
    
    print(f"Writing {len(df)} records to {output_path}...")
    table = pa.Table.from_pandas(df)
    pq.write_table(table, output_path)
    print("Done.")

if __name__ == "__main__":
    build_brick()
