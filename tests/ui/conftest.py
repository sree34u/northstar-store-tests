
import pytest

from playwright.sync_api import Page, expect

from config.settings import load_settings
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.product_details_page import ProductDetailsPage
from pages.cart_page import CartPage


# --------------------------------------------------
# Configuration
# --------------------------------------------------

@pytest.fixture(scope="session")
def settings():
    return load_settings()


# --------------------------------------------------
# Playwright settings
# --------------------------------------------------

@pytest.fixture(scope="session", autouse=True)
def configure_expect_timeout(settings):
    expect.set_options(timeout=settings.assertion_timeout)


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args, settings):
    return {
        **browser_context_args,
        "base_url": settings.base_url,
    }


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args, settings):
    return {
        **browser_type_launch_args,
        "headless": settings.headless,
    }


@pytest.fixture(scope="function", autouse=True)
def configure_page_timeouts(page: Page, settings):
    page.set_default_timeout(settings.action_timeout)
    page.set_default_navigation_timeout(
        settings.navigation_timeout
    )


# --------------------------------------------------
# Credentials
# --------------------------------------------------

@pytest.fixture(scope="function")
def sauce_username(settings) -> str:
    return settings.sauce_username


@pytest.fixture(scope="function")
def sauce_password(settings) -> str:
    return settings.sauce_password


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

    login_page.open()

    login_page.login(
        sauce_username,
        sauce_password,
    )

    inventory = InventoryPage(login_page.page)

    inventory.wait_until_loaded()
    inventory.assert_cart_count(0)

    return inventory


# --------------------------------------------------
# Product details
# --------------------------------------------------

@pytest.fixture(scope="function")
def product_details_page(
    inventory_page: InventoryPage,
    product: dict,
) -> ProductDetailsPage:

    inventory_page.open_product(product["name"])

    product_details = ProductDetailsPage(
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

    cart = CartPage(inventory_page.page)

    cart.wait_until_loaded()

    return cart
