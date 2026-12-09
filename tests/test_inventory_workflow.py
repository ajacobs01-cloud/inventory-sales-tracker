
import os
import sys
import unittest

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), "../src"))
)

from models import Product
from inventory import complete_sale


class TestInventoryWorkflow(unittest.TestCase):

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
        self.sales = []

    def test_successful_sale_updates_inventory(self):
        transactions = []

        transaction = complete_sale(
            self.products, transactions, "MUG-001", 2
        )

        self.assertEqual(transaction.subtotal, 17.00)
        self.assertEqual(transaction.quantity, 2)
        self.assertEqual(transaction.sku, "MUG-001")
        self.assertEqual(transaction.transaction_type(), "Sale")

        self.assertEqual(
            self.products["MUG-001"].quantity,
            8
        )

        self.assertEqual(len(transactions), 1)

    def test_oversell_does_not_change_inventory(self):
        with self.assertRaises(ValueError):
            complete_sale(
                self.products, self.sales, "MUG-001", 20
            )

        self.assertEqual(self.products["MUG-001"].quantity, 10)

    def test_oversell_does_not_change_sales_history(self):
        with self.assertRaises(ValueError):
            complete_sale(
                self.products, self.sales, "MUG-001", 20
            )

        self.assertEqual(self.sales, [])

    def test_zero_quantity_is_rejected(self):
        with self.assertRaises(ValueError):
            complete_sale(
                self.products, self.sales, "MUG-001", 0
            )

        self.assertEqual(self.products["MUG-001"].quantity, 10)
        self.assertEqual(self.sales, [])

    def test_missing_product_is_rejected(self):
        with self.assertRaises(KeyError):
            complete_sale(
                self.products, self.sales, "BAD-999", 1
            )

        self.assertEqual(self.products["MUG-001"].quantity, 10)
        self.assertEqual(self.sales, [])

    def test_lowercase_sku_is_accepted(self):
        complete_sale(
            self.products, self.sales, "mug-001", 1
        )

        self.assertEqual(self.products["MUG-001"].quantity, 9)
        self.assertEqual(len(self.sales), 1)


if __name__ == "__main__":
    unittest.main()
