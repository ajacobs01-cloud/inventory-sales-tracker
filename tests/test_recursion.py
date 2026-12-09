
import os
import sys
import unittest

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), "../src"))
)

from models import Product
from recursion import recursive_total_quantity


class TestRecursiveInventory(unittest.TestCase):

    def setUp(self):
        self.products = [
            Product("MUG-001", "Ceramic Mug", "Kitchen", 8.50, 10, 3),
            Product("NOTE-002", "Lined Notebook", "Stationery", 4.25, 20, 5),
            Product("BAG-003", "Canvas Tote Bag", "Accessories", 12.00, 5, 2)
        ]

    def test_total_quantity_multiple_products(self):
        self.assertEqual(
            recursive_total_quantity(self.products),
            35
        )

    def test_empty_product_list(self):
        self.assertEqual(
            recursive_total_quantity([]),
            0
        )

    def test_single_product(self):
        self.assertEqual(
            recursive_total_quantity([self.products[0]]),
            10
        )

    def test_product_with_zero_quantity(self):
        product = Product(
            "PEN-004", "Blue Pen", "Stationery", 1.50, 0, 3
        )

        self.assertEqual(
            recursive_total_quantity([product]),
            0
        )


if __name__ == "__main__":
    unittest.main()
