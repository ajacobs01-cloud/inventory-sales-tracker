
import os
import sys
import unittest
from io import StringIO
from contextlib import redirect_stdout

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), "../src"))
)

from models import Product
from transactions import Sale, Restock
from reports import sales_summary_report


class TestSalesReports(unittest.TestCase):

    def setUp(self):
        self.products = {
            "MUG-001": Product(
                "MUG-001", "Ceramic Mug", "Kitchen", 8.50, 10, 3
            ),
            "NOTE-002": Product(
                "NOTE-002", "Lined Notebook", "Stationery",
                4.25, 20, 5
            )
        }

        self.transactions = [
            Sale("T001", "MUG-001", "Ceramic Mug", 2, 8.50),
            Sale("T002", "NOTE-002", "Lined Notebook", 3, 4.25),
            Sale("T003", "MUG-001", "Ceramic Mug", 1, 8.50),
            Restock("T004", "MUG-001", "Ceramic Mug", 5, 8.50)
        ]

    def test_total_revenue(self):
        output = StringIO()

        with redirect_stdout(output):
            sales_summary_report(
                self.products, self.transactions
            )

        self.assertIn("Total Revenue: $38.25", output.getvalue())

    def test_total_units_sold(self):
        output = StringIO()

        with redirect_stdout(output):
            sales_summary_report(
                self.products, self.transactions
            )

        self.assertIn("Total Units Sold: 6", output.getvalue())

    def test_best_seller_tie_rule(self):
        output = StringIO()

        with redirect_stdout(output):
            sales_summary_report(
                self.products, self.transactions
            )

        self.assertIn(
            "Ceramic Mug (MUG-001)",
            output.getvalue()
        )
        self.assertIn(
            "Tie resolved alphabetically by SKU.",
            output.getvalue()
        )

    def test_restock_not_counted_as_sale(self):
        output = StringIO()

        with redirect_stdout(output):
            sales_summary_report(
                self.products, self.transactions
            )

        self.assertIn("Total Units Sold: 6", output.getvalue())
        self.assertNotIn("Total Units Sold: 11", output.getvalue())

    def test_no_sales_message(self):
        output = StringIO()

        with redirect_stdout(output):
            sales_summary_report(self.products, [])

        self.assertIn(
            "No sales have been recorded.",
            output.getvalue()
        )


if __name__ == "__main__":
    unittest.main()
