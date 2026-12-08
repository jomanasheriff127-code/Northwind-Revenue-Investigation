from pathlib import Path
from getpass import getpass

import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"

# 1. Secure database connection
password = getpass("Enter MySQL root password: ")

url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password=password,
    host="localhost",
    port=3306,
    database="northwind_analytics"
)

engine = create_engine(url)

# 2. Import order respects foreign key dependencies
tables = [
    "categories",
    "customers",
    "employees",
    "shippers",
    "products",
    "orders",
    "order_details"
]

expected_counts = {
    "categories": 8,
    "customers": 91,
    "employees": 9,
    "shippers": 3,
    "products": 77,
    "orders": 830,
    "order_details": 2155
}

print("\nNORTHWIND DATA IMPORT")
print("=" * 60)

# 3. Import all datasets in a transaction
with engine.begin() as conn:

    print("Database connection successful.")

    # Ensure tables are empty before importing
    for table in tables:
        count = conn.execute(
            text(f"SELECT COUNT(*) FROM `{table}`")
        ).scalar()

        if count != 0:
            raise RuntimeError(
                f"{table} is not empty. Import stopped."
            )

    for table in tables:

        file = PROCESSED / f"{table}.csv"
        df = pd.read_csv(file)

        if table == "orders":
            for col in [
                "orderDate",
                "requiredDate",
                "shippedDate"
            ]:
                df[col] = pd.to_datetime(
                    df[col]
                ).dt.date

        df.to_sql(
            name=table,
            con=conn,
            if_exists="append",
            index=False,
            chunksize=500
        )

        print(f"Imported {table}: {len(df):,} rows")

    # 4. Verify imported records
    print("\nIMPORT VALIDATION")
    print("=" * 60)

    total = 0

    for table in tables:

        actual = conn.execute(
            text(f"SELECT COUNT(*) FROM `{table}`")
        ).scalar()

        expected = expected_counts[table]

        if actual != expected:
            raise RuntimeError(
                f"Row count mismatch in {table}"
            )

        print(
            f"{table}: "
            f"Expected = {expected}, "
            f"Actual = {actual} | PASS"
        )

        total += actual

    print(f"\nTotal imported records: {total:,}")

engine.dispose()

print("\nDATABASE IMPORT COMPLETED SUCCESSFULLY")