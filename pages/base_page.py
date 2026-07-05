from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def open(self, url):
        self.driver.get(url)

    def wait_for_title(self, title, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.title_contains(title))

    def get_title(self):
        return self.driver.title
