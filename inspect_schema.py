from datasets import load_dataset
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

dataset_name = "SEACrowd/vitext2sql"

try:
    # Load dataset
    ds = load_dataset(dataset_name, trust_remote_code=True)
    
    # Check if there is a separate 'tables' or 'schemas' split/subset
    print("Available keys in dataset:", ds.keys())
    
    # Inspect the first item's 'db_id' and if there's any side-channel info
    first_item = ds['train'][0]
    print("\nSample Item:")
    print(f"DB ID: {first_item['db_id']}")
    print(f"Query: {first_item['query']}")
    print(f"SQL Structure: {first_item['sql']}")
    
    # Often in Spider-like datasets, there might be a separate load for tables
    # Let's check if we can load a 'tables' config or similar if it exists in SEACrowd
    # or if we have to look at the dataset builder
    
except Exception as e:
    print(f"Error: {e}")
