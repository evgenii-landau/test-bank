import pytest
from playwright.sync_api import expect

from src.main.ui.constants import (
    BIKE_PRODUCT_NAME,
    COUNT_ITEMS_ON_PAGE,
    JACKET_PRODUCT_NAME,
    ONESIE_PRODUCT_NAME,
    SORT_NAME_A_TO_Z,
    SORT_NAME_Z_TO_A,
    SORT_PRICE_HIGH_TO_LOW,
    SORT_PRICE_LOW_TO_HIGH,
)
from src.main.ui.pages.cart_page import CartPage
from src.main.ui.steps.cart_steps import CartSteps
from src.main.ui.steps.catalog_steps import CatalogSteps
from src.main.ui.steps.product_details_steps import ProductDetailsSteps
from src.main.ui.utils.prices import price_to_number


def test_count_catalog(auth_page):
    catalog_steps = CatalogSteps(auth_page)
    expect(catalog_steps.catalog_page.product_cards).to_have_count(COUNT_ITEMS_ON_PAGE)


def test_sort_by_name_a_to_z(auth_page):
    catalog_steps = CatalogSteps(auth_page)
    expect(catalog_steps.catalog_page.product_names).to_have_count(COUNT_ITEMS_ON_PAGE)

    names_before_sort = catalog_steps.catalog_page.product_names.all_text_contents()
    catalog_steps.sort_by(SORT_NAME_Z_TO_A)
    expect(catalog_steps.catalog_page.product_names).to_have_text(
        sorted(names_before_sort, reverse=True)
    )

    catalog_steps.sort_by(SORT_NAME_A_TO_Z)
    expect(catalog_steps.catalog_page.product_names).to_have_text(
        sorted(names_before_sort)
    )


def test_sort_by_name_z_to_a(auth_page):
    catalog_steps = CatalogSteps(auth_page)
    expect(catalog_steps.catalog_page.product_names).to_have_count(COUNT_ITEMS_ON_PAGE)

    names_before_sort = catalog_steps.catalog_page.product_names.all_text_contents()
    catalog_steps.sort_by(SORT_NAME_Z_TO_A)
    expect(catalog_steps.catalog_page.product_names).to_have_text(
        sorted(names_before_sort, reverse=True)
    )


def test_sort_by_price_low_to_high(auth_page):
    catalog_steps = CatalogSteps(auth_page)
    expect(catalog_steps.catalog_page.product_prices).to_have_count(COUNT_ITEMS_ON_PAGE)

    prices_before_sort = catalog_steps.catalog_page.product_prices.all_text_contents()
    catalog_steps.sort_by(SORT_PRICE_LOW_TO_HIGH)
    expect(catalog_steps.catalog_page.product_prices).to_have_text(
        sorted(prices_before_sort, key=price_to_number)
    )


def test_sort_by_price_high_to_low(auth_page):
    catalog_steps = CatalogSteps(auth_page)
    expect(catalog_steps.catalog_page.product_prices).to_have_count(COUNT_ITEMS_ON_PAGE)

    prices_before_sort = catalog_steps.catalog_page.product_prices.all_text_contents()
    catalog_steps.sort_by(SORT_PRICE_HIGH_TO_LOW)
    expect(catalog_steps.catalog_page.product_prices).to_have_text(
        sorted(prices_before_sort, key=price_to_number, reverse=True)
    )


def test_add_sauce_labs_bike_light_to_cart(auth_page):
    catalog_steps = CatalogSteps(auth_page)

    catalog_steps.add_to_cart(BIKE_PRODUCT_NAME)
    expect(
        catalog_steps.catalog_page.remove_from_cart_button(BIKE_PRODUCT_NAME)
    ).to_be_visible()
    expect(catalog_steps.catalog_page.cart_badge).to_have_text("1")

    catalog_steps.open_cart()
    cart_steps = CartSteps(auth_page)
    expect(auth_page).to_have_url(CartPage.URL)
    expect(cart_steps.cart_page.title).to_be_visible()
    expect(cart_steps.cart_page.item_names).to_have_text([BIKE_PRODUCT_NAME])


def test_remove_sauce_labs_onesie_in_cart(auth_page):
    catalog_steps = CatalogSteps(auth_page)
    catalog_steps.add_to_cart(ONESIE_PRODUCT_NAME)
    catalog_steps.open_cart()

    cart_steps = CartSteps(auth_page)
    expect(cart_steps.cart_page.title).to_be_visible()
    expect(cart_steps.cart_page.item_names).to_have_text([ONESIE_PRODUCT_NAME])

    cart_steps.remove_product(ONESIE_PRODUCT_NAME)
    expect(cart_steps.cart_page.item_names).to_have_count(0)
    expect(cart_steps.cart_page.cart_badge).to_have_count(0)


def test_add_and_remove_sauce_labs_onesie_in_catalog(auth_page):
    catalog_steps = CatalogSteps(auth_page)
    catalog_steps.add_to_cart(ONESIE_PRODUCT_NAME)
    expect(
        catalog_steps.catalog_page.remove_from_cart_button(ONESIE_PRODUCT_NAME)
    ).to_be_visible()
    expect(catalog_steps.catalog_page.cart_badge).to_have_text("1")

    catalog_steps.remove_product(ONESIE_PRODUCT_NAME)
    expect(
        catalog_steps.catalog_page.add_to_cart_button(ONESIE_PRODUCT_NAME)
    ).to_be_visible()
    expect(catalog_steps.catalog_page.cart_badge).to_have_count(0)


@pytest.mark.parametrize("product_name", [ONESIE_PRODUCT_NAME, JACKET_PRODUCT_NAME])
def test_product_details_match_catalog(auth_page, product_name):
    catalog_steps = CatalogSteps(auth_page)
    catalog_price = catalog_steps.catalog_page.product_price(product_name).inner_text()

    catalog_steps.open_product_details_page(product_name)

    product_details_steps = ProductDetailsSteps(auth_page)
    expect(product_details_steps.product_details_page.back_button).to_be_visible()
    expect(product_details_steps.product_details_page.product_name).to_have_text(
        product_name
    )
    expect(product_details_steps.product_details_page.product_price).to_have_text(
        catalog_price
    )
