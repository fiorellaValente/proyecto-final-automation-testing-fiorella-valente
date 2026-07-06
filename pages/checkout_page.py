from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):

    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def fill_information(self, first_name, last_name, postal_code):
        self.write(*self.FIRST_NAME_INPUT, first_name)
        self.write(*self.LAST_NAME_INPUT, last_name)
        self.write(*self.POSTAL_CODE_INPUT, postal_code)

    def continue_checkout(self):
        self.click(*self.CONTINUE_BUTTON)

    def finish_checkout(self):
        self.click(*self.FINISH_BUTTON)

    def complete_purchase(self, first_name, last_name, postal_code):
        self.fill_information(first_name, last_name, postal_code)
        self.continue_checkout()
        self.finish_checkout()

    def get_complete_message(self):
        return self.get_text(*self.COMPLETE_HEADER)