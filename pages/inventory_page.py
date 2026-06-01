from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def title(self):
        return self.text_of(self.TITLE)

    def open_product(self, product_name):
        product_link = (
            By.XPATH,
            "//div[contains(concat(' ', normalize-space(@class), ' '), ' inventory_item_name ') "
            f"and normalize-space()={self._xpath_text(product_name)}]",
        )
        self.click(product_link)

    def go_to_cart(self):
        self.click(self.CART_LINK)

    @staticmethod
    def _xpath_text(value):
        if "'" not in value:
            return f"'{value}'"
        if '"' not in value:
            return f'"{value}"'
        parts = value.split("'")
        return "concat(" + ', \"\'\", '.join(f"'{part}'" for part in parts) + ")"
