import allure
from playwright.sync_api import Page
from ui.pages.basket_page import BasketPage


class BasketSteps:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.basket_page = BasketPage(page)

    # --- Навигация ---
    @allure.step("Открыть корзину")
    def open_cart(self):
        self.basket_page.open_cart()
        return self

    @allure.step("Открыть checkout")
    def open_checkout(self):
        self.basket_page.checkout()
        return self

    # --- Добавление и удаление ---
    @allure.step("Удалить {product_name} из корзины")
    def remove_item_from_cart(self, product_name: str):
        self.basket_page.remove_item(product_name)
        return self

    # --- Проверки ---
    @allure.step("Проверить что товар в корзине: {product_name}")
    def expect_item_in_cart(self, product_name: str):
        self.basket_page.expect_item_in_cart(product_name)
        return self

    @allure.step("Проверить что товар отсутствует в корзине")
    def expect_not_item_in_cart(self, product_name: str):
        self.basket_page.expect_not_item_in_cart(product_name)
        return self

    @allure.step("Получить список названий товаров")
    def get_item_names(self) -> list[str]:
        return self.basket_page.get_item_names()

    @allure.step("Получить список цен товаров")
    def get_item_prices(self) -> list[float]:
        return self.basket_page.get_item_prices()

    @allure.step("Получить конечную общую сумму товаров")
    def get_item_total_prices(self) -> float:
        return self.basket_page.get_items_total_price()


