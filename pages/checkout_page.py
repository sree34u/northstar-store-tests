import re

from playwright.sync_api import Locator, Page, expect


class CheckoutPage:
    """Page Object for the SauceDemo checkout flow."""

    CART_URL = "https://www.saucedemo.com/cart.html"
    CHECKOUT_STEP_ONE_URL = "https://www.saucedemo.com/checkout-step-one.html"
    CHECKOUT_STEP_TWO_URL = "https://www.saucedemo.com/checkout-step-two.html"
    CHECKOUT_COMPLETE_URL = "https://www.saucedemo.com/checkout-complete.html"

    def __init__(self, page: Page) -> None:
        self.page = page

        # Cart and checkout navigation
        self.checkout_button = page.locator('[data-test="checkout"]')
        self.cancel_button = page.locator('[data-test="cancel"]')
        self.continue_button = page.locator('[data-test="continue"]')
        self.finish_button = page.locator('[data-test="finish"]')
        self.back_home_button = page.locator('[data-test="back-to-products"]')

        # Checkout information form
        self.first_name_input = page.locator('[data-test="firstName"]')
        self.last_name_input = page.locator('[data-test="lastName"]')
        self.postal_code_input = page.locator('[data-test="postalCode"]')
        self.error_message = page.locator('[data-test="error"]')
        self.error_button = page.locator('[data-test="error-button"]')

        # Checkout overview
        self.title = page.locator('[data-test="title"]')
        self.summary_container = page.locator(".summary_info")
        self.cart_items = page.locator(".cart_item")
        self.product_names = page.locator('[data-test="inventory-item-name"]')
        self.product_prices = page.locator('[data-test="inventory-item-price"]')
        self.product_quantities = page.locator('[data-test="item-quantity"]')
        self.subtotal = page.locator('[data-test="subtotal-label"]')
        self.tax = page.locator('[data-test="tax-label"]')
        self.total = page.locator('[data-test="total-label"]')

        # Order confirmation
        self.complete_header = page.locator('[data-test="complete-header"]')
        self.complete_text = page.locator('[data-test="complete-text"]')
        self.pony_express_image = page.locator(".pony_express")

    def wait_for_information_page(self) -> None:
        expect(self.page).to_have_url(self.CHECKOUT_STEP_ONE_URL)
        expect(self.title).to_have_text("Checkout: Your Information")
        expect(self.first_name_input).to_be_visible()
        expect(self.last_name_input).to_be_visible()
        expect(self.postal_code_input).to_be_visible()

    def wait_for_overview_page(self) -> None:
        expect(self.page).to_have_url(self.CHECKOUT_STEP_TWO_URL)
        expect(self.title).to_have_text("Checkout: Overview")
        expect(self.summary_container).to_be_visible()

    def wait_for_complete_page(self) -> None:
        expect(self.page).to_have_url(self.CHECKOUT_COMPLETE_URL)
        expect(self.title).to_have_text("Checkout: Complete!")
        expect(self.complete_header).to_be_visible()

    def start_checkout(self) -> None:
        self.checkout_button.click()
        self.wait_for_information_page()

    def enter_checkout_information(
        self,
        first_name: str,
        last_name: str,
        postal_code: str,
    ) -> None:
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)

    def continue_to_overview(self) -> None:
        self.continue_button.click()
        self.wait_for_overview_page()

    def submit_checkout_information(self) -> None:
        self.continue_button.click()

    def get_checkout_error(self) -> str:
        expect(self.error_message).to_be_visible()
        return self.error_message.inner_text()

    def cancel_checkout(self) -> None:
        self.cancel_button.click()
        expect(self.page).to_have_url(self.INVENTORY_URL)

    @property
    def INVENTORY_URL(self) -> str:
        return "https://www.saucedemo.com/inventory.html"

    def get_overview_product(self, product_name: str) -> Locator:
        item = self.cart_items.filter(
            has=self.page.get_by_text(product_name, exact=True)
        )
        expect(
            item,
            f"Expected exactly one checkout item for '{product_name}'",
        ).to_have_count(1)
        return item

    def get_product_names(self) -> list[str]:
        return self.product_names.all_inner_texts()

    def get_product_prices(self) -> list[float]:
        return [
            float(price.replace("$", ""))
            for price in self.product_prices.all_inner_texts()
        ]

    def get_product_quantity(self, product_name: str) -> int:
        item = self.get_overview_product(product_name)
        quantity = item.locator('[data-test="item-quantity"]').inner_text()
        return int(quantity)

    def get_subtotal(self) -> float:
        text = self.subtotal.inner_text()
        return float(text.split("$")[-1])

    def get_tax(self) -> float:
        text = self.tax.inner_text()
        return float(text.split("$")[-1])

    def get_total(self) -> float:
        text = self.total.inner_text()
        return float(text.split("$")[-1])

    def assert_overview_items(self, expected_products: list[dict]) -> None:
        expect(
            self.cart_items,
            "Unexpected number of products in checkout overview",
        ).to_have_count(len(expected_products))

        for product in expected_products:
            item = self.get_overview_product(product["name"])
            expect(
                item.locator('[data-test="inventory-item-name"]')
            ).to_have_text(product["name"])
            expect(
                item.locator('[data-test="inventory-item-price"]')
            ).to_have_text(f"${product['price']:.2f}")
            expect(
                item.locator('[data-test="item-quantity"]')
            ).to_have_text("1")

    def finish_order(self) -> None:
        self.finish_button.click()
        self.wait_for_complete_page()

    def assert_order_confirmation(self) -> None:
        expect(self.complete_header).to_have_text("Thank you for your order!")
        expect(self.complete_text).to_contain_text(
            "Your order has been dispatched"
        )
        expect(self.pony_express_image).to_be_visible()

    def return_to_inventory(self) -> None:
        self.back_home_button.click()
        expect(self.page).to_have_url(self.INVENTORY_URL)
