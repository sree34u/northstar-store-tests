import pytest
from decimal import Decimal, ROUND_HALF_UP

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from test_data.products import PRODUCTS


TAX_RATE = Decimal("0.08")


# --------------------------------------------------
# Test data and helper functions
# --------------------------------------------------

def get_expected_products(product_names: list[str]) -> list[dict]:
    """
    Return product details from the centralised test data.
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
    Calculate tax using the store's 8% tax rate.
    """
    return (subtotal * TAX_RATE).quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP,
    )

# --------------------------------------------------
# End-to-end shopping journey
# --------------------------------------------------

@pytest.mark.e2e
def test_user_can_complete_end_to_end_shopping_journey(inventory_page, ):
    """
    Verify that a user can complete a shopping journey
    from login to order confirmation.

    The inventory_page fixture performs login and
    provides a fresh browser page for this test.
    """

    # ----------------------------------------------
    # 1. Select products and add them to the cart
    # ----------------------------------------------

    product_names = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
        "Sauce Labs Bolt T-Shirt",
    ]

    expected_products = get_expected_products(product_names)

    inventory_page.add_products_to_cart(product_names)

    inventory_page.assert_cart_count(len(product_names))

    # ----------------------------------------------
    # 2. Open cart and validate its contents
    # ----------------------------------------------

    inventory_page.open_cart()

    cart = CartPage(inventory_page.page)
    cart.wait_until_loaded()

    cart.assert_cart_items(expected_products)

    # Validate product names independently.
    assert sorted(cart.get_product_names()) == sorted(product_names)

    # Validate quantities.
    for product_name in product_names:
        assert cart.get_product_quantity(product_name) == 1

    # ----------------------------------------------
    # 3. Proceed to checkout
    # ----------------------------------------------

    cart.proceed_to_checkout()

    checkout = CheckoutPage(inventory_page.page)
    checkout.wait_until_loaded()

    # ----------------------------------------------
    # 4. Enter customer information
    # ----------------------------------------------

    checkout.fill_information(
        first_name="Test",
        last_name="Customer",
        postal_code="670001",
    )

    checkout.continue_to_overview()

    checkout.wait_until_overview_loaded()

    # ----------------------------------------------
    # 5. Validate checkout overview
    # ----------------------------------------------

    actual_overview_items = checkout.get_overview_items()

    assert len(actual_overview_items) == len(expected_products)

    expected_overview_items = [
        {
            "name": product["name"],
            "quantity": 1,
            "price": Decimal(str(product["price"])),
        }
        for product in expected_products
    ]

    assert actual_overview_items == expected_overview_items

    # ----------------------------------------------
    # 6. Validate subtotal, tax and total
    # ----------------------------------------------

    expected_subtotal = calculate_expected_subtotal(
        expected_products
    )

    expected_tax = calculate_expected_tax(
        expected_subtotal
    )

    expected_total = expected_subtotal + expected_tax

    actual_subtotal = checkout.get_item_subtotal()
    actual_tax = checkout.get_tax()
    actual_total = checkout.get_total()

    assert actual_subtotal == expected_subtotal

    assert actual_tax == expected_tax

    assert actual_total == expected_total

    # ----------------------------------------------
    # 7. Complete the order
    # ----------------------------------------------

    checkout.finish_order()

    checkout.wait_until_complete()

    # ----------------------------------------------
    # 8. Validate order confirmation
    # ----------------------------------------------

    checkout.assert_order_confirmation()