from decimal import Decimal, ROUND_HALF_UP

import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from test_data.products import PRODUCTS

TAX_RATE = Decimal("0.08")

def get_products(product_names: list[str]) -> list[dict]:
    products_by_name = {product["name"]: product for product in PRODUCTS}
    return [products_by_name[name] for name in product_names]

def begin_checkout(inventory_page, product_names: list[str], ) -> CheckoutPage:
    inventory_page.add_products_to_cart(product_names)
    inventory_page.open_cart()

    cart = CartPage(inventory_page.page)
    cart.wait_until_loaded()

    cart.proceed_to_checkout()
    checkout = CheckoutPage(inventory_page.page)
    checkout.wait_until_loaded()
    return checkout

def enter_valid_information(checkout: CheckoutPage) -> None:
    checkout.fill_information(
        first_name="Test_first_name",
        last_name="Test_last_name",
        postal_code="123456",
    )

# --------------------------------------------------
# Checkout information tests
# --------------------------------------------------

@pytest.mark.smoke
@pytest.mark.e2e
def test_valid_checkout_information_advances_to_overview(inventory_page, ):
    checkout = begin_checkout(inventory_page, ["Sauce Labs Backpack"],)
    enter_valid_information(checkout)
    checkout.continue_to_overview()
    checkout.wait_until_overview_loaded()

@pytest.mark.parametrize("first_name, last_name, postal_code, expected_error",
                         [
                             (
            "",
            "Test",
            "670001",
            "Error: First Name is required",
        ),
        (
            "Sreenath",
            "",
            "670001",
            "Error: Last Name is required",
        ),
        (
            "Sreenath",
            "Test",
            "",
            "Error: Postal Code is required",
        ),
                         ])

@pytest.mark.regression
def test_checkout_requires_all_information_fields(inventory_page, first_name, last_name, postal_code, expected_error, ):
    checkout = begin_checkout(inventory_page, ["Sauce Labs Backpack"], )
    checkout.fill_information(first_name, last_name, postal_code, )
    checkout.continue_to_overview()
    checkout.assert_error_message(expected_error)

# --------------------------------------------------
# Checkout overview tests
# --------------------------------------------------

@pytest.mark.regression
@pytest.mark.e2e
def test_checkout_overview_displays_correct_products(inventory_page, ):
    product_names =  ["Sauce Labs Backpack", "Sauce Labs Bike Light", ]
    checkout = begin_checkout(inventory_page, product_names, )
    enter_valid_information(checkout)
    checkout.continue_to_overview()
    checkout.wait_until_overview_loaded()
    
    actual_products = checkout.get_overview_items()
    expected_products = get_products(product_names)

    assert len(actual_products) == len(expected_products)
    assert [product["name"] for product in actual_products] == product_names
    assert [product["quantity"] for product in actual_products] == [1, 1]
    assert [product["price"] for product in actual_products] == [Decimal(str(product["price"])) for product in expected_products]

@pytest.mark.regression
def test_checkout_overview_displays_correct_price_calculations(inventory_page, ):
    product_names = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
    ]

    checkout = begin_checkout(
        inventory_page,
        product_names,
    )

    enter_valid_information(checkout)
    checkout.continue_to_overview()
    checkout.wait_until_overview_loaded()

    expected_products = get_products(product_names)
    expected_subtotal = sum(
        (Decimal(str(product["price"])) for product in expected_products),
        Decimal("0.00"),
    )
    expected_tax = (expected_subtotal*TAX_RATE).quantize(Decimal("0.01"),  rounding=ROUND_HALF_UP, )
    expected_total = expected_subtotal + expected_tax

    actual_subtotal = checkout.get_item_subtotal()
    actual_tax = checkout.get_tax()
    actual_total = checkout.get_total()

    assert actual_subtotal == expected_subtotal
    assert actual_tax == expected_tax
    assert actual_total == expected_total

# --------------------------------------------------
# Order completion tests
# --------------------------------------------------

@pytest.mark.regression
@pytest.mark.smoke
def test_user_can_complete_checkout(inventory_page, ):
    checkout = begin_checkout(inventory_page, ["Sauce Labs Backpack"], )
    enter_valid_information(checkout)
    checkout.continue_to_overview()
    checkout.wait_until_overview_loaded()
    checkout.finish_order()
    checkout.wait_until_complete()
    checkout.assert_order_confirmation()

@pytest.mark.regression
@pytest.mark.e2e
def test_user_can_return_to_inventory_after_checkout(inventory_page, ):
    checkout = begin_checkout(inventory_page, ["Sauce Labs Backpack"], )
    enter_valid_information(checkout)
    checkout.continue_to_overview()
    checkout.wait_until_overview_loaded()
    checkout.finish_order()
    checkout.wait_until_complete()
    checkout.return_to_inventory()
    inventory_page.wait_until_loaded()

