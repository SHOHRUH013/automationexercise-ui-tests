from .base_page import BasePage
from utils.data_factory import UserData


class SignupLoginPage(BasePage):
    # New User Signup
    SIGNUP_NAME = "input[data-qa='signup-name']"
    SIGNUP_EMAIL = "input[data-qa='signup-email']"
    SIGNUP_BUTTON = "button[data-qa='signup-button']"

    def start_signup(self, user: UserData):
        self.expect_visible(self.SIGNUP_NAME)
        self.fill(self.SIGNUP_NAME, user.name)
        self.fill(self.SIGNUP_EMAIL, user.email)
        self.click(self.SIGNUP_BUTTON)
