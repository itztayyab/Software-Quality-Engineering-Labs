"""Lab 07 - Exercise 2: Email Format Validation.

Source: SQE_Lab_07_Form_Validation_Hassan_Raza.pdf, page 2.
Extracted from the supplied PDF; indentation was restored from the visible code.
This script prints observations. It does not assert that validation passed.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By


driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")

invalid_emails = [
    "notanemail",
    "missing@",
    "@nodomain.com",
    "user@.com"
]
valid_email = "test@example.com"

email_field = driver.find_element(By.ID, "userEmail")
submit_btn = driver.find_element(By.ID, "submit")

for email in invalid_emails:
    email_field.clear()
    email_field.send_keys(email)
    submit_btn.click()

    # Read the browser's built-in validation message
    validation_msg = email_field.get_attribute("validationMessage")
    print(f"Email: {email} -> Validation: {validation_msg}")

# Enter a valid-format email value
email_field.clear()
email_field.send_keys(valid_email)
print("Valid-format email entered:", email_field.get_attribute("value"))

driver.quit()
