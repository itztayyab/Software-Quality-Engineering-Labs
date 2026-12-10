"""Lab 06 - Exercise 1: Browser Screenshot.

Source: SQE_Lab_06_Taking_Screenshots_Hassan_Raza.pdf, page 2.
Extracted example code; indentation normalized from the PDF.
The original relative screenshot filename is preserved. To save in the supplied
output folder, run this script with Lab-06/Output/screenshots as the current
working directory. Selenium captures the browser viewport in this example.
"""

from selenium import webdriver
import time


driver = webdriver.Chrome()
try:
    driver.get("https://www.wikipedia.org")
    driver.maximize_window()
    time.sleep(2)

    # Save the current browser screenshot to a PNG file.
    driver.save_screenshot("wikipedia_screenshot.png")
    print("Screenshot saved.")

    # Alternative screenshot representations:
    screenshot_b64 = driver.get_screenshot_as_base64()
    screenshot_bytes = driver.get_screenshot_as_png()
    print("Base64 characters:", len(screenshot_b64))
    print("PNG bytes:", len(screenshot_bytes))
finally:
    driver.quit()
