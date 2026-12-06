
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://demoqa.com/alerts")

    # Exercise 1: Simple Alert
    driver.find_element(By.ID, "alertButton").click()

    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert

    print("Simple Alert:", alert.text)
    alert.accept()

    print("Simple Alert accepted successfully.")

    # Exercise 2: Confirm Dialog
    driver.find_element(By.ID, "confirmButton").click()

    wait.until(EC.alert_is_present())
    confirm = driver.switch_to.alert

    print("\nConfirm Dialog:", confirm.text)
    confirm.dismiss()

    result = wait.until(
        EC.visibility_of_element_located((By.ID, "confirmResult"))
    )

    print("Confirm Result:", result.text)

    # Exercise 3: Prompt Dialog
    name = input("\nEnter your name: ")

    prompt_button = wait.until(
        EC.presence_of_element_located((By.ID, "promtButton"))
    )

    driver.execute_script(
        "arguments[0].click();",
        prompt_button
    )

    wait.until(EC.alert_is_present())
    prompt = driver.switch_to.alert

    print("\nPrompt Message:", prompt.text)

    prompt.send_keys(name)
    prompt.accept()

    result = wait.until(
        EC.visibility_of_element_located((By.ID, "promptResult"))
    )

    print("Prompt Response:", result.text)

    # Verification
    if name in result.text:
        print("Prompt verification successful!")
    else:
        print("Prompt verification failed!")

finally:
    driver.quit()
