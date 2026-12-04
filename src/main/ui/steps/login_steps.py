import allure
from playwright.sync_api import Page

from src.main.ui.pages.login_page import LoginPage


class LoginSteps:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.login_page = LoginPage(page)

    @allure.step("Open login page")
    def open_login_page(self) -> "LoginSteps":
        self.login_page.open()
        return self

    @allure.step("Log in as {username}")
    def login(self, username: str, password: str) -> "LoginSteps":
        self.login_page.login(username, password)
        return self
