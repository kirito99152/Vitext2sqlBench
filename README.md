# SEACrowd/vitext2sql Extraction & Normalization

This project contains scripts to download, extract, and normalize SQL queries from the `SEACrowd/vitext2sql` dataset.

## Prerequisites

- Python 3.8+
- `pip`

## Setup

1.  Create a virtual environment:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
    *Note: This project requires `datasets<3.0.0` due to compatibility issues with the dataset loading script.*

## Scripts

### 1. `test_vitext2sql.py`
Downloads the dataset and displays the first 5 samples from the training set.
```bash
python test_vitext2sql.py
```

### 2. `extract_sql.py`
Extracts raw SQL queries from all splits (train, validation, test) into `sql_commands.log`.
```bash
python extract_sql.py
```

### 3. `extract_and_normalize.py` (*Recommended*)
Extracts SQL queries and applies normalization:
-   Removes Vietnamese accents (e.g., `tạp_chí` -> `tap_chi`).
-   Replaces spaces in identifiers with underscores (e.g., `nhật ký` -> `nhat_ky`).
-   Preserves SQL keywords and string literals.

Output is saved to `sql_commands_normalized.log`.
```bash
python extract_and_normalize.py
```

### 4. `inspect_tokens.py` & `inspect_schema.py`
Utility scripts used for analysis of the dataset structure and tokenization.
