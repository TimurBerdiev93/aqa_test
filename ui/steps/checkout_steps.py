import allure
from playwright.sync_api import Page
from ui.pages.checkout_page import CheckoutPage


class CheckoutSteps:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.checkout_page = CheckoutPage(page)

    # --- Действия ---
    @allure.step("Ввод данных")
    def checkout_input_info(self, first_name: str, last_name: str, postal_code: str):
        self.checkout_page.start_checkout(first_name, last_name, postal_code)
        return self

    @allure.step("Финиш")
    def checkout_finish(self):
        self.checkout_page.finish()
        return self

    # --- Методы для получения данных (для тестов) ---

    @allure.step("Получение текста с ошибкой")
    def get_error_text(self) -> str:
        return self.checkout_page.get_error_text()

    @allure.step("Получение текста с success")
    def get_success_text(self) -> str:
        return self.checkout_page.get_success_text()

    @allure.step("Получение общей суммы")
    def get_item_total_after_continue(self) -> float:
        return self.checkout_page.get_item_total_after_continue()

    @allure.step("Получение tax")
    def get_tax(self) -> float:
        return self.checkout_page.get_tax()

    @allure.step("Получение финальной суммы с учетом tax")
    def get_total(self) -> float:
        return self.checkout_page.get_total()



