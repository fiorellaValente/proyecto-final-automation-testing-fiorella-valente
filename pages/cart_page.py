from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):

    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")

    def get_items_count(self):
        return len(self.find_all(*self.CART_ITEMS))

    def get_item_names(self):
        items = self.find_all(*self.ITEM_NAMES)
        return [item.text for item in items]

    def is_product_in_cart(self, product_name):
        return product_name in self.get_item_names()

    def click_checkout(self):
        self.click(*self.CHECKOUT_BUTTON)

    def continue_shopping(self):
        self.click(*self.CONTINUE_SHOPPING_BUTTON)