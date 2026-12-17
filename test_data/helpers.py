
from decimal import Decimal, ROUND_HALF_UP
from test_data.products import PRODUCTS

TAX_RATE = Decimal("0.08")

def get_products(product_names: list[str]) -> list[dict]:
    """
    Return product details for the requested product names.
    Preserve the order of the requested products.
    """
    products_by_name = {
        product["name"]: product
        for product in PRODUCTS
    }

    return [
        products_by_name[name]
        for name in product_names
    ]


def calculate_expected_subtotal(products: list[dict]) -> Decimal:
    """
    Calculate the expected subtotal using Decimal.
    """
    return sum(
        (
            Decimal(str(product["price"]))
            for product in products
        ),
        Decimal("0.00"),
    )


def calculate_expected_tax(subtotal: Decimal) -> Decimal:
    """
    Calculate tax using the store's configured tax rate.
    """
    return (subtotal * TAX_RATE).quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP,
    )
