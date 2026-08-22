from ui.steps.login_steps import LoginSteps
from ui.steps.catalog_steps import CatalogSteps
from ui.pages.catalog_pages import CatalogPage
from ui.utils.constants import Urls
from playwright.sync_api import expect


def test_auth(page):
    steps = LoginSteps(page)

    steps.open_login_page().login("standard_user", "secret_sauce")
    catalog = CatalogPage(page)
    assert catalog.get_products_count() > 0, "Ожидаем товары на странице каталога"


def test_invalid_auth_by_login(page):
    steps = LoginSteps(page)

    steps.open_login_page().login("locked_out_user", "secret_sauce")

    error_text = steps.error_message()
    assert "locked out" in error_text, "Ожидаем сообщение о заблокированном пользователе"


def test_logout_user(authenticated_page):
    catalog = CatalogSteps(authenticated_page)

    assert catalog.get_products_count() > 0, "Ожидаем товары на странице каталога"

    catalog.logout()
    assert authenticated_page.url == Urls.BASE


def test_artifacts_failure(page):
    steps = LoginSteps(page)

    steps.open_login_page().login(
        "standard_user",
        "secret_sauce"
    )

    expect(
        page.get_by_text("ЭТОГО ТЕКСТА ТОЧНО НЕТ")
    ).to_be_visible(timeout=3000)

