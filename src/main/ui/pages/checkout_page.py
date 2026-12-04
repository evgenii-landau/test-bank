from playwright.sync_api import Page

from src.main.ui.constants import (
    CHECKOUT_COMPLETE_URL,
    CHECKOUT_STEP_ONE_URL,
    CHECKOUT_STEP_TWO_URL,
)
from src.main.ui.pages.base_page import BasePage


class CheckoutPage(BasePage):
    STEP_ONE_URL = CHECKOUT_STEP_ONE_URL
    STEP_TWO_URL = CHECKOUT_STEP_TWO_URL
    COMPLETE_URL = CHECKOUT_COMPLETE_URL

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.first_name_input = page.get_by_label("First Name")
        self.last_name_input = page.get_by_label("Last Name")
        self.postal_code_input = page.get_by_label("Zip/Postal Code")
        self.continue_button = page.get_by_role("button", name="Continue")
        self.error_message = page.get_by_role("alert")
        self.item_total = page.locator("[data-test='subtotal-label']")
        self.tax = page.locator("[data-test='tax-label']")
        self.total = page.locator("[data-test='total-label']")
        self.finish_button = page.get_by_role("button", name="Finish")
        self.complete_message = page.locator("[data-test='complete-header']")


    def fill_form(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)

    def continue_checkout(self) -> None:
        self.continue_button.click()

    def finish(self) -> None:
        self.finish_button.click()
