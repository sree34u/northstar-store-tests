import pytest
from playwright.sync_api import expect

from pages.checkout_page import CheckoutPage
from test_data.products import PRODUCTS


def get_products(product_names: list[str]) -> list[dict]:
    products_by_name = {
        product["name"]: product
        for product in PRODUCTS
    }
    return [products_by_name[name] for name in product_names]


@pytest.fixture
def checkout_page(inventory_page):
    """Open the cart and start checkout from an authenticated inventory session."""
    inventory_page.open_cart()

    checkout = CheckoutPage(inventory_page.page)
    checkout.start_checkout()

    return checkout


def test_checkout_information_form_is_displayed(checkout_page):
    expect(checkout_page.first_name_input).to_be_visible()
    expect(checkout_page.last_name_input).to_be_visible()
    expect(checkout_page.postal_code_input).to_be_visible()


@pytest.mark.parametrize(
    ("first_name", "last_name", "postal_code", "expected_error"),
    [
        ("", "Doe", "12345", "Error: First Name is required"),
        ("Jane", "", "12345", "Error: Last Name is required"),
        ("Jane", "Doe", "", "Error: Postal Code is required"),
    ],
    ids=["missing-first-name", "missing-last-name", "missing-postal-code"],
)
def test_checkout_required_field_validation(
    checkout_page,
    first_name,
    last_name,
    postal_code,
    expected_error,
):
    checkout_page.enter_checkout_information(
        first_name,
        last_name,
        postal_code,
    )
    checkout_page.submit_checkout_information()

    expect(checkout_page.error_message).to_have_text(expected_error)
    expect(checkout_page.page).to_have_url(
        CheckoutPage.CHECKOUT_STEP_ONE_URL
    )


def test_user_can_cancel_checkout(checkout_page):
    checkout_page.cancel_checkout()


def test_checkout_overview_displays_correct_products_and_quantities(
    inventory_page,
):
    product_names = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
    ]
    inventory_page.add_products_to_cart(product_names)
    inventory_page.open_cart()

    checkout = CheckoutPage(inventory_page.page)
    checkout.start_checkout()
    checkout.enter_checkout_information("Jane", "Doe", "12345")
    checkout.continue_to_overview()

    checkout.assert_overview_items(get_products(product_names))
    assert sorted(checkout.get_product_names()) == sorted(product_names)
    assert checkout.get_product_quantity("Sauce Labs Backpack") == 1
    assert checkout.get_product_quantity("Sauce Labs Bike Light") == 1


def test_checkout_overview_subtotal_matches_item_prices(inventory_page):
    product_names = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
    ]
    inventory_page.add_products_to_cart(product_names)
    inventory_page.open_cart()

    checkout = CheckoutPage(inventory_page.page)
    checkout.start_checkout()
    checkout.enter_checkout_information("Jane", "Doe", "12345")
    checkout.continue_to_overview()

    expected_subtotal = sum(
        product["price"]
        for product in get_products(product_names)
    )
    assert checkout.get_subtotal() == pytest.approx(expected_subtotal)


def test_checkout_overview_tax_and_total_are_calculated_correctly(
    inventory_page,
):
    product_names = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
    ]
    inventory_page.add_products_to_cart(product_names)
    inventory_page.open_cart()

    checkout = CheckoutPage(inventory_page.page)
    checkout.start_checkout()
    checkout.enter_checkout_information("Jane", "Doe", "12345")
    checkout.continue_to_overview()

    expected_subtotal = sum(
        product["price"]
        for product in get_products(product_names)
    )
    expected_tax = round(expected_subtotal * 0.08, 2)
    expected_total = round(expected_subtotal + expected_tax, 2)

    assert checkout.get_subtotal() == pytest.approx(expected_subtotal)
    assert checkout.get_tax() == pytest.approx(expected_tax)
    assert checkout.get_total() == pytest.approx(expected_total)


def test_user_can_complete_order_and_see_confirmation(inventory_page):
    inventory_page.add_product_to_cart("Sauce Labs Backpack")
    inventory_page.open_cart()

    checkout = CheckoutPage(inventory_page.page)
    checkout.start_checkout()
    checkout.enter_checkout_information("Jane", "Doe", "12345")
    checkout.continue_to_overview()
    checkout.finish_order()

    checkout.assert_order_confirmation()


def test_user_can_return_to_inventory_after_order_completion(inventory_page):
    inventory_page.add_product_to_cart("Sauce Labs Backpack")
    inventory_page.open_cart()

    checkout = CheckoutPage(inventory_page.page)
    checkout.start_checkout()
    checkout.enter_checkout_information("Jane", "Doe", "12345")
    checkout.continue_to_overview()
    checkout.finish_order()
    checkout.return_to_inventory()
