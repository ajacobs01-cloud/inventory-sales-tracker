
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
    print("2. Find Product by SKU")
    print("3. Search Products by Name")
    print("4. Restock Product")
    print("5. Record Sale")
    print("6. View Inventory")
    print("7. Quit")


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


def search_products(products, search_term):
    """Find products whose names contain the search term."""
    search_term = search_term.strip().casefold()

    if not search_term:
        return []

    matches = []

    for product in products.values():
        product_name = product["name"].casefold()

        if search_term in product_name:
            matches.append(product)

    return matches


def search_products_prompt(products):
    """Ask the user for a product name search."""
    search_term = input("Enter all or part of a product name: ")

    matches = search_products(products, search_term)

    if not matches:
        print("No matching products found.")
        return []

    print(f"\nFound {len(matches)} matching product(s):")

    for product in matches:
        print(
            f"{product['sku']} | {product['name']} | "
            f"{product['category']} | "
            f"${product['unit_price']:.2f} | "
            f"Quantity: {product['quantity']}"
        )

    return matches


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
    print("\n" + "=" * 75)
    print("CURRENT INVENTORY")
    print("=" * 75)

    if not products:
        print("No products currently in inventory.")
        return

    for product in products.values():
        low_stock_status = ""

        if product["quantity"] <= product["low_stock_threshold"]:
            low_stock_status = " [LOW STOCK]"

        print(
            f"SKU: {product['sku']} | "
            f"Name: {product['name']} | "
            f"Category: {product['category']} | "
            f"Price: ${product['unit_price']:.2f} | "
            f"Quantity: {product['quantity']}"
            f"{low_stock_status}"
        )

    print("=" * 75)


def main():
    """Run the repeating application menu."""
    products = load_products()
    sales = []

    while True:
        display_menu()
        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            add_product_prompt(products)
        elif choice == "2":
            find_product_prompt(products)
        elif choice == "3":
            search_products_prompt(products)
        elif choice == "4":
            restock_product(products)
        elif choice == "5":
            record_sale_prompt(products, sales)
        elif choice == "6":
            view_inventory(products)
        elif choice == "7":
            print("Thank you for using the Inventory and Sales Tracker!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
