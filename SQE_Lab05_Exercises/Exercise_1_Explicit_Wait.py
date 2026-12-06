
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

try:
    driver.get("https://demoqa.com/dynamic-properties")

    # Task 1: Wait for Enable After button
    enable_button = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    enable_button.click()
    print("Enable After button clicked successfully.")

    # Task 2: Wait for Color Change
    color_button = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )

    wait.until(
        lambda d: "text-danger" in color_button.get_attribute("class")
    )

    color_button.click()
    print("Color Change button clicked successfully.")

    # Task 3: Wait for Visible After button
    visible_button = wait.until(
        EC.visibility_of_element_located((By.ID, "visibleAfter"))
    )

    visible_button.click()
    print("Visible After button clicked successfully.")

finally:
    driver.quit()
