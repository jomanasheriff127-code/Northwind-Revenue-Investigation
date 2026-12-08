from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_DATA = ROOT / "data" / "raw"

print("=" * 60)
print("NORTHWIND TRADERS - INITIAL DATA INSPECTION")
print("=" * 60)

for file in sorted(RAW_DATA.glob("*.csv")):

    if file.name == "data_dictionary.csv":
        continue

    try:
        df = pd.read_csv(file)
    except UnicodeDecodeError:
        df = pd.read_csv(file, encoding="latin1")

    print(f"\n{'=' * 60}")
    print(f"DATASET: {file.name}")
    print(f"{'=' * 60}")

    print(f"Rows: {df.shape[0]:,}")
    print(f"Columns: {df.shape[1]}")

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    print(f"\nDuplicate rows: {df.duplicated().sum()}")

    print("\nFirst 3 records:")
    print(df.head(3).to_string(index=False))

print("\nDATA INSPECTION COMPLETED")