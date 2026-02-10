from .base_page import BasePage
from playwright.sync_api import expect


class CartPage(BasePage):
    CART_ROWS = "tr[id^='product-']"
    CHECKOUT_BTN = "a.check_out"

    def assert_two_items_in_cart(self):
        rows = self.page.locator(self.CART_ROWS)
        expect(rows).to_have_count(2)
        self.attach_screenshot("cart_with_2_items")

    def proceed_to_checkout(self):
        self.click(self.CHECKOUT_BTN)
