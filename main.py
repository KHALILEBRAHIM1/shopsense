import json
from pathlib import Path


def load_products():
    file_path = Path("data/products.json")

    with file_path.open("r", encoding="utf-8") as file:
        products = json.load(file)

    return products


def display_products(products):
    print("\n===== PRODUCT CATALOGUE =====")

    for product in products:
        print("ID:", product["id"])
        print("Name:", product["title"])
        print("Category:", product["category"])
        print("Price:", product["price"], product["currency"])
        print("----------------------------")


def main():
    products = load_products()
    display_products(products)


if __name__ == "__main__":
    main()