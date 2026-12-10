"""Lab 07 - Exercise 1: Required Field Validation.

Source: SQE_Lab_07_Form_Validation_Hassan_Raza.pdf, page 1.
Extracted from the supplied PDF; only document formatting was removed.
This script prints observations. It does not assert that validation passed.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")

# Attempt to submit without filling required fields
submit_btn = driver.find_element(By.ID, "submit")
submit_btn.click()
time.sleep(1)

# Inspect the first-name field's border color
first_name = driver.find_element(By.ID, "firstName")
border_color = first_name.value_of_css_property("border-color")
print("Border color (should be red):", border_color)

driver.quit()
