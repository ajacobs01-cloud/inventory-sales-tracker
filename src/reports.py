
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


def sales_summary_report(products, transactions):
    """Display sales totals, product performance, and best seller."""

    sales = [
        transaction for transaction in transactions
        if transaction.transaction_type() == "Sale"
    ]

    print("\nSales Summary Report")

    if not sales:
        print("No sales have been recorded.")
        return

    total_revenue = sum(
        transaction.subtotal for transaction in sales
    )

    total_units_sold = sum(
        transaction.quantity for transaction in sales
    )

    print(f"\nTotal Revenue: ${total_revenue:.2f}")
    print(f"Total Units Sold: {total_units_sold}")

    product_totals = {}
    category_totals = {}

    for sale in sales:
        sku = sale.sku
        product = products.get(sku)

        if sku not in product_totals:
            product_totals[sku] = {
                "name": sale.product_name,
                "units": 0,
                "revenue": 0.0
            }

        product_totals[sku]["units"] += sale.quantity
        product_totals[sku]["revenue"] += sale.subtotal

        category = product.category if product else "Unknown"

        if category not in category_totals:
            category_totals[category] = {
                "units": 0,
                "revenue": 0.0
            }

        category_totals[category]["units"] += sale.quantity
        category_totals[category]["revenue"] += sale.subtotal

    print("\nSales by Product:")

    for sku in sorted(product_totals):
        data = product_totals[sku]
        print(
            f"{data['name']} ({sku}): "
            f"{data['units']} units, "
            f"${data['revenue']:.2f}"
        )

    print("\nSales by Category:")

    for category in sorted(category_totals):
        data = category_totals[category]
        print(
            f"{category}: "
            f"{data['units']} units, "
            f"${data['revenue']:.2f}"
        )

    highest_units = max(
        data["units"] for data in product_totals.values()
    )

    best_sellers = [
        sku for sku, data in product_totals.items()
        if data["units"] == highest_units
    ]

    best_seller_sku = min(best_sellers)
    best_seller = product_totals[best_seller_sku]

    print("\nBest-Selling Product:")
    print(
        f"{best_seller['name']} ({best_seller_sku}) "
        f"with {best_seller['units']} units sold."
    )

    if len(best_sellers) > 1:
        print("Tie resolved alphabetically by SKU.")
