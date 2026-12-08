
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
