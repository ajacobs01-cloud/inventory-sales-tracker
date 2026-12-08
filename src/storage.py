
import json
from pathlib import Path

from models import Product


# Find the project's data folder regardless of the working directory.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "products.json"


def load_products():
    """Load products from the JSON file into Product objects."""
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        product_list = json.load(file)

    products = {}

    for product_data in product_list:
        product = Product(**product_data)
        products[product.sku] = product

    return products


def save_products(products):
    """Save Product objects to the JSON file."""
    product_list = [
        product.to_dict()
        for product in products.values()
    ]

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(product_list, file, indent=4)

