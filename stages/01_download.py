import os
from huggingface_hub import hf_hub_download
import shutil

def download_data():
    print("Downloading data/all.parquet from jglaser/binding_affinity...")
    
    os.makedirs("download", exist_ok=True)
    
    # Download the aggregated parquet file
    # We suspect 'data/all.parquet' is the main dataset based on the file listing.
    file_path = hf_hub_download(
        repo_id="jglaser/binding_affinity",
        filename="data/all.parquet",
        repo_type="dataset"
    )
    
    output_path = "download/binding_affinity.parquet"
    print(f"Copying {file_path} to {output_path}...")
    shutil.copy(file_path, output_path)
    print("Done.")

if __name__ == "__main__":
    download_data()
