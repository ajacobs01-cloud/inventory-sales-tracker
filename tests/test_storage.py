
import os
import sys
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), "../src"))
)

from models import Product
from storage import load_products, save_products


class TestStorage(unittest.TestCase):

    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.test_file = Path(self.temp_directory.name) / "products.json"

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

    def tearDown(self):
        self.temp_directory.cleanup()

    def test_save_and_reload_products(self):
        with patch("storage.DATA_FILE", self.test_file):
            save_products(self.products)
            loaded_products = load_products()

        self.assertIn("MUG-001", loaded_products)
        self.assertEqual(
            loaded_products["MUG-001"].name,
            "Ceramic Mug"
        )
        self.assertEqual(
            loaded_products["MUG-001"].quantity,
            10
        )

    def test_missing_file_returns_empty_inventory(self):
        with patch("storage.DATA_FILE", self.test_file):
            loaded_products = load_products()

        self.assertEqual(loaded_products, {})

    def test_malformed_json_preserves_existing_inventory(self):
        self.test_file.write_text(
            "{ this is not valid JSON",
            encoding="utf-8"
        )

        with patch("storage.DATA_FILE", self.test_file):
            loaded_products = load_products(self.products)

        self.assertIs(loaded_products, self.products)
        self.assertEqual(
            loaded_products["MUG-001"].quantity,
            10
        )

    def test_invalid_product_data_preserves_existing_inventory(self):
        self.test_file.write_text(
            json.dumps([{"sku": "MUG-002"}]),
            encoding="utf-8"
        )

        with patch("storage.DATA_FILE", self.test_file):
            loaded_products = load_products(self.products)

        self.assertIs(loaded_products, self.products)
        self.assertIn("MUG-001", loaded_products)


if __name__ == "__main__":
    unittest.main()
