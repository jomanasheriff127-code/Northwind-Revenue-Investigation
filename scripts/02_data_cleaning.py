from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"

PROCESSED.mkdir(parents=True, exist_ok=True)

datasets = {}

# 1. Load and standardize datasets
for file in sorted(RAW.glob("*.csv")):

    if file.name == "data_dictionary.csv":
        continue

    try:
        df = pd.read_csv(file)
    except UnicodeDecodeError:
        df = pd.read_csv(file, encoding="latin1")

    df.columns = df.columns.str.strip()

    for col in df.select_dtypes(include="object"):
        df[col] = df[col].str.strip()
        df[col] = df[col].replace("", pd.NA)

    df = df.drop_duplicates()

    datasets[file.stem] = df

# 2. Convert date columns
orders = datasets["orders"]

for col in ["orderDate", "requiredDate", "shippedDate"]:
    original = orders[col].copy()

    orders[col] = pd.to_datetime(
        orders[col], errors="coerce"
    )

    invalid = original.notna() & orders[col].isna()

    print(f"Invalid {col}: {invalid.sum()}")

# 3. Flag missing shipping dates
orders["shippingStatus"] = orders["shippedDate"].apply(
    lambda x: "No shipping date recorded"
    if pd.isna(x)
    else "Shipped"
)

# 4. Preserve missing manager information
employees = datasets["employees"]
employees["reportsTo"] = employees["reportsTo"].astype("Int64")

# 5. Validate primary keys
primary_keys = {
    "categories": ["categoryID"],
    "customers": ["customerID"],
    "employees": ["employeeID"],
    "orders": ["orderID"],
    "order_details": ["orderID", "productID"],
    "products": ["productID"],
    "shippers": ["shipperID"]
}

print("\nPRIMARY KEY VALIDATION")

for name, keys in primary_keys.items():

    df = datasets[name]

    duplicates = df.duplicated(subset=keys).sum()
    missing = df[keys].isna().any(axis=1).sum()

    print(
        f"{name}: "
        f"Duplicate keys = {duplicates}, "
        f"Missing keys = {missing}"
    )

# 6. Validate foreign keys
relationships = [
    ("orders", "customerID", "customers", "customerID"),
    ("orders", "employeeID", "employees", "employeeID"),
    ("orders", "shipperID", "shippers", "shipperID"),
    ("order_details", "orderID", "orders", "orderID"),
    ("order_details", "productID", "products", "productID"),
    ("products", "categoryID", "categories", "categoryID"),
    ("employees", "reportsTo", "employees", "employeeID")
]

print("\nFOREIGN KEY VALIDATION")

for child, child_key, parent, parent_key in relationships:

    values = datasets[child][child_key].dropna()

    unmatched = (
        ~values.isin(datasets[parent][parent_key])
    ).sum()

    print(
        f"{child}.{child_key} -> "
        f"{parent}.{parent_key}: "
        f"{unmatched} unmatched records"
    )

# 7. Validate numerical values
details = datasets["order_details"]

print("\nNUMERICAL VALIDATION")

print("Non-positive quantities:",
      (details["quantity"] <= 0).sum())

print("Negative prices:",
      (details["unitPrice"] < 0).sum())

print("Invalid discounts:",
      (~details["discount"].between(0, 1)).sum())

print("Negative freight:",
      (orders["freight"] < 0).sum())

# 8. Validate dates
print("\nDATE VALIDATION")

print("First order date:", orders["orderDate"].min())
print("Last order date:", orders["orderDate"].max())

print("Shipping before order date:",
      (orders["shippedDate"] < orders["orderDate"]).sum())

print("Required date before order date:",
      (orders["requiredDate"] < orders["orderDate"]).sum())

print("Orders without shipping date:",
      orders["shippedDate"].isna().sum())

# 9. Export processed datasets
print("\nEXPORTING DATASETS")

for name, df in datasets.items():

    output = PROCESSED / f"{name}.csv"

    df.to_csv(output, index=False)

    print(f"Saved {name}.csv: {len(df)} rows")

print("\nDATA CLEANING AND VALIDATION COMPLETED")