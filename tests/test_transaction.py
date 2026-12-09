
import os
import sys
import unittest

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), "../src"))
)

from transactions import Transaction, Sale, Restock


class TestTransactions(unittest.TestCase):

    def test_sale_inherits_transaction(self):
        sale = Sale("T001", "MUG-001", "Ceramic Mug", 2, 8.50)

        self.assertIsInstance(sale, Transaction)
        self.assertEqual(sale.transaction_type(), "Sale")

    def test_restock_inherits_transaction(self):
        restock = Restock(
            "T002", "MUG-001", "Ceramic Mug", 5, 8.50
        )

        self.assertIsInstance(restock, Transaction)
        self.assertEqual(restock.transaction_type(), "Restock")

    def test_subtotal_calculation(self):
        sale = Sale("T003", "NOTE-002", "Notebook", 3, 4.25)

        self.assertEqual(sale.subtotal, 12.75)

    def test_transaction_timestamp_exists(self):
        sale = Sale("T004", "BAG-003", "Canvas Tote Bag", 1, 12.00)

        self.assertTrue(sale.timestamp)

    def test_transaction_dictionary(self):
        sale = Sale("T005", "MUG-001", "Ceramic Mug", 2, 8.50)

        transaction_data = sale.to_dict()

        self.assertEqual(transaction_data["type"], "Sale")
        self.assertEqual(transaction_data["quantity"], 2)
        self.assertEqual(transaction_data["subtotal"], 17.00)

    def test_invalid_quantity_rejected(self):
        with self.assertRaises(ValueError):
            Sale("T006", "MUG-001", "Ceramic Mug", 0, 8.50)


if __name__ == "__main__":
    unittest.main()
