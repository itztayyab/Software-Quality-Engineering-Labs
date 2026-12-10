"""Lab 06 - Exercise 2: Element Screenshot.

Source: SQE_Lab_06_Taking_Screenshots_Hassan_Raza.pdf, pages 2-3.
Extracted example code; indentation normalized from the PDF.
The original Google logo locator is retained. The manual notes that website
markup can change and the locator may need updating. The original relative
screenshot filename is preserved; run from Lab-06/Output/screenshots to save
there.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By


driver = webdriver.Chrome()
try:
    driver.get("https://www.google.com")

    # Locate the logo element. Verify the locator in DevTools
    # if the website changes its HTML.
    logo = driver.find_element(By.ID, "hplogo")
    logo.screenshot("google_logo.png")
    print("Element screenshot saved.")
finally:
    driver.quit()
