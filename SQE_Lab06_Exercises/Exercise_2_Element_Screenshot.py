
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://www.google.com")

    wait = WebDriverWait(driver, 15)

    # Locate Google logo
    logo = wait.until(
        EC.visibility_of_element_located((By.ID, "hplogo"))
    )

    # Capture element screenshot
    logo.screenshot("google_logo.png")

    print("Google logo screenshot saved successfully.")

finally:
    driver.quit()
