
from selenium import webdriver
import time

driver = webdriver.Chrome()

try:
    driver.get("https://www.google.com")

    driver.maximize_window()

    time.sleep(2)

    # Save browser screenshot
    driver.save_screenshot("google_screenshot.png")

    print("Screenshot saved successfully.")

    # Get screenshot as Base64
    screenshot_b64 = driver.get_screenshot_as_base64()

    print("Base64 characters:", len(screenshot_b64))

    # Get screenshot as PNG bytes
    screenshot_bytes = driver.get_screenshot_as_png()

    print("PNG bytes:", len(screenshot_bytes))

finally:
    driver.quit()
