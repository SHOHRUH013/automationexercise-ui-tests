from .base_page import BasePage


class HomePage(BasePage):
    URL = "https://www.automationexercise.com/"

    SIGNUP_LOGIN = "a[href='/login']"
    PRODUCTS = "a[href='/products']"
    CART = "a[href='/view_cart']"

    def open(self):
        self.goto(self.URL)

    def go_to_signup_login(self):
        self.click(self.SIGNUP_LOGIN)

    def go_to_products(self):
        self.click(self.PRODUCTS)

    def go_to_cart(self):
        self.click(self.CART)
