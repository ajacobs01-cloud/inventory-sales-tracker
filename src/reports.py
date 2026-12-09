
def view_inventory(products):
    """Display all products in inventory."""
    print("\n" + "=" * 75)
    print("CURRENT INVENTORY")
    print("=" * 75)

    if not products:
        print("No products currently in inventory.")
        return

    for product in products.values():
        low_stock_status = (
            " [LOW STOCK]" if product.is_low_stock() else ""
        )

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



def sales_history_report(transactions):
    print("\nTransaction History")

    if not transactions:
        print("No transactions recorded.")
        return

    for transaction in transactions:
        print(f"\nTransaction ID: {transaction.transaction_id}")
        print(f"Type: {transaction.transaction_type()}")
        print(f"Product: {transaction.product_name}")
        print(f"SKU: {transaction.sku}")
        print(f"Quantity: {transaction.quantity}")
        print(f"Unit price: ${transaction.unit_price:.2f}")
        print(f"Subtotal: ${transaction.subtotal:.2f}")
        print(f"Timestamp: {transaction.timestamp}")
