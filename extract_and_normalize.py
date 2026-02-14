from datasets import load_dataset
from unidecode import unidecode
import os

# Load dataset
dataset_name = "SEACrowd/vitext2sql"
output_file = "sql_commands_normalized.log"

print(f"Loading dataset: {dataset_name}")
try:
    ds = load_dataset(dataset_name, trust_remote_code=True)
    
    count = 0
    with open(output_file, "w", encoding="utf-8") as f:
        for split in ds.keys():
            print(f"Processing split: {split}...")
            f.write(f"-- Split: {split}\n")
            
            for item in ds[split]:
                toks = item.get('query_toks', [])
                if not toks:
                    # Fallback to query split if tokens missing (unlikely)
                    toks = item.get('query', '').split()

                normalized_toks = []
                for tok in toks:
                    # Check if token is a string literal
                    if (tok.startswith('"') and tok.endswith('"')) or \
                       (tok.startswith("'") and tok.endswith("'")):
                        # Preserve string literals exactly as is
                        normalized_toks.append(tok)
                    else:
                        # Normalize identifiers/keywords:
                        # 1. Unidecode to remove accents (e.g. 'tạp_chí' -> 'tap_chi')
                        # 2. Replace spaces with underscores (e.g. 'người dùng' -> 'nguoi_dung')
                        # Note: unidecode handles the accent removal.
                        # We apply unidecode first, then replace spaces.
                        norm = unidecode(tok)
                        norm = norm.replace(' ', '_')
                        normalized_toks.append(norm)
                
                # Join tokens with space
                sql = " ".join(normalized_toks)
                
                if sql:
                    if not sql.endswith(';'):
                        sql += ';'
                    f.write(f"{sql}\n")
                    count += 1
            
            f.write("\n")
            
    print(f"Done! Extracted and normalized {count} SQL commands to {output_file}")

except Exception as e:
    print(f"Error: {e}")
