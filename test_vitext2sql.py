from datasets import load_dataset
import pandas as pd

# Load dataset
dataset_name = "SEACrowd/vitext2sql"
print(f"Loading dataset: {dataset_name}")
try:
    ds = load_dataset(dataset_name, trust_remote_code=True)
    print("Dataset loaded successfully.")
    
    # Print dataset structure
    print("\nDataset Structure:")
    print(ds)

    # Print first sample from train split if available
    if 'train' in ds:
        print("\nFirst 5 samples from 'train' split:")
        df = pd.DataFrame(ds['train'].select(range(5)))
        print(df.to_markdown(index=False))
except Exception as e:
    print(f"Error loading dataset: {e}")
