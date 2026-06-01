from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProductPage(BasePage):
    PRODUCT_NAME = (By.CLASS_NAME, "inventory_details_name")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "button[id^='add-to-cart']")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def product_name(self):
        return self.text_of(self.PRODUCT_NAME)

    def add_to_cart(self):
        self.click(self.ADD_TO_CART_BUTTON)

    def cart_count(self):
        return self.text_of(self.CART_BADGE)

    def go_to_cart(self):
        self.click(self.CART_LINK)
