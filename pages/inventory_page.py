from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class InventoryPage(BasePage):

    PAGE_TITLE = (By.CSS_SELECTOR, ".title")
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def get_title(self):
        return self.get_text(*self.PAGE_TITLE)

    def get_products_count(self):
        return len(self.find_all(*self.INVENTORY_ITEMS))

    def add_product_to_cart(self, product_name):
        product_id = product_name.lower().replace(" ", "-")
        locator = (By.ID, f"add-to-cart-{product_id}")
        self.click(*locator)

    def remove_product_from_cart(self, product_name):
        product_id = product_name.lower().replace(" ", "-")
        locator = (By.ID, f"remove-{product_id}")
        self.click(*locator)

    def get_cart_badge_text(self):
        return self.get_text(*self.CART_BADGE)

    def open_cart(self):
        self.click(*self.CART_LINK)