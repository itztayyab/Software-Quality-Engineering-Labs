"""Lab 04 - Exercise 3: Prompt Dialog.

Source: SQE_Lab_04_Handling_Alerts_and_Popups_Hassan_Raza.pdf, page 3.
Status: Extracted snippet with minimal standalone setup added.

The PDF's snippet assumes imported Selenium tools and a live driver.
Imports, a new Chrome driver, and try/finally cleanup were added so this
file can run by itself. The supplied dialog interaction code is preserved.

A prompt dialog accepts text. Enter a value using send_keys(), accept the
dialog, and verify the response displayed on the webpage.

The source example enters "Hassan Raza" and prints the response for visual
verification. It contains no automated assertion. The source element ID
"promtButton" is preserved exactly.
"""

# Added standalone setup; the PDF assumes these already exist.
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
try:
    driver.get("https://demoqa.com/alerts")

    driver.find_element(By.ID, "promtButton").click()
    WebDriverWait(driver, 10).until(EC.alert_is_present())

    prompt = driver.switch_to.alert
    print("Prompt message:", prompt.text)

    prompt.send_keys("Hassan Raza")
    prompt.accept()

    result = driver.find_element(By.ID, "promptResult")
    print("Prompt response:", result.text)
finally:
    driver.quit()  # Added standalone cleanup.
