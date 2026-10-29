from playwright.sync_api import Page


class ProductDetailsPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.product_details_page = ProductDetailsPage(page)

    
