from datasets import load_dataset
import os

# Load dataset
dataset_name = "SEACrowd/vitext2sql"
output_file = "sql_commands.log"

print(f"Loading dataset: {dataset_name}")
try:
    # Using trust_remote_code=True as established in previous steps
    ds = load_dataset(dataset_name, trust_remote_code=True)
    
    count = 0
    with open(output_file, "w", encoding="utf-8") as f:
        for split in ds.keys():
            print(f"Processing split: {split}...")
            f.write(f"-- Split: {split}\n")
            
            for item in ds[split]:
                sql = item.get('query', '').strip()
                if sql:
                    # Append semicolon if not present, just in case
                    if not sql.endswith(';'):
                        sql += ';'
                    f.write(f"{sql}\n")
                    count += 1
            
            f.write("\n") # formatting
            
    print(f"Done! Extracted {count} SQL commands to {output_file}")

except Exception as e:
    print(f"Error: {e}")
