import allure
from playwright.sync_api import Page

from src.main.ui.pages.catalog_page import CatalogPage


class CatalogSteps:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.catalog_page = CatalogPage(page)

    @allure.step("Sort products by {option_label}")
    def sort_by(self, option_label: str) -> "CatalogSteps":
        self.catalog_page.sort_by(option_label)
        return self

    @allure.step("Logout")
    def logout(self) -> "CatalogSteps":
        self.catalog_page.logout()
        return self

    @allure.step("Add {product_name} to cart")
    def add_to_cart(self, product_name: str) -> "CatalogSteps":
        self.catalog_page.add_to_cart(product_name)
        return self

    @allure.step("Remove {product_name} from cart")
    def remove_product(self, product_name: str) -> "CatalogSteps":
        self.catalog_page.remove_from_cart(product_name)
        return self

    @allure.step("Open details of {product_name}")
    def open_product_details_page(self, product_name: str) -> "CatalogSteps":
        self.catalog_page.open_product_details(product_name)
        return self

    @allure.step("Open cart")
    def open_cart(self) -> "CatalogSteps":
        self.catalog_page.open_cart()
        return self
