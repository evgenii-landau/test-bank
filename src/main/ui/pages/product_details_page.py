from playwright.sync_api import Page

from src.main.ui.pages.base_page import BasePage


class ProductDetailsPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.back_button = page.get_by_role("button", name="Back to products")
        self.product_name = page.locator("[data-test='inventory-item-name']")
        self.product_price = page.locator("[data-test='inventory-item-price']")
