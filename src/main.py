
import json
from pathlib import Path

from models import Product
from validation import (
    validate_price,
    validate_quantity,
    validate_text
)


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "products.json"


def load_products():
    """Load product records and create Product objects."""
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        product_list = json.load(file)

    products = {}

    for product_data in product_list:
        product = Product(**product_data)
        products[product.sku] = product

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
    print("7. View Low-Stock Report")
    print("8. View Sales History")
    print("9. Update Product")
    print("10. Quit")


def find_product(products, sku):
    """Find and return a product by SKU."""
    sku = sku.strip().upper()
    return products.get(sku)


def search_products(products, search_term):
    """Find products using partial, case-insensitive name matching."""
    search_term = search_term.strip().casefold()

    if not search_term:
        return []

    return [
        product for product in products.values()
        if search_term in product.name.casefold()
    ]


def add_product_prompt(products):
    """Collect information and add a new Product object."""
    try:
        sku = validate_text(input("Enter SKU: "), "SKU").upper()

        if sku in products:
            raise ValueError("A product with that SKU already exists.")

        name = input("Enter product name: ")
        category = input("Enter category: ")
        price = float(input("Enter unit price: $"))
        quantity = int(input("Enter starting quantity: "))
        threshold = int(input("Enter low-stock threshold: "))

        product = Product(
            sku, name, category, price, quantity, threshold
        )

        products[product.sku] = product
        print(f"Successfully added {product.name}!")
        return product

    except ValueError as error:
        print(f"Could not add product: {error}")
        return None


def find_product_prompt(products):
    """Find and display a product using its SKU."""
    sku = input("Enter the product SKU: ")
    product = find_product(products, sku)

    if product is None:
        print("Product not found.")
        return None

    print(f"\nProduct: {product.name}")
    print(f"SKU: {product.sku}")
    print(f"Category: {product.category}")
    print(f"Price: ${product.unit_price:.2f}")
    print(f"Quantity: {product.quantity}")

    return product


def search_products_prompt(products):
    """Ask the user for a product-name search."""
    search_term = input("Enter all or part of a product name: ")
    matches = search_products(products, search_term)

    if not matches:
        print("No matching products found.")
        return []

    print(f"\nFound {len(matches)} matching product(s):")

    for product in matches:
        print(
            f"{product.sku} | {product.name} | "
            f"{product.category} | ${product.unit_price:.2f} | "
            f"Quantity: {product.quantity}"
        )

    return matches


def restock_product(products):
    """Restock a product using its own restock method."""
    sku = input("Enter the product SKU to restock: ")
    product = find_product(products, sku)

    if product is None:
        print("Product not found.")
        return None

    try:
        amount = int(input("Enter quantity to add: "))
        new_quantity = product.restock(amount)

        print(
            f"Restocked {product.name}. "
            f"New quantity: {new_quantity}"
        )
        return product

    except ValueError as error:
        print(f"Could not restock product: {error}")
        return None


def complete_sale(products, sales, sku, quantity):
    """Complete a sale and record it only if it succeeds."""
    sku = sku.strip().upper()

    if sku not in products:
        raise KeyError(f"Product with SKU '{sku}' was not found.")

    product = products[sku]

    # Product.sell() validates the quantity and checks available stock.
    # If it raises an error, the sales list is never changed.
    sale = product.sell(quantity)

    # Only successful sales are added to the sales history.
    sales.append(sale)

    return sale


def record_sale_prompt(products, sales):
    sku = input("Enter product SKU: ")

    try:
        quantity = int(input("Enter quantity to sell: "))

        sale = complete_sale(products, sales, sku, quantity)

        print("\nSale completed successfully!")
        print(f"Product: {sale['name']}")
        print(f"Quantity: {sale['quantity']}")
        print(f"Unit price: ${sale['unit_price']:.2f}")
        print(f"Subtotal: ${sale['subtotal']:.2f}")

    except ValueError as error:
        print(f"Sale could not be completed: {error}")

    except KeyError as error:
        print(f"Sale could not be completed: {error}")


def view_inventory(products):
    """Display all products in inventory."""
    print("\n" + "=" * 75)
    print("CURRENT INVENTORY")
    print("=" * 75)

    if not products:
        print("No products currently in inventory.")
        return

    for product in products.values():
        low_stock_status = " [LOW STOCK]" if product.is_low_stock() else ""

        print(
            f"SKU: {product.sku} | Name: {product.name} | "
            f"Category: {product.category} | "
            f"Price: ${product.unit_price:.2f} | "
            f"Quantity: {product.quantity}{low_stock_status}"
        )

    print("=" * 75)


def low_stock_report(products):
    """Display products at or below their low-stock thresholds."""
    print("\n===== LOW-STOCK REPORT =====")

    low_stock_products = [
        product for product in products.values()
        if product.is_low_stock()
    ]

    if not low_stock_products:
        print("No products are currently low on stock.")
        return low_stock_products

    for product in low_stock_products:
        print(
            f"{product.sku} | {product.name} | "
            f"Quantity: {product.quantity} | "
            f"Threshold: {product.low_stock_threshold}"
        )

    return low_stock_products


def sales_history_report(sales):
    """Display sales in chronological order."""
    print("\n===== SALES HISTORY =====")

    if not sales:
        print("No sales transactions have been recorded.")
        return

    total_revenue = 0

    for number, sale in enumerate(sales, start=1):
        print(
            f"Sale #{number} | {sale['sku']} | "
            f"{sale['name']} | Quantity: {sale['quantity']} | "
            f"Subtotal: ${sale['subtotal']:.2f}"
        )
        total_revenue += sale["subtotal"]

    print("-" * 50)
    print(f"Total revenue: ${total_revenue:.2f}")


def update_product_prompt(products):
    """Update product details after validating all new values."""
    sku = input("Enter the SKU of the product to update: ")
    product = find_product(products, sku)

    if product is None:
        print("Product not found.")
        return None

    print(f"\nUpdating: {product.name}")
    print("Press Enter to keep the current value.")

    new_name = input(f"Product name [{product.name}]: ").strip()
    new_category = input(
        f"Category [{product.category}]: "
    ).strip()
    new_price = input(
        f"Unit price [${product.unit_price:.2f}]: "
    ).strip()
    new_threshold = input(
        f"Low-stock threshold [{product.low_stock_threshold}]: "
    ).strip()

    try:
        updated_name = (
            validate_text(new_name, "Name")
            if new_name else product.name
        )
        updated_category = (
            validate_text(new_category, "Category")
            if new_category else product.category
        )
        updated_price = (
            validate_price(float(new_price))
            if new_price else product.unit_price
        )
        updated_threshold = (
            validate_quantity(int(new_threshold), allow_zero=True)
            if new_threshold else product.low_stock_threshold
        )

        product.name = updated_name
        product.category = updated_category
        product.unit_price = updated_price
        product.low_stock_threshold = updated_threshold

        print(f"Successfully updated {product.sku}!")
        return product

    except ValueError as error:
        print(f"Could not update product: {error}")
        return None


def main():
    """Run the repeating inventory application menu."""
    products = load_products()
    sales = []

    while True:
        display_menu()
        choice = input("Choose an option (1-10): ").strip()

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
            low_stock_report(products)
        elif choice == "8":
            sales_history_report(sales)
        elif choice == "9":
            update_product_prompt(products)
        elif choice == "10":
            print("Thank you for using the Inventory and Sales Tracker!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 10.")


if __name__ == "__main__":
    main()
