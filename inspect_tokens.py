from datasets import load_dataset
import logging

logging.basicConfig(level=logging.ERROR)

dataset_name = "SEACrowd/vitext2sql"
ds = load_dataset(dataset_name, trust_remote_code=True)

print("--- Inspecting Tokens ---")
# Check a few samples from train, looking for complex ones
for i in range(10):
    item = ds['train'][i]
    print(f"Original: {item['query']}")
    print(f"Tokens:   {item['query_toks']}")
    print("-" * 20)

# Check for the specific example user mentioned if possible, or similar joins
identifier_with_spaces = [x for x in ds['train'] if ' ' in x['query'] and 'join' in x['query']]
if identifier_with_spaces:
    print("\n--- Complex Join Sample ---")
    item = identifier_with_spaces[0]
    print(f"Original: {item['query']}")
    print(f"Tokens:   {item['query_toks']}")
