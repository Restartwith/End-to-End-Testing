import os
import sys
import unittest
from datetime import datetime
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


REPORTS_DIR = Path("reports")
REPORTS_DIR.mkdir(exist_ok=True)


class SampleSeleniumTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        options = webdriver.ChromeOptions()
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        cls.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options,
        )
        cls.driver.implicitly_wait(5)

    @classmethod
    def tearDownClass(cls):
        if hasattr(cls, "driver"):
            cls.driver.quit()

    def test_open_google_homepage(self):
        self.driver.get("https://www.google.com")
        self.assertIn("Google", self.driver.title)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(SampleSeleniumTest)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = REPORTS_DIR / f"selenium_report_{timestamp}.html"

    try:
        import HtmlTestRunner
    except ImportError:
        print("HtmlTestRunner is not installed. Install it with: pip install html-testRunner")
        sys.exit(1)

    with open(report_path, "w", encoding="utf-8") as stream:
        runner = HtmlTestRunner.HTMLTestRunner(
            stream=stream,
            report_title="Selenium Test Report",
            descriptions="Local Selenium execution",
            verbosity=2,
        )
        result = runner.run(suite)

    if result.wasSuccessful():
        print(f"Tests passed. Report saved to {report_path}")
    else:
        print(f"Tests failed. Report saved to {report_path}")
        sys.exit(1)
