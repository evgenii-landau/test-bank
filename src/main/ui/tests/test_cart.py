from playwright.sync_api import expect

from src.main.ui.constants import (
    ALL_THE_THINGS_PRODUCT_NAME,
    BACKPACK_PRODUCT_NAME,
    CART_URL,
    JACKET_PRODUCT_NAME,
    T_SHIRT_PRODUCT_NAME,
)
from src.main.ui.pages.basket_page import BasketPage
from src.main.ui.pages.cart_page import CartPage
from src.main.ui.pages.catalog_page import CatalogPage


def test_add_item_and_check_in_cart(auth_page):
    catalog = CatalogPage(auth_page)
    expected_name = catalog.expected_name(BACKPACK_PRODUCT_NAME)
    expected_price = catalog.expected_price(BACKPACK_PRODUCT_NAME)
    catalog.add_to_cart_button(BACKPACK_PRODUCT_NAME).click()
    catalog.cart_link.click()

    expect(auth_page).to_have_url(BasketPage.URL)

    cart = CartPage(auth_page)

    expect(auth_page.get_by_role("button", name="Continue Shopping")).to_be_visible()

    cart_items = auth_page.locator("[data-test='inventory-item']")
    expect(cart_items).to_have_count(1)
    expect(cart_items.locator("[data-test='inventory-item-name']")).to_have_text(
        expected_name
    )
    expect(cart_items.locator("[data-test='inventory-item-price']")).to_have_text(
        expected_price
    )


def test_add_two_items_and_check_in_cart(auth_page):
    jacket_product_card = auth_page.locator("[data-test='inventory-item']").filter(
        has_text=JACKET_PRODUCT_NAME
    )
    t_shirt_product_card = auth_page.locator("[data-test='inventory-item']").filter(
        has_text=T_SHIRT_PRODUCT_NAME
    )
    jacket_product_card.get_by_role("button", name="Add to cart").click()
    t_shirt_product_card.get_by_role("button", name="Add to cart").click()

    expect(jacket_product_card.get_by_role("button", name="Remove")).to_be_visible()
    expect(t_shirt_product_card.get_by_role("button", name="Remove")).to_be_visible()
    expect(auth_page.locator("[data-test='shopping-cart-badge']")).to_have_text("2")

    auth_page.locator("[data-test='shopping-cart-link']").click()

    expect(auth_page).to_have_url(CART_URL)
    expect(auth_page.get_by_role("button", name="Checkout")).to_be_visible()

    cart_item_names = auth_page.locator("[data-test='inventory-item-name']")
    expect(cart_item_names).to_have_text([JACKET_PRODUCT_NAME, T_SHIRT_PRODUCT_NAME])


def test_remove_items_from_cart(auth_page):
    backpack_product_card = auth_page.locator("[data-test='inventory-item']").filter(
        has_text=BACKPACK_PRODUCT_NAME
    )
    all_the_things_product_card = auth_page.locator(
        "[data-test='inventory-item']"
    ).filter(has_text=ALL_THE_THINGS_PRODUCT_NAME)
    backpack_product_card.get_by_role("button", name="Add to cart").click()
    all_the_things_product_card.get_by_role("button", name="Add to cart").click()

    cart_badge = auth_page.locator("[data-test='shopping-cart-badge']")
    cart_item_names = auth_page.locator("[data-test='inventory-item-name']")

    expect(cart_badge).to_have_text("2")

    auth_page.locator("[data-test='shopping-cart-link']").click()

    expect(auth_page).to_have_url(CART_URL)
    expect(auth_page.get_by_role("button", name="Checkout")).to_be_visible()
    expect(cart_item_names).to_have_text(
        [BACKPACK_PRODUCT_NAME, ALL_THE_THINGS_PRODUCT_NAME]
    )

    auth_page.locator("[data-test='inventory-item']").filter(
        has_text=BACKPACK_PRODUCT_NAME
    ).get_by_role("button", name="Remove").click()
    auth_page.locator("[data-test='inventory-item']").filter(
        has_text=ALL_THE_THINGS_PRODUCT_NAME
    ).get_by_role("button", name="Remove").click()

    expect(cart_item_names).to_have_count(0)
    expect(cart_badge).to_have_count(0)
