from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def title(self):
        return self.text_of(self.TITLE)

    def has_product(self, product_name):
        product = (
            By.XPATH,
            "//div[contains(concat(' ', normalize-space(@class), ' '), ' inventory_item_name ') "
            f"and normalize-space()={self._xpath_text(product_name)}]",
        )
        return self.is_visible(product)

    def go_to_checkout(self):
        self.click(self.CHECKOUT_BUTTON)

    @staticmethod
    def _xpath_text(value):
        if "'" not in value:
            return f"'{value}'"
        if '"' not in value:
            return f'"{value}"'
        parts = value.split("'")
        return "concat(" + ', \"\'\", '.join(f"'{part}'" for part in parts) + ")"
