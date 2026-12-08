
import json
from pathlib import Path

from models import Product


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "products.json"


def load_products(existing_products=None):
    """Load products from JSON without replacing valid data on failure."""

    if existing_products is None:
        existing_products = {}

    if not DATA_FILE.exists():
        print("Product data file not found. Starting with empty inventory.")
        return existing_products

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            product_list = json.load(file)

        if not isinstance(product_list, list):
            raise ValueError("Product data must contain a JSON list.")

        loaded_products = {}

        for product_data in product_list:
            if not isinstance(product_data, dict):
                raise ValueError("Each product record must be an object.")

            product = Product(**product_data)

            if product.sku in loaded_products:
                raise ValueError(
                    f"Duplicate product SKU found: {product.sku}"
                )

            loaded_products[product.sku] = product

        return loaded_products

    except (json.JSONDecodeError, OSError, ValueError, TypeError, KeyError) as error:
        print(f"Could not load product data: {error}")
        print("Keeping the existing in-memory inventory.")
        return existing_products


def save_products(products):
    """Save Product objects to JSON safely."""

    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    product_list = [
        product.to_dict()
        for product in products.values()
    ]

    temporary_file = DATA_FILE.with_suffix(".tmp")

    with open(temporary_file, "w", encoding="utf-8") as file:
        json.dump(product_list, file, indent=4)

    # Replace the previous file only after the new file is written.
    temporary_file.replace(DATA_FILE)
