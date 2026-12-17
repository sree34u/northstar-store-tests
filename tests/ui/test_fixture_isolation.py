import pytest
from playwright.sync_api import expect
from pages.cart_page import CartPage

pytestmark = pytest.mark.regression

def test_inventory_fixture_starts_with_empty_cart(
    inventory_page,
):
    """
    Every authenticated test should start with
    an empty shopping cart.
    """

    inventory_page.assert_cart_count(0)


def test_cart_changes_are_visible_within_same_test(
    inventory_page,
):
    """
    Cart state should persist during navigation
    within the same browser context.
    """

    product_name = "Sauce Labs Backpack"

    inventory_page.add_product_to_cart(product_name)

    inventory_page.assert_cart_count(1)

    inventory_page.open_cart()

    cart = CartPage(inventory_page.page)
    cart.wait_until_loaded()

    assert cart.get_product_names() == [product_name]


def test_cart_does_not_leak_between_tests(
    inventory_page,
):
    """
    A separate test must begin with an empty cart,
    irrespective of what another test did.
    """

    inventory_page.assert_cart_count(0)


def test_each_test_receives_a_fresh_page(
    page,
):
    """
    Verify that a new test starts with a clean
    browser page rather than previous navigation.
    """

    expect(page).to_have_url("about:blank")

    expect(page.locator("body")).to_be_empty()
