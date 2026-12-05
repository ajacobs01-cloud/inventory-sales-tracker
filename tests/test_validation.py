
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from validation import add_product, record_sale


def create_sample_products():
    return {
        "MUG-001": {
            "sku": "MUG-001",
            "name": "Ceramic Mug",
            "category": "Kitchen",
            "unit_price": 8.50,
            "quantity": 24,
            "low_stock_threshold": 5,
            "active": True
        }
    }


# Test 1: Valid sale
products = create_sample_products()
sales = []

record_sale(products, sales, "MUG-001", 3)

assert products["MUG-001"]["quantity"] == 21
assert len(sales) == 1

print("Test 1 passed: Valid sale")


# Test 2: Duplicate SKU
products = create_sample_products()

try:
    add_product(products, "MUG-001", "Another Mug",
                "Kitchen", 5.00, 10, 3)
except ValueError:
    assert len(products) == 1
    print("Test 2 passed: Duplicate SKU rejected")


# Test 3: Blank product name
products = create_sample_products()

try:
    add_product(products, "PLATE-001", " ",
                "Kitchen", 10.00, 5, 2)
except ValueError:
    assert "PLATE-001" not in products
    print("Test 3 passed: Blank name rejected")


# Test 4: Overselling inventory
products = create_sample_products()
sales = []

try:
    record_sale(products, sales, "MUG-001", 30)
except ValueError:
    assert products["MUG-001"]["quantity"] == 24
    assert len(sales) == 0
    print("Test 4 passed: Oversell rejected without changes")
