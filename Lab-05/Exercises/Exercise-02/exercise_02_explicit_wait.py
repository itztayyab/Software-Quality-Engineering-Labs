"""Lab 05 - Exercise 2: Explicit Wait with Expected Conditions.

Source: SQE_Lab_05_Waiting_Mechanisms_Basic_Hassan_Raza.pdf, pages 2-3.
Extracted example code; indentation normalized from the PDF.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Chrome()
try:
    driver.get("https://demoqa.com/dynamic-properties")
    wait = WebDriverWait(driver, 15)

    # Wait until the button is visible and enabled.
    btn = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    btn.click()
    print("Button clicked after it became clickable.")

    # Wait until the color-change element is visible.
    elem = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )
    print("Color change element visible:", elem.text)
finally:
    driver.quit()
