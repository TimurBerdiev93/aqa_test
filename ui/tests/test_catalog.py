from playwright.sync_api import expect
from ui.steps.catalog_steps import CatalogSteps


def test_count_catalog(authenticated_page):
    steps = CatalogSteps(authenticated_page)

    assert steps.get_products_count() == 6


def test_sorted_by_name(authenticated_page):
    steps = CatalogSteps(authenticated_page)

    steps.sort_product("az")
    assert steps.get_products_name() == sorted(
        steps.get_products_name()
    )

    steps.sort_product("za")
    assert steps.get_products_name() == sorted(
        steps.get_products_name(),
        reverse=True
    )


def test_sort_by_price(authenticated_page):
    steps = CatalogSteps(authenticated_page)

    steps.sort_product("lohi")
    assert steps.get_products_prices() == sorted(
        steps.get_products_prices()
    )

    steps.sort_product("hilo")
    assert steps.get_products_prices() == sorted(
        steps.get_products_prices(),
        reverse=True
    )


def test_add_to_cart(authenticated_page):
    steps = CatalogSteps(authenticated_page)

    steps.add_to_cart("Sauce Labs Bike Light")

    assert steps.cart_count() == 1


def test_add_and_remove_onesie(authenticated_page):
    steps = CatalogSteps(authenticated_page)

    steps.add_to_cart("Sauce Labs Onesie")
    assert steps.cart_count() == 1

    steps.remove_from_cart("Sauce Labs Onesie")
    assert steps.cart_count() == 0


def test_product_details_onesie(authenticated_page):
    steps = CatalogSteps(authenticated_page)

    name, price, detail_name, detail_price = (
        steps.open_products_details("Sauce Labs Onesie")
    )

    assert name == detail_name
    assert price == detail_price


def test_product_details_fleece_jacket(authenticated_page):
    steps = CatalogSteps(authenticated_page)

    name, price, detail_name, detail_price = (
        steps.open_products_details("Sauce Labs Fleece Jacket")
    )

    assert name == detail_name
    assert price == detail_price


def test_remove_item_from_catalog(authenticated_page):
    steps = CatalogSteps(authenticated_page)

    steps.remove_from_cart("Test.allTheThings() T-Shirt (Red)")
