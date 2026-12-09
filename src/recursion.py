
def recursive_total_quantity(products):
    """
    Recursively calculate the total quantity of all products.

    Base case: An empty list has a total quantity of zero.
    Recursive case: Add the first product's quantity to the
    total quantity of the remaining products.
    """

    # Base case
    if not products:
        return 0

    # Recursive case
    current_product = products[0]
    remaining_products = products[1:]

    return (
        current_product.quantity
        + recursive_total_quantity(remaining_products)
    )
