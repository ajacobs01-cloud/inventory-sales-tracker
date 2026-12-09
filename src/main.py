from inventory import (
    add_product,
    find_product,
    search_products,
    restock_product,
    complete_sale,
    update_product
)

from reports import (
    view_inventory,
    low_stock_report,
    sales_history_report,
    sales_summary_report
)

from storage import load_products, save_products


def save_products_safely(products):
    """Save products and report file errors without crashing."""
    try:
        save_products(products)
        print("Product data saved successfully.")

    except OSError as error:
        print(f"Could not save product data: {error}")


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
    print("10. Sales Summary Report")
    print("11. Quit")

def add_product_prompt(products):
    """Collect information and add a new product."""
    try:
        sku = input("Enter SKU: ")
        name = input("Enter product name: ")
        category = input("Enter category: ")
        price = float(input("Enter unit price: $"))
        quantity = int(input("Enter starting quantity: "))
        threshold = int(input("Enter low-stock threshold: "))

        product = add_product(
            products,
            sku,
            name,
            category,
            price,
            quantity,
            threshold
        )

        print(f"Successfully added {product.name}!")
        save_products_safely(products)

    except ValueError as error:
        print(f"Could not add product: {error}")


def find_product_prompt(products):
    """Find and display a product using its SKU."""
    sku = input("Enter the product SKU: ")
    product = find_product(products, sku)

    if product is None:
        print("Product not found.")
        return

    print(f"\nProduct: {product.name}")
    print(f"SKU: {product.sku}")
    print(f"Category: {product.category}")
    print(f"Price: ${product.unit_price:.2f}")
    print(f"Quantity: {product.quantity}")


def search_products_prompt(products):
    """Ask the user for a product-name search."""
    search_term = input("Enter all or part of a product name: ")
    matches = search_products(products, search_term)

    if not matches:
        print("No matching products found.")
        return

    print(f"\nFound {len(matches)} matching product(s):")

    for product in matches:
        print(
            f"{product.sku} | {product.name} | "
            f"{product.category} | ${product.unit_price:.2f} | "
            f"Quantity: {product.quantity}"
        )


def restock_product_prompt(products,transactions):
    """Collect information and restock a product."""
    sku = input("Enter the product SKU to restock: ")

    try:
        amount = int(input("Enter quantity to add: "))
        transaction = restock_product(
            products, sku, amount, transactions
        )

        print("Restock successful!")
        print(f"Quantity added: {transaction.quantity}")
        print(f"New inventory quantity: {products[sku.upper()].quantity}")
        print(f"Transaction ID: {transaction.transaction_id}")

    except ValueError as error:
        print(f"Could not restock product: {error}")

    except KeyError as error:
        print(f"Could not restock product: {error}")


def record_sale_prompt(products, transactions):
    """Collect information and process a sale."""
    sku = input("Enter product SKU: ")

    try:
        quantity = int(input("Enter quantity to sell: "))

        transaction = complete_sale(
            products, transactions, sku, quantity
        )

        print("\nSale successful!")
        print(f"Transaction ID: {transaction.transaction_id}")
        print(f"Product: {transaction.product_name}")
        print(f"SKU: {transaction.sku}")
        print(f"Quantity sold: {transaction.quantity}")
        print(f"Unit price: ${transaction.unit_price:.2f}")
        print(f"Subtotal: ${transaction.subtotal:.2f}")
        print(f"Timestamp: {transaction.timestamp}")
        print(f"Remaining inventory: {products[transaction.sku].quantity}")


    except ValueError as error:
        print(f"Sale could not be completed: {error}")

    except KeyError as error:
        print(f"Sale could not be completed: {error}")


def update_product_prompt(products):
    """Collect new product information and update the product."""
    sku = input("Enter the SKU of the product to update: ")

    product = find_product(products, sku)

    if product is None:
        print("Product not found.")
        return

    print(f"\nUpdating: {product.name}")
    print("Press Enter to keep the current value.")

    new_name = input(
        f"Product name [{product.name}]: "
    ).strip()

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
        updated_product = update_product(
            products,
            sku,
            name=new_name if new_name else None,
            category=new_category if new_category else None,
            unit_price=float(new_price) if new_price else None,
            low_stock_threshold=(
                int(new_threshold) if new_threshold else None
            )
        )

        print(f"Successfully updated {updated_product.sku}!")
        save_products_safely(products)

    except ValueError as error:
        print(f"Could not update product: {error}")

    except KeyError as error:
        print(f"Could not update product: {error}")


def main():
    """Run the repeating inventory application menu."""
    products = load_products()
    transactions = []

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
            restock_product_prompt(products, transactions)

        elif choice == "5":
            record_sale_prompt(products, transactions)

        elif choice == "6":
            view_inventory(products)

        elif choice == "7":
            low_stock_report(products)

        elif choice == "8":
            sales_history_report(transactions)

        elif choice == "9":
            update_product_prompt(products)

        elif choice == "10":
            sales_summary_report(products, transactions)

        elif choice == "11":
            save_products_safely(products)
            print("Thank you for using the Inventory and Sales Tracker!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 10.")


if __name__ == "__main__":
    main()
