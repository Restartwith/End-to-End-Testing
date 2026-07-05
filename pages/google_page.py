from selenium.webdriver.common.by import By
from .base_page import BasePage


class GooglePage(BasePage):
    SEARCH_BOX = (By.NAME, "q")

    def open_google(self):
        self.open("https://www.google.com")

    def search(self, query):
        self.driver.find_element(*self.SEARCH_BOX).send_keys(query)
        self.driver.find_element(*self.SEARCH_BOX).submit()
