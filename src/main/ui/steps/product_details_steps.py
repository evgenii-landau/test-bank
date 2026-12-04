from playwright.sync_api import Page

from src.main.ui.pages.product_details_page import ProductDetailsPage


class ProductDetailsSteps:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.product_details_page = ProductDetailsPage(page)


