# Software Quality Engineering – Lab 04
## Handling Alerts & Pop-ups

### Objective
To understand and implement Selenium WebDriver methods for handling JavaScript alerts, confirmation dialogs, and prompt dialogs.

### Tools & Technologies
- Python
- Selenium WebDriver
- Google Chrome
- DemoQA Website

### Exercises

**Exercise 1 – Simple Alert**
- Opened the DemoQA Alerts page.
- Clicked the Simple Alert button.
- Retrieved the alert message.
- Accepted the alert using `accept()`.

**Exercise 2 – Confirmation Dialog**
- Clicked the Confirm button.
- Retrieved the confirmation message.
- Dismissed the dialog using `dismiss()`.
- Verified the result displayed on the webpage.

**Exercise 3 – Prompt Dialog**
- Clicked the Prompt button.
- Retrieved the prompt message.
- Entered the user's name into the prompt.
- Accepted the prompt.
- Verified the response displayed on the webpage.

### Selenium Concepts Used
- `driver.switch_to.alert`
- `alert.text`
- `alert.accept()`
- `alert.dismiss()`
- `alert.send_keys()`
- `WebDriverWait`
- `EC.alert_is_present()`

### How to Run

```bash
py SQE_Lab04_Exercises/Exercise_1_Handling_Alerts.py
```

### Result
Successfully implemented and tested Simple Alert, Confirmation Dialog, and Prompt Dialog handling using Selenium WebDriver.