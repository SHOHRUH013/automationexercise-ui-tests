from .base_page import BasePage


class PaymentPage(BasePage):
    NAME_ON_CARD = "input[data-qa='name-on-card']"
    CARD_NUMBER = "input[data-qa='card-number']"
    CVC = "input[data-qa='cvc']"
    EXPIRY_MONTH = "input[data-qa='expiry-month']"
    EXPIRY_YEAR = "input[data-qa='expiry-year']"
    PAY_CONFIRM = "button[data-qa='pay-button']"

    ORDER_PLACED = "h2[data-qa='order-placed']"

    def pay_and_confirm(self):
        self.expect_visible(self.NAME_ON_CARD)
        self.fill(self.NAME_ON_CARD, "Test User")
        self.fill(self.CARD_NUMBER, "4111111111111111")
        self.fill(self.CVC, "123")
        self.fill(self.EXPIRY_MONTH, "12")
        self.fill(self.EXPIRY_YEAR, "2030")
        self.click(self.PAY_CONFIRM)

    def assert_order_placed(self):
        self.expect_visible(self.ORDER_PLACED)
        self.attach_screenshot("order_placed")
