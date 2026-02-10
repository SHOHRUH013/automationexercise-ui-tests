from .base_page import BasePage


class CheckoutPage(BasePage):
    PLACE_ORDER_BTN = "a[href='/payment'], a.check_out"

    def place_order(self):
        # On AutomationExercise, "Place Order" navigates to payment
        self.page.wait_for_selector(self.PLACE_ORDER_BTN, timeout=15000)
        self.click(self.PLACE_ORDER_BTN)
