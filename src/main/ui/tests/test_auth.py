import pytest
from playwright.sync_api import expect

from src.main.ui.constants import (
    INVENTORY_URL,
    LOCKED_OUT_ERROR_MESSAGE,
    LOCKED_OUT_USERNAME,
    MAIN_URL,
    STANDARD_USERNAME,
    USER_PASSWORD,
    VISUAL_USERNAME,
)
from src.main.ui.pages.login_page import LoginPage
from src.main.ui.steps.catalog_steps import CatalogSteps
from src.main.ui.steps.login_steps import LoginSteps


def test_auth(page):
    LoginSteps(page).open_login_page().login(STANDARD_USERNAME, USER_PASSWORD)

    expect(page).to_have_url(INVENTORY_URL)


def test_login_locked_out_user(page):
    login_steps = (
        LoginSteps(page).open_login_page().login(LOCKED_OUT_USERNAME, USER_PASSWORD)
    )

    expect(page).to_have_url(MAIN_URL)
    expect(login_steps.login_page.error_message).to_have_text(LOCKED_OUT_ERROR_MESSAGE)


@pytest.mark.parametrize(
    "auth_page", [STANDARD_USERNAME, VISUAL_USERNAME], indirect=True
)
def test_logout(auth_page):
    CatalogSteps(auth_page).logout()

    expect(auth_page).to_have_url(MAIN_URL)
    expect(LoginPage(auth_page).login_button).to_be_visible()
