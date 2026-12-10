import os

import pytest
from dotenv import load_dotenv
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.product_details_page import ProductDetails
from pages.cart_page import CartPage

load_dotenv()

expect.set_options(timeout=6_000)


# --------------------------------------------------
# Credentials
# --------------------------------------------------

@pytest.fixture(scope="function")
def sauce_username() -> str:
    username = os.getenv("SAUCE_USERNAME")

    if not username:
        pytest.fail("SAUCE_USERNAME is missing. Check your .env file.")

    return username


@pytest.fixture(scope="function")
def sauce_password() -> str:
    password = os.getenv("SAUCE_PASSWORD")

    if not password:
        pytest.fail("SAUCE_PASSWORD is missing. Check your .env file.")

    return password


# --------------------------------------------------
# Page objects
# --------------------------------------------------

@pytest.fixture(scope="function")
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


# --------------------------------------------------
# Authenticated inventory
# --------------------------------------------------

@pytest.fixture(scope="function")
def inventory_page(
    login_page: LoginPage,
    sauce_username: str,
    sauce_password: str,
) -> InventoryPage:

    # Start from the login page.
    login_page.open()

    # Authenticate exactly once.
    login_page.login(
        sauce_username,
        sauce_password,
    )

    inventory = InventoryPage(login_page.page)

    # Verify successful navigation.
    inventory.wait_until_loaded()

    # Verify that this test starts with an empty cart.
    inventory.assert_cart_count(0)

    return inventory


# --------------------------------------------------
# Product details
# --------------------------------------------------

@pytest.fixture(scope="function")
def product_details_page(
    inventory_page: InventoryPage,
    product: dict,
) -> ProductDetails:

    inventory_page.open_product(product["name"])

    product_details = ProductDetails(
        inventory_page.page
    )

    product_details.wait_until_loaded()

    return product_details


# --------------------------------------------------
# Cart
# --------------------------------------------------

@pytest.fixture(scope="function")
def cart_page(
    inventory_page: InventoryPage,
) -> CartPage:

    inventory_page.open_cart()

    cart = CartPage(
        inventory_page.page
    )

    cart.wait_until_loaded()

    return cart