"""Lab 04 - Exercise 1: Simple Alert (accept / dismiss).

Source: SQE_Lab_04_Handling_Alerts_and_Popups_Hassan_Raza.pdf, page 2.
Status: Extracted code. PDF text-extraction indentation was normalized to
match the rendered page; this provenance docstring was added.

Open the DemoQA Alerts page, trigger the simple alert, read its message,
and accept it.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
try:
    driver.get("https://demoqa.com/alerts")

    # Trigger the simple JavaScript alert.
    driver.find_element(By.ID, "alertButton").click()

    # Wait until the alert exists, then switch to it.
    WebDriverWait(driver, 10).until(EC.alert_is_present())
    alert = driver.switch_to.alert

    print("Alert text:", alert.text)
    alert.accept()  # Click OK
    print("Alert accepted.")
finally:
    driver.quit()
