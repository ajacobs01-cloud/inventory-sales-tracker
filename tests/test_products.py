
import sys
from pathlib import Path
import unittest

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "src")
)

from models import Product


class TestProduct(unittest.TestCase):

    def setUp(self):
        self.product = Product(
            "MUG-001",
            "Ceramic Mug",
            "Kitchen",
            8.50,
            24,
            5
        )

    def test_product_creation(self):
        self.assertEqual(self.product.sku, "MUG-001")
        self.assertEqual(self.product.quantity, 24)

    def test_invalid_initial_quantity(self):
        with self.assertRaises(ValueError):
            Product(
                "BAD-001", "Bad Product", "Test",
                5.00, -1, 5
            )

    def test_successful_restock(self):
        self.product.restock(5)
        self.assertEqual(self.product.quantity, 29)

    def test_invalid_restock_quantity(self):
        with self.assertRaises(ValueError):
            self.product.restock(-5)

        self.assertEqual(self.product.quantity, 24)

    def test_successful_sale(self):
        sale = self.product.sell(3)

        self.assertEqual(self.product.quantity, 21)
        self.assertEqual(sale["subtotal"], 25.50)

    def test_overselling_rejected(self):
        with self.assertRaises(ValueError):
            self.product.sell(30)

        self.assertEqual(self.product.quantity, 24)

    def test_low_stock_detection(self):
        low_stock_product = Product(
            "BAG-003", "Canvas Tote Bag", "Accessories",
            12.00, 3, 5
        )

        self.assertTrue(low_stock_product.is_low_stock())
        self.assertFalse(self.product.is_low_stock())

    def test_zero_sale_quantity_rejected(self):
        with self.assertRaises(ValueError):
            self.product.sell(0)

        self.assertEqual(self.product.quantity, 24)


if __name__ == "__main__":
    unittest.main()
