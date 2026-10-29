import pytest
from playwright.sync_api import expect, sync_playwright

from src.main.ui.constants import (
    INVENTORY_URL,
    STANDARD_USERNAME,
    USER_PASSWORD,
)
from src.main.ui.steps.login_steps import LoginSteps


@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="session")
def browser(playwright_instance):
    browser = playwright_instance.chromium.launch(headless=True)
    yield browser
    browser.close()


@pytest.fixture(scope="function")
def page(browser):
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture(scope="function")
def auth_page(page, request):
    username = getattr(request, "param", STANDARD_USERNAME)
    LoginSteps(page).open_login_page().login(username, USER_PASSWORD)
    expect(page).to_have_url(INVENTORY_URL)

    return page
