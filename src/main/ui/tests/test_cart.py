from playwright.sync_api import expect

from src.main.ui.constants import (
    ALL_THE_THINGS_PRODUCT_NAME,
    BACKPACK_PRODUCT_NAME,
    JACKET_PRODUCT_NAME,
    T_SHIRT_PRODUCT_NAME,
)
from src.main.ui.pages.cart_page import CartPage
from src.main.ui.steps.cart_steps import CartSteps
from src.main.ui.steps.catalog_steps import CatalogSteps


def test_add_item_and_check_in_cart(auth_page):
    catalog_steps = CatalogSteps(auth_page)
    catalog_price = catalog_steps.catalog_page.product_price(
        BACKPACK_PRODUCT_NAME
    ).inner_text()
    catalog_steps.add_to_cart(BACKPACK_PRODUCT_NAME)
    catalog_steps.open_cart()

    cart_steps = CartSteps(auth_page)
    expect(auth_page).to_have_url(CartPage.URL)
    expect(cart_steps.cart_page.continue_shopping_button).to_be_visible()
    expect(cart_steps.cart_page.cart_items).to_have_count(1)
    expect(cart_steps.cart_page.item_names).to_have_text([BACKPACK_PRODUCT_NAME])
    expect(cart_steps.cart_page.item_prices).to_have_text([catalog_price])


def test_add_two_items_and_check_in_cart(auth_page):
    catalog_steps = CatalogSteps(auth_page)
    catalog_steps.add_to_cart(JACKET_PRODUCT_NAME)
    catalog_steps.add_to_cart(T_SHIRT_PRODUCT_NAME)
    expect(
        catalog_steps.catalog_page.remove_from_cart_button(JACKET_PRODUCT_NAME)
    ).to_be_visible()
    expect(
        catalog_steps.catalog_page.remove_from_cart_button(T_SHIRT_PRODUCT_NAME)
    ).to_be_visible()
    expect(catalog_steps.catalog_page.cart_badge).to_have_text("2")

    catalog_steps.open_cart()

    cart_steps = CartSteps(auth_page)
    expect(auth_page).to_have_url(CartPage.URL)
    expect(cart_steps.cart_page.checkout_button).to_be_visible()
    expect(cart_steps.cart_page.item_names).to_have_text(
        [JACKET_PRODUCT_NAME, T_SHIRT_PRODUCT_NAME]
    )


def test_remove_items_from_cart(auth_page):
    catalog_steps = CatalogSteps(auth_page)
    catalog_steps.add_to_cart(BACKPACK_PRODUCT_NAME)
    catalog_steps.add_to_cart(ALL_THE_THINGS_PRODUCT_NAME)
    expect(catalog_steps.catalog_page.cart_badge).to_have_text("2")

    catalog_steps.open_cart()

    cart_steps = CartSteps(auth_page)

    expect(auth_page).to_have_url(CartPage.URL)
    expect(cart_steps.cart_page.checkout_button).to_be_visible()
    expect(cart_steps.cart_page.item_names).to_have_text(
        [BACKPACK_PRODUCT_NAME, ALL_THE_THINGS_PRODUCT_NAME]
    )

    cart_steps.remove_product(BACKPACK_PRODUCT_NAME)
    cart_steps.remove_product(ALL_THE_THINGS_PRODUCT_NAME)

    expect(cart_steps.cart_page.item_names).to_have_count(0)
    expect(cart_steps.cart_page.cart_badge).to_have_count(0)
