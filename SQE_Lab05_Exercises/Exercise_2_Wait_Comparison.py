
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Implicit Wait Test
driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    driver.implicitly_wait(10)

    start_time = time.perf_counter()

    button = driver.find_element(By.ID, "enableAfter")

    implicit_time = time.perf_counter() - start_time

    print("Implicit Wait:")
    print("Button located:", button.text)
    print("Time taken:", round(implicit_time, 2), "seconds")

finally:
    driver.quit()


# Explicit Wait Test
driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver, 15)

    start_time = time.perf_counter()

    button = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    explicit_time = time.perf_counter() - start_time

    print("\nExplicit Wait:")
    print("Button located and clickable:", button.text)
    print("Time taken:", round(explicit_time, 2), "seconds")

finally:
    driver.quit()
