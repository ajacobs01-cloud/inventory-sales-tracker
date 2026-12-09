
import os
import sys
import unittest

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), "../src"))
)

from models import Product
from inventory import restock_product, complete_sale, update_product


class TestInventoryReliability(unittest.TestCase):

    def setUp(self):
        self.products = {
            "MUG-001": Product(
                "MUG-001",
                "Ceramic Mug",
                "Kitchen",
                8.50,
                10,
                3
            )
        }
        self.transactions = []

    def test_negative_restock_rejected(self):
        with self.assertRaises(ValueError):
            restock_product(
                self.products, "MUG-001", -5, self.transactions
            )

        self.assertEqual(self.products["MUG-001"].quantity, 10)
        self.assertEqual(len(self.transactions), 0)

    def test_zero_restock_rejected(self):
        with self.assertRaises(ValueError):
            restock_product(
                self.products, "MUG-001", 0, self.transactions
            )

        self.assertEqual(self.products["MUG-001"].quantity, 10)

    def test_negative_sale_rejected(self):
        with self.assertRaises(ValueError):
            complete_sale(
                self.products, self.transactions, "MUG-001", -2
            )

        self.assertEqual(self.products["MUG-001"].quantity, 10)
        self.assertEqual(len(self.transactions), 0)

    def test_zero_sale_rejected(self):
        with self.assertRaises(ValueError):
            complete_sale(
                self.products, self.transactions, "MUG-001", 0
            )

        self.assertEqual(self.products["MUG-001"].quantity, 10)
        self.assertEqual(len(self.transactions), 0)

    def test_invalid_update_does_not_partially_change_product(self):
        with self.assertRaises(ValueError):
            update_product(
                self.products,
                "MUG-001",
                name="Updated Mug",
                unit_price=-5
            )

        product = self.products["MUG-001"]

        self.assertEqual(product.name, "Ceramic Mug")
        self.assertEqual(product.unit_price, 8.50)


if __name__ == "__main__":
    unittest.main()
