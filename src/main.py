
import json
from pathlib import Path

from validation import add_product, record_sale


# Find the project folders regardless of the working directory.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "products.json"


def load_products():
    """Load the sample products from the JSON file."""
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        product_list = json.load(file)

    products = {}

    for product in product_list:
        products[product["sku"]] = product

    return products


def display_menu():
    """Display the application's main menu."""
    print("\n===== INVENTORY AND SALES TRACKER =====")
    print("1. Add Product")
    print("2. Find Product")
    print("3. Restock Product")
    print("4. Record Sale")
    print("5. View Inventory")
    print("6. Quit")


def find_product(products, sku):
    """Find and return a product by its SKU."""
    sku = sku.strip().upper()
    return products.get(sku)


def add_product_prompt(products):
    """Collect product information and add a new product."""
    try:
        sku = input("Enter SKU: ")
        name = input("Enter product name: ")
        category = input("Enter category: ")
        price = float(input("Enter unit price: $"))
        quantity = int(input("Enter starting quantity: "))
        threshold = int(input("Enter low-stock threshold: "))

        product = add_product(
            products, sku, name, category,
            price, quantity, threshold
        )

        print(f"Successfully added {product['name']}!")
        return product

    except ValueError as error:
        print(f"Could not add product: {error}")
        return None


def find_product_prompt(products):
    """Ask for a SKU and display the matching product."""
    sku = input("Enter the product SKU: ")
    product = find_product(products, sku)

    if product is None:
        print("Product not found.")
        return None

    print(f"\nProduct: {product['name']}")
    print(f"SKU: {product['sku']}")
    print(f"Category: {product['category']}")
    print(f"Price: ${product['unit_price']:.2f}")
    print(f"Quantity: {product['quantity']}")

    return product


def restock_product(products):
    """Increase a product's inventory quantity."""
    sku = input("Enter the product SKU to restock: ")
    product = find_product(products, sku)

    if product is None:
        print("Product not found.")
        return None

    try:
        amount = int(input("Enter quantity to add: "))

        if amount <= 0:
            raise ValueError("Restock quantity must be greater than zero.")

        product["quantity"] += amount

        print(
            f"Restocked {product['name']} by {amount}. "
            f"New quantity: {product['quantity']}"
        )

        return product

    except ValueError as error:
        print(f"Could not restock product: {error}")
        return None


def record_sale_prompt(products, sales):
    """Collect sale information and record the transaction."""
    sku = input("Enter the product SKU: ")

    try:
        quantity = int(input("Enter quantity to sell: "))
        sale = record_sale(products, sales, sku, quantity)

        print("\nSale completed!")
        print(f"Product: {sale['name']}")
        print(f"Quantity sold: {sale['quantity']}")
        print(f"Subtotal: ${sale['subtotal']:.2f}")

        return sale

    except ValueError as error:
        print(f"Sale could not be completed: {error}")
        return None


def view_inventory(products):
    """Display all products currently in inventory."""
    print("\n===== CURRENT INVENTORY =====")

    for product in products.values():
        print(
            f"{product['sku']} | {product['name']} | "
            f"${product['unit_price']:.2f} | "
            f"Quantity: {product['quantity']}"
        )


def main():
    """Run the repeating application menu."""
    products = load_products()
    sales = []

    while True:
        display_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_product_prompt(products)
        elif choice == "2":
            find_product_prompt(products)
        elif choice == "3":
            restock_product(products)
        elif choice == "4":
            record_sale_prompt(products, sales)
        elif choice == "5":
            view_inventory(products)
        elif choice == "6":
            print("Thank you for using the Inventory and Sales Tracker!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
