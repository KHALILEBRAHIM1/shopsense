import pandas as pd
import time
from pathlib import Path


# Project data folder
DATA_DIR = Path(__file__).parent / "data"
DATA_DIR.mkdir(exist_ok=True)


def create_sample_files():
    print("Creating sample product files...")

    total_rows = 100000

    products = pd.DataFrame({
        "product_id": range(1, total_rows + 1),
        "product_name": [
            f"Product_{i}" for i in range(1, total_rows + 1)
        ],
        "category_id": [
            (i % 5) + 1 for i in range(total_rows)
        ],
        "price": [
            round(10 + (i % 100) * 2.5, 2)
            for i in range(total_rows)
        ]
    })

    categories = pd.DataFrame({
        "category_id": [1, 2, 3, 4, 5],
        "category_name": [
            "Electronics",
            "Stationery",
            "Clothing",
            "Food",
            "Accessories"
        ]
    })

    inventory = pd.DataFrame({
        "product_id": range(1, total_rows + 1),
        "quantity": [
            (i % 50) + 1 for i in range(total_rows)
        ]
    })

    # Split products into two files
    products.iloc[:50000].to_csv(
        DATA_DIR / "products_part1.csv", index=False
    )

    products.iloc[50000:].to_csv(
        DATA_DIR / "products_part2.csv", index=False
    )

    categories.to_csv(
        DATA_DIR / "categories.csv", index=False
    )

    inventory.to_csv(
        DATA_DIR / "inventory.csv", index=False
    )

    print("Sample files created successfully!")


def combine_and_validate():
    print("\n===== DATA INTEGRATION =====")

    # Read product files
    part1 = pd.read_csv(DATA_DIR / "products_part1.csv")
    part2 = pd.read_csv(DATA_DIR / "products_part2.csv")

    # 1. CONCAT
    products = pd.concat(
        [part1, part2],
        ignore_index=True
    )

    print("\n1. CONCAT")
    print("Total product records:", len(products))

    # Read categories
    categories = pd.read_csv(DATA_DIR / "categories.csv")

    # 2. MERGE
    merged = pd.merge(
        products,
        categories,
        on="category_id",
        how="left",
        validate="many_to_one"
    )

    print("\n2. MERGE")
    print("Merged records:", len(merged))

    # Read inventory
    inventory = pd.read_csv(DATA_DIR / "inventory.csv")

    # 3. JOIN
    joined = merged.join(
        inventory.set_index("product_id"),
        on="product_id",
        validate="one_to_one"
    )

    print("\n3. JOIN")
    print("Joined records:", len(joined))

    # 4. VALIDATION
    assert len(products) == 100000
    assert len(merged) == 100000
    assert len(joined) == 100000

    assert joined["category_name"].notna().all()
    assert joined["quantity"].notna().all()
    assert joined["product_id"].is_unique

    print("\n4. VALIDATION")
    print("Record counts: PASSED")
    print("Product IDs: UNIQUE")
    print("Category records: PASSED")
    print("Inventory records: PASSED")

    return joined


def compare_performance(df):
    print("\n===== PERFORMANCE COMPARISON =====")

    # Pandas vectorized calculation
    start = time.perf_counter()

    df["total_value"] = df["price"] * df["quantity"]
    pandas_total = df["total_value"].sum()

    pandas_time = time.perf_counter() - start

    # Python loop calculation
    start = time.perf_counter()

    python_total = sum(
        price * quantity
        for price, quantity in zip(
            df["price"], df["quantity"]
        )
    )

    python_time = time.perf_counter() - start

    print("\nPandas Vectorized Calculation")
    print("Total value:", round(pandas_total, 2))
    print("Time:", round(pandas_time, 6), "seconds")

    print("\nPython Loop Calculation")
    print("Total value:", round(python_total, 2))
    print("Time:", round(python_time, 6), "seconds")

    # Compare totals
    assert abs(pandas_total - python_total) < 0.01

    print("\nCalculation totals: MATCHED")

    if pandas_time < python_time:
        print("Pandas was faster in this run.")
    else:
        print("Python loop was faster in this run.")


def main():
    create_sample_files()

    df = combine_and_validate()

    compare_performance(df)

    print("\n===== PROJECT COMPLETED =====")
    print("Dataset size: 100,000 rows")
    print("All operations completed successfully!")


if __name__ == "__main__":
    main()