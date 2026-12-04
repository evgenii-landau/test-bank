from playwright.sync_api import Locator, Page

from src.main.ui.constants import CART_URL
from src.main.ui.pages.base_page import BasePage


class CartPage(BasePage):
    URL = CART_URL

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.title = page.get_by_text("Your Cart")
        self.cart_items = page.locator("[data-test='inventory-item']")
        self.item_names = page.locator("[data-test='inventory-item-name']")
        self.item_prices = page.locator("[data-test='inventory-item-price']")
        self.continue_shopping_button = page.get_by_role(
            "button", name="Continue Shopping"
        )
        self.checkout_button = page.get_by_role("button", name="Checkout")

    def remove_from_cart_button(self, product_name: str) -> Locator:
        return self.cart_items.filter(has_text=product_name).get_by_role(
            "button", name="Remove"
        )

    def remove_from_cart(self, product_name: str) -> None:
        self.remove_from_cart_button(product_name).click()

    def checkout(self) -> None:
        self.checkout_button.click()
