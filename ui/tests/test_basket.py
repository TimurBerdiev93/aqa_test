from playwright.sync_api import expect
from ui.steps.basket_steps import BasketSteps
from ui.steps.catalog_steps import CatalogSteps
from ui.steps.checkout_steps import CheckoutSteps
from ui.utils.constants import Urls


def test_to_cart(authenticated_page):
    catalog = CatalogSteps(authenticated_page)
    basket = BasketSteps(authenticated_page)

    catalog.add_to_cart("Sauce Labs Fleece Jacket")
    catalog.add_to_cart("Sauce Labs Bolt T-Shirt")

    basket.open_cart()

    assert len(basket.get_item_names()) == 2

    basket.expect_item_in_cart("Sauce Labs Fleece Jacket")
    basket.expect_item_in_cart("Sauce Labs Bolt T-Shirt")


def test_remove_from_cart(authenticated_page):
    catalog = CatalogSteps(authenticated_page)
    basket = BasketSteps(authenticated_page)

    catalog.add_to_cart("Sauce Labs Backpack")
    catalog.add_to_cart("Test.allTheThings() T-Shirt (Red)")

    basket.open_cart()

    assert len(basket.get_item_names()) == 2

    basket.expect_item_in_cart("Sauce Labs Backpack")
    basket.expect_item_in_cart("Test.allTheThings() T-Shirt (Red)")

    basket.remove_item_from_cart("Sauce Labs Backpack")
    basket.remove_item_from_cart("Test.allTheThings() T-Shirt (Red)")

    assert len(basket.get_item_names()) == 0

    basket.expect_not_item_in_cart("Sauce Labs Backpack")
    basket.expect_not_item_in_cart("Test.allTheThings() T-Shirt (Red)")


def test_e2e(authenticated_page):
    catalog = CatalogSteps(authenticated_page)
    basket = BasketSteps(authenticated_page)
    checkout = CheckoutSteps(authenticated_page)

    catalog.add_to_cart("Sauce Labs Fleece Jacket")
    catalog.add_to_cart("Sauce Labs Bolt T-Shirt")

    assert catalog.cart_count() == 2

    basket.open_cart()

    assert len(basket.get_item_names()) == 2

    basket.expect_item_in_cart("Sauce Labs Fleece Jacket")
    basket.expect_item_in_cart("Sauce Labs Bolt T-Shirt")

    item_total = basket.get_item_total_prices()

    basket.open_checkout()

    expect(authenticated_page).to_have_url(Urls.CHECKOUT)

    checkout.checkout_input_info(
        first_name="Ivan",
        last_name="Ivanov",
        postal_code="235678"
    )

    actual_item_total = (
        checkout.get_item_total_after_continue()
    )

    assert round(actual_item_total, 2) == round(item_total, 2)

    tax = checkout.get_tax()
    total = checkout.get_total()

    assert round(item_total + tax, 2) == round(total, 2)

    checkout.checkout_finish()

    assert checkout.get_success_text() == "Thank you for your order!"









