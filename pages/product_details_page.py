import re
from playwright.sync_api import Page, expect


class ProductDetailsPage:

    def __init__(self, page: Page):
        self.page = page

        # Product details
        self.details_container = page.locator("div.inventory_details")
        self.product_name = page.locator(".inventory_details_name")
        self.product_desc = page.locator(".inventory_details_desc")
        self.product_image = page.locator(".inventory_details_img")
        self.product_price = page.locator(".inventory_details_price")

        # Cart
        self.add_to_cart_button = page.locator('[data-test="add-to-cart"]')
        self.remove_from_cart_button = page.locator('[data-test="remove"]')
        self.cart_badge = page.locator('[data-test="shopping-cart-badge"]')

        # Navigation
        self.back_to_products = page.locator('[data-test="back-to-products"]')

    def wait_until_loaded(self) -> None:
        expect(self.page).to_have_url(
            re.compile(r".*/inventory-item\.html\?id=\d+")
        )
        expect(self.details_container).to_be_visible()
        expect(self.product_name).to_be_visible()
        expect(self.product_desc).to_be_visible()

        expect(self.product_image).to_be_visible()
        expect(self.product_image).to_have_js_property("complete", True,)
        expect(self.product_image, "Product image failed to load.").not_to_have_js_property("naturalWidth", 0)

        expect(self.product_price).to_be_visible()

    def get_product_name(self) -> str:
        return self.product_name.inner_text()

    def get_product_desc(self) -> str:
        return self.product_desc.inner_text()

    def get_product_price(self) -> float:
        price = self.product_price.inner_text()
        return float(price.replace("$", ""))

    def add_to_cart(self) -> None:
        self.add_to_cart_button.click()

    def remove_from_cart(self) -> None:
        self.remove_from_cart_button.click()

    def assert_cart_count(self, expected_count: int) -> None:
        if expected_count == 0:
            expect(self.cart_badge).to_have_count(0)
        else:
            expect(self.cart_badge).to_have_text(str(expected_count))

    def go_back_to_products(self) -> None:
        self.back_to_products.click()