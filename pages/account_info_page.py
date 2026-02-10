from .base_page import BasePage
from utils.data_factory import UserData


class AccountInfoPage(BasePage):
    # Account Information form
    TITLE_MR = "input#id_gender1"
    PASSWORD = "input[data-qa='password']"
    DAYS = "select[data-qa='days']"
    MONTHS = "select[data-qa='months']"
    YEARS = "select[data-qa='years']"

    FIRST_NAME = "input[data-qa='first_name']"
    LAST_NAME = "input[data-qa='last_name']"
    COMPANY = "input[data-qa='company']"
    ADDRESS1 = "input[data-qa='address']"
    ADDRESS2 = "input[data-qa='address2']"
    COUNTRY = "select[data-qa='country']"
    STATE = "input[data-qa='state']"
    CITY = "input[data-qa='city']"
    ZIPCODE = "input[data-qa='zipcode']"
    MOBILE = "input[data-qa='mobile_number']"

    CREATE_ACCOUNT = "button[data-qa='create-account']"

    ACCOUNT_CREATED_TEXT = "h2[data-qa='account-created']"
    CONTINUE_BTN = "a[data-qa='continue-button'], a.btn.btn-primary"  # site varies

    def fill_account_info_and_create(self, user: UserData):
        self.expect_visible(self.PASSWORD)
        self.click(self.TITLE_MR)
        self.fill(self.PASSWORD, user.password)

        # Select simple values (avoid flakiness)
        self.page.select_option(self.DAYS, "1")
        self.page.select_option(self.MONTHS, "1")
        self.page.select_option(self.YEARS, "2000")

        self.fill(self.FIRST_NAME, user.first_name)
        self.fill(self.LAST_NAME, user.last_name)
        self.fill(self.COMPANY, user.company)
        self.fill(self.ADDRESS1, user.address1)
        self.fill(self.ADDRESS2, user.address2)
        self.page.select_option(self.COUNTRY, label=user.country)
        self.fill(self.STATE, user.state)
        self.fill(self.CITY, user.city)
        self.fill(self.ZIPCODE, user.zipcode)
        self.fill(self.MOBILE, user.mobile)

        self.click(self.CREATE_ACCOUNT)

    def assert_account_created_and_continue(self):
        self.expect_visible(self.ACCOUNT_CREATED_TEXT)
        self.attach_screenshot("account_created")
        self.click(self.CONTINUE_BTN)
