from playwright.sync_api import Locator, Page

from src.main.ui.constants import INVENTORY_URL
from src.main.ui.pages.base_page import BasePage


class CatalogPage(BasePage):
    URL = INVENTORY_URL

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.product_cards = page.locator("[data-test='inventory-item']")
        self.product_names = page.locator("[data-test='inventory-item-name']")
        self.product_prices = page.locator("[data-test='inventory-item-price']")
        self.sort_select = page.get_by_label("Sort products")

    def product_card(self, product_name: str) -> Locator:
        return self.product_cards.filter(has_text=product_name)

    def product_name(self, product_name: str) -> Locator:
        return self.product_card(product_name).locator(
            "[data-test='inventory-item-name']"
        )

    def product_price(self, product_name: str) -> Locator:
        return self.product_card(product_name).locator(
            "[data-test='inventory-item-price']"
        )

    def add_to_cart_button(self, product_name: str) -> Locator:
        return self.product_card(product_name).get_by_role("button", name="Add to cart")

    def remove_from_cart_button(self, product_name: str) -> Locator:
        return self.product_card(product_name).get_by_role("button", name="Remove")

    def sort_by(self, option_label: str) -> None:
        self.sort_select.select_option(label=option_label)

    def add_to_cart(self, product_name: str) -> None:
        self.add_to_cart_button(product_name).click()

    def remove_from_cart(self, product_name: str) -> None:
        self.remove_from_cart_button(product_name).click()

    def open_product_details(self, product_name: str) -> None:
        self.product_name(product_name).click()
