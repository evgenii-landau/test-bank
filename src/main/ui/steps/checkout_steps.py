import allure
from playwright.sync_api import Page

from src.main.ui.pages.checkout_page import CheckoutPage


class CheckoutSteps:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.checkout_page = CheckoutPage(page)

    @allure.step("Fill checkout form: {first_name}, {last_name}, {postal_code}")
    def fill_form(
        self, first_name: str, last_name: str, postal_code: str
    ) -> "CheckoutSteps":
        self.checkout_page.fill_form(first_name, last_name, postal_code)
        return self

    @allure.step("Continue checkout")
    def continue_checkout(self) -> "CheckoutSteps":
        self.checkout_page.continue_checkout()
        return self

    @allure.step("Finish checkout")
    def finish(self) -> "CheckoutSteps":
        self.checkout_page.finish()
        return self
