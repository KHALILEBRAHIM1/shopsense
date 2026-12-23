import json
from pathlib import Path


DATA_FILE = Path(__file__).parent / "products.json"


def export_products(products):
    try:
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(products, file, indent=4)

        print("Products exported successfully!")

    except OSError as error:
        print("Export error:", error)


def import_products():
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            products = json.load(file)

        if not isinstance(products, list):
            raise ValueError("Invalid product data")

        print("Products imported successfully!")
        return products

    except FileNotFoundError:
        print("File not found!")
        return []

    except (json.JSONDecodeError, ValueError):
        print("Invalid product data!")
        return []


def remove_duplicates(products):
    unique_products = []
    seen_ids = set()

    for product in products:
        if product["id"] not in seen_ids:
            unique_products.append(product)
            seen_ids.add(product["id"])

    return unique_products


def display_products(products):
    print("\n===== PRODUCT LIST =====")

    for product in products:
        print(
            f"ID: {product['id']} | "
            f"Name: {product['title']} | "
            f"Category: {product['category']} | "
            f"Price: {product['price']} | "
            f"Quantity: {product['quantity']} | "
            f"Rating: {product['rating']}"
        )


def main():
    products = [
        {
            "id": 1,
            "title": "Laptop",
            "category": "Electronics",
            "price": 750.0,
            "quantity": 5,
            "rating": 4.5
        },
        {
            "id": 2,
            "title": "Phone",
            "category": "Electronics",
            "price": 400.0,
            "quantity": 10,
            "rating": 4.2
        },
        {
            "id": 3,
            "title": "Notebook",
            "category": "Stationery",
            "price": 5.0,
            "quantity": 20,
            "rating": 4.0
        },
        {
            "id": 1,
            "title": "Laptop",
            "category": "Electronics",
            "price": 750.0,
            "quantity": 5,
            "rating": 4.5
        }
    ]

    export_products(products)

    imported_products = import_products()

    unique_products = remove_duplicates(imported_products)

    display_products(unique_products)

    print("\nTotal unique products:", len(unique_products))


if __name__ == "__main__":
    main()