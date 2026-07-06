from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config.settings import DEFAULT_TIMEOUT


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    def open(self, url):
        self.driver.get(url)

    def find(self, by, locator):
        return WebDriverWait(
            self.driver,
            DEFAULT_TIMEOUT
        ).until(
            EC.presence_of_element_located((by, locator))
        )

    def click(self, by, locator):
        self.find(by, locator).click()

    def write(self, by, locator, text):
        element = self.find(by, locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, by, locator):
        return self.find(by, locator).text

    def is_visible(self, by, locator):
        try:
            self.find(by, locator)
            return True
        except:
            return False
        
    def find_all(self, by, locator):
        return self.driver.find_elements(by, locator)