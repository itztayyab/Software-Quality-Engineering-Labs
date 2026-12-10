"""Lab 06 - Exercise 3: Screenshot on Test Failure.

Source: SQE_Lab_06_Taking_Screenshots_Hassan_Raza.pdf, page 3.
Extracted example code; indentation normalized from the PDF.
This source example saves a screenshot only when its title assertion fails.
It does not deliberately fail. The original relative screenshot filename is
preserved; run from Lab-06/Output/screenshots to save there.
"""

import unittest
from selenium import webdriver


class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()

    def test_page_title(self):
        try:
            self.driver.get("https://www.google.com")
            assert "Google" in self.driver.title
        except AssertionError:
            self.driver.save_screenshot("failure_screenshot.png")
            raise

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()
