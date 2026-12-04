import allure
from playwright.sync_api import Page

from src.main.ui.pages.cart_page import CartPage


class CartSteps:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.cart_page = CartPage(page)

    @allure.step("Remove {product_name} from cart")
    def remove_product(self, product_name: str) -> "CartSteps":
        self.cart_page.remove_from_cart(product_name)
        return self

    @allure.step("Go to checkout")
    def checkout(self) -> "CartSteps":
        self.cart_page.checkout()
        return self
