import re
from decimal import Decimal
from playwright.sync_api import Page, expect

class CheckoutPage:
    INVENTORY_URL = re.compile(r"/inventory\.html$")
    CHECKOUT_INFO_URL = re.compile(r"/checkout-step-one\.html$")
    CHECKOUT_OVERVIEW_URL = re.compile(r"/checkout-step-two\.html$")
    CHECKOUT_COMPLETE_URL = re.compile(r"/checkout-complete\.html$")

    def __init__(self, page: Page):
        self.page = page

        # checkout information form
        self.title = page.locator('[data-test="title"]')
        self.checkout_info_container = page.locator("#checkout_info_container")

        self.first_name_input = page.locator('[data-test="firstName"]')
        self.last_name_input = page.locator('[data-test="lastName"]')
        self.postal_code_input = page.locator('[data-test="postalCode"]')

        self.continue_btn = page.locator('[data-test="continue"]')
        self.cancel_btn = page.locator('[data-test="cancel"]')
        self.error_msg = page.locator('[data-test="error"]')

        # checkout overview
        self.overview_container = page.locator("#checkout_summary_container")
        self.overview_items = page.locator(".cart_item")

        # not resolved as locators but stored as strings for get_overview_items method.
        self._item_name_selector = '[data-test="inventory-item-name"]'
        self._item_qty_selector = '[data-test="item-quantity"]'
        self._item_price_selector = '[data-test="inventory-item-price"]'

        self.subtotal_label = page.locator(".summary_subtotal_label")
        self.tax_label = page.locator(".summary_tax_label")
        self.total_label = page.locator(".summary_total_label")

        self.finish_button = page.locator('[data-test="finish"]')

        # Checkout confirmation
        self.complete_container = page.locator("#checkout_complete_container")
        self.confirmation_header = page.locator('[data-test="complete-header"]')
        self.confirmation_message = page.locator('[data-test="complete-text"]')
        self.back_home_button = page.locator('[data-test="back-to-products"]')

    # --------------------------------------------------
    # Checkout information page
    # --------------------------------------------------

    def wait_until_loaded(self) -> None:
        expect(self.page).to_have_url(self.CHECKOUT_INFO_URL)
        expect(self.title).to_be_visible()
        expect(self.title).to_have_text(re.compile(r"^Checkout: Your Information", re.IGNORECASE))
        expect(self.checkout_info_container).to_be_visible()

        expect(self.first_name_input).to_be_visible()
        expect(self.last_name_input).to_be_visible()
        expect(self.postal_code_input).to_be_visible()

    def fill_information(self, first_name: str, last_name: str, postal_code: str, ) -> None:
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)

    def continue_to_overview(self) -> None:
        self.continue_btn.click()

    def assert_error_message(self, expected_message: str) -> None:
        expect(self.error_msg).to_be_visible()
        expect(self.error_msg).to_have_text(expected_message)

    def cancel_checkout(self) -> None:
        self.cancel_btn.click()
        expect(self.page).to_have_url(self.INVENTORY_URL)

    # --------------------------------------------------
    # Checkout overview page
    # --------------------------------------------------

    def wait_until_overview_loaded(self) -> None:
        expect(self.page).to_have_url(self.CHECKOUT_OVERVIEW_URL)
        expect(self.title).to_have_text(re.compile(r"Checkout: Overview", re.IGNORECASE))
        expect(self.overview_container).to_be_visible()
        expect(self.overview_items.first).to_be_visible()

    def get_overview_items(self) -> list[dict]:
        products = []

        for item in self.overview_items.all():
            name = item.locator(self._item_name_selector).inner_text()
            quantity = int(item.locator(self._item_qty_selector).inner_text())
            price_text = item.locator(self._item_price_selector).inner_text()

            products.append({
                "name": name,
                "quantity": quantity,
                "price": Decimal(price_text.replace("$", "")),
            })

        return products

    def _get_amount(self, locator) -> Decimal:
        text = locator.inner_text()

        match = re.search(r"\$([0-9]+\.[0-9]{2})", text)

        if not match:
            raise AssertionError(f"Could not extract monetary amount from: {text}")

        return Decimal(match.group(1))

    def get_item_subtotal(self) -> Decimal:
        return self._get_amount(self.subtotal_label)

    def get_tax(self) -> Decimal:
        return self._get_amount(self.tax_label)

    def get_total(self) -> Decimal:
        return self._get_amount(self.total_label)

    def finish_order(self) -> None:
        self.finish_button.click()

    # --------------------------------------------------
    # Checkout confirmation page
    # --------------------------------------------------

    def wait_until_complete(self) -> None:
        expect(self.page).to_have_url(self.CHECKOUT_COMPLETE_URL)
        expect(self.complete_container).to_be_visible()

    def assert_order_confirmation(self) -> None:
        expect(self.confirmation_header).to_have_text(re.compile(r"^Thank you for your order!$", re.IGNORECASE))
        expect(self.confirmation_message).to_have_text(re.compile(r"Your order has been dispatched, and will arrive just as fast as the pony can get there!", re.IGNORECASE))

    def return_to_inventory(self) -> None:
        self.back_home_button.click()
        expect(self.page).to_have_url(self.INVENTORY_URL)