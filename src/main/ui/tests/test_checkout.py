from playwright.sync_api import expect

from src.main.ui.constants import (
    FIRST_NAME,
    JACKET_PRODUCT_NAME,
    LAST_NAME,
    ORDER_COMPLETE_MESSAGE,
    POSTAL_CODE,
    POSTAL_CODE_REQUIRED_ERROR,
    T_SHIRT_PRODUCT_NAME,
)
from src.main.ui.pages.cart_page import CartPage
from src.main.ui.pages.checkout_page import CheckoutPage
from src.main.ui.steps.cart_steps import CartSteps
from src.main.ui.steps.catalog_steps import CatalogSteps
from src.main.ui.steps.checkout_steps import CheckoutSteps
from src.main.ui.utils.prices import calculate_tax, price_to_number


def test_checkout_two_items(auth_page):
    catalog_steps = CatalogSteps(auth_page)
    prices = [
        catalog_steps.catalog_page.product_price(JACKET_PRODUCT_NAME).inner_text(),
        catalog_steps.catalog_page.product_price(T_SHIRT_PRODUCT_NAME).inner_text(),
    ]
    items_total = sum(price_to_number(price) for price in prices)
    tax = calculate_tax(items_total)

    catalog_steps.add_to_cart(JACKET_PRODUCT_NAME)
    catalog_steps.add_to_cart(T_SHIRT_PRODUCT_NAME)
    expect(catalog_steps.catalog_page.cart_badge).to_have_text("2")

    catalog_steps.open_cart()

    cart_steps = CartSteps(auth_page)
    expect(auth_page).to_have_url(CartPage.URL)
    expect(cart_steps.cart_page.checkout_button).to_be_visible()
    expect(cart_steps.cart_page.item_names).to_have_text(
        [JACKET_PRODUCT_NAME, T_SHIRT_PRODUCT_NAME]
    )

    cart_steps.checkout()

    checkout_steps = CheckoutSteps(auth_page)
    expect(auth_page).to_have_url(CheckoutPage.STEP_ONE_URL)
    expect(checkout_steps.checkout_page.continue_button).to_be_visible()

    checkout_steps.fill_form(FIRST_NAME, LAST_NAME, POSTAL_CODE)
    checkout_steps.continue_checkout()

    expect(auth_page).to_have_url(CheckoutPage.STEP_TWO_URL)
    expect(checkout_steps.checkout_page.finish_button).to_be_visible()
    expect(checkout_steps.checkout_page.item_total).to_have_text(
        f"Item total: ${items_total:.2f}"
    )
    expect(checkout_steps.checkout_page.tax).to_have_text(f"Tax: ${tax:.2f}")
    expect(checkout_steps.checkout_page.total).to_have_text(
        f"Total: ${items_total + tax:.2f}"
    )

    checkout_steps.finish()

    expect(auth_page).to_have_url(CheckoutPage.COMPLETE_URL)
    expect(checkout_steps.checkout_page.complete_message).to_have_text(
        ORDER_COMPLETE_MESSAGE
    )
    expect(checkout_steps.checkout_page.cart_badge).to_have_count(0)


def test_checkout_without_postal_code(auth_page):
    catalog_steps = CatalogSteps(auth_page)
    catalog_steps.add_to_cart(JACKET_PRODUCT_NAME)
    expect(catalog_steps.catalog_page.cart_badge).to_have_text("1")

    catalog_steps.open_cart()

    cart_steps = CartSteps(auth_page)
    expect(auth_page).to_have_url(CartPage.URL)
    expect(cart_steps.cart_page.checkout_button).to_be_visible()
    expect(cart_steps.cart_page.item_names).to_have_text([JACKET_PRODUCT_NAME])

    cart_steps.checkout()

    checkout_steps = CheckoutSteps(auth_page)
    expect(auth_page).to_have_url(CheckoutPage.STEP_ONE_URL)
    expect(checkout_steps.checkout_page.continue_button).to_be_visible()

    checkout_steps.fill_form(FIRST_NAME, LAST_NAME, "")
    checkout_steps.continue_checkout()

    expect(checkout_steps.checkout_page.error_message).to_have_text(
        POSTAL_CODE_REQUIRED_ERROR
    )
    expect(auth_page).to_have_url(CheckoutPage.STEP_ONE_URL)
