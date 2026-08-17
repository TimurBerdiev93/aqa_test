from playwright.sync_api import Page, expect


class CheckoutPage:

    def __init__(self, page: Page):
        self.page = page
        self.first_name_input = page.get_by_placeholder("First Name")
        self.last_name_input = page.get_by_placeholder("Last Name")
        self.postal_code_input = page.get_by_placeholder("Zip/Postal Code")
        self.error_message = page.locator("h3[data-test='error']")
        self.continue_btn = page.locator("[data-test='continue']")
        self.finish_btn = page.locator("[data-test='finish']")
        self.item_total = page.locator(".summary_subtotal_label")
        self.success_message = page.locator("[data-test='complete-header']")
        self.tax = page.locator("[data-test='tax-label']")
        self.total = page.locator("[data-test='total-label']")

    # --- Действия ---
    def start_checkout(self, first_name: str, last_name: str, postal_code: str):
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        self.continue_btn.click()

    def finish(self):
        self.finish_btn.click()

    # --- Методы для получения данных (для тестов) ---
    def get_error_text(self) -> str:
        return self.error_message.inner_text()

    def get_success_text(self) -> str:
        return self.success_message.inner_text()

    def get_item_total(self) -> float:
        total_text = self.item_total.inner_text()
        return float(total_text.split()[-1].replace("$", ""))

    def get_item_total_after_continue(self) -> float:
        # ждем появления элемента
        expect(self.item_total).to_be_visible()
        total_text = self.item_total.inner_text()
        return float(total_text.split()[-1].replace("$", ""))

    def get_tax(self) -> float:
        tax_text = self.tax.inner_text()
        return float(tax_text.split()[-1].replace("$", ""))

    def get_total(self) -> float:
        total_text = self.total.inner_text()
        return float(total_text.split()[-1].replace("$", ""))

