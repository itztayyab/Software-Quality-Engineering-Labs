"""Lab 05 - Exercise 1: Implicit Wait.

Source: SQE_Lab_05_Waiting_Mechanisms_Basic_Hassan_Raza.pdf, page 2.
Extracted example code; indentation normalized from the PDF.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By


driver = webdriver.Chrome()
try:
    # Apply a 10-second implicit wait globally.
    driver.implicitly_wait(10)

    driver.get("https://demoqa.com/dynamic-properties")

    # This button becomes available after a delay.
    btn = driver.find_element(By.ID, "enableAfter")
    print("Button text:", btn.text)
finally:
    driver.quit()
