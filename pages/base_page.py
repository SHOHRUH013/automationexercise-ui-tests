from playwright.sync_api import Page, expect
import allure


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def goto(self, url: str):
        with allure.step(f"Open URL: {url}"):
            self.page.goto(url, wait_until="domcontentloaded")

    def click(self, locator: str):
        with allure.step(f"Click: {locator}"):
            self.page.locator(locator).click()

    def fill(self, locator: str, value: str):
        with allure.step(f"Fill: {locator}"):
            self.page.locator(locator).fill(value)

    def expect_visible(self, locator: str):
        with allure.step(f"Expect visible: {locator}"):
            expect(self.page.locator(locator)).to_be_visible()

    def expect_text_contains(self, locator: str, text: str):
        with allure.step(f"Expect text contains '{text}' in {locator}"):
            expect(self.page.locator(locator)).to_contain_text(text)

    def attach_screenshot(self, name="screenshot"):
        png = self.page.screenshot(full_page=True)
        allure.attach(png, name=name, attachment_type=allure.attachment_type.PNG)
