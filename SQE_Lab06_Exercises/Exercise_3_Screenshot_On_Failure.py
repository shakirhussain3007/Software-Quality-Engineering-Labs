
import unittest
from selenium import webdriver
from datetime import datetime

class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()

    def test_page_title(self):
        self.driver.get("https://www.google.com")

        assert "Google" in self.driver.title

        print("Page title test passed.")

    def tearDown(self):
        result = self.defaultTestResult()

        if self._outcome.result:
            result = self._outcome.result

        test_failed = any(
            test is self
            for test, error in result.failures + result.errors
        )

        if test_failed:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            filename = f"failure_screenshot_{timestamp}.png"

            self.driver.save_screenshot(filename)

            print("Failure screenshot saved:", filename)

        self.driver.quit()


if __name__ == "__main__":
    unittest.main()
