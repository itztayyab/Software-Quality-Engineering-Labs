"""Lab 04 - Exercise 2: Confirm Dialog.

Source: SQE_Lab_04_Handling_Alerts_and_Popups_Hassan_Raza.pdf, pages 2-3.
Status: Extracted snippet with minimal standalone setup added.

The PDF's code starts with the WebDriverWait/EC imports and assumes that
webdriver, By, and a live driver already exist. Their imports, a new Chrome
driver, and a try/finally cleanup were added so this file can run by itself.
The supplied dialog interaction code is preserved.

A confirmation dialog provides OK and Cancel. Use accept() for OK or
dismiss() for Cancel. This example dismisses it and reads the page response.
"""

# Added standalone setup; the PDF assumes these already exist.
from selenium import webdriver
from selenium.webdriver.common.by import By

# Imports provided in the source example.
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()  # Added standalone setup.
try:
    driver.get("https://demoqa.com/alerts")

    driver.find_element(By.ID, "confirmButton").click()
    WebDriverWait(driver, 10).until(EC.alert_is_present())

    confirm = driver.switch_to.alert
    print("Confirm text:", confirm.text)

    confirm.dismiss()  # Click Cancel
    result = driver.find_element(By.ID, "confirmResult")
    print("Page result:", result.text)
finally:
    driver.quit()  # Added standalone cleanup.
