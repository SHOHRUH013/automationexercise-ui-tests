import allure
from utils.data_factory import generate_user
from pages.home_page import HomePage
from pages.signup_login_page import SignupLoginPage
from pages.account_info_page import AccountInfoPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.payment_page import PaymentPage


@allure.epic("AutomationExercise UI Testing")
@allure.feature("End-to-End Purchase Flow")
@allure.title("Registration → Add 2 products → Verify cart → Purchase all (Allure)")
def test_e2e_registration_add_to_cart_and_buy(page):
    user = generate_user()

    home = HomePage(page)
    signup = SignupLoginPage(page)
    account = AccountInfoPage(page)
    products = ProductsPage(page)
    cart = CartPage(page)
    checkout = CheckoutPage(page)
    payment = PaymentPage(page)

    with allure.step("Open home page"):
        home.open()

    with allure.step("Register a new user"):
        home.go_to_signup_login()
        signup.start_signup(user)
        account.fill_account_info_and_create(user)
        account.assert_account_created_and_continue()

    with allure.step("Add 2 products to cart"):
        products.add_two_products_fast()

    with allure.step("Verify 2 products are in the cart"):
        cart.assert_two_items_in_cart()

    with allure.step("Checkout and place order"):
        cart.proceed_to_checkout()
        checkout.place_order()

    with allure.step("Pay and confirm order placed"):
        payment.pay_and_confirm()
        payment.assert_order_placed()
