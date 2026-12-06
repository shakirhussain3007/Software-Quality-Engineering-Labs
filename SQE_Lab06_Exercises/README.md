# Lab 06 – Taking Screenshots

## Objective
The objective of this lab is to learn how to capture screenshots using Selenium WebDriver. We also learn how to capture screenshots of specific web elements and automatically save screenshots when a test fails.

## Tools & Technologies
- Python
- Selenium WebDriver
- Google Chrome
- VS Code

## Exercises

### Exercise 1: Browser Screenshot
- Opened Google Chrome using Selenium WebDriver.
- Navigated to Google.
- Maximized the browser window.
- Captured a full-page browser window screenshot.
- Retrieved the screenshot in Base64 and PNG byte formats.

**Output:** `google_screenshot.png`

### Exercise 2: Element Screenshot
- Opened Google using Selenium.
- Located the Google logo using its element ID.
- Captured a screenshot of only the logo instead of the entire browser window.

**Output:** `google_logo.png`

### Exercise 3: Screenshot on Test Failure
- Created a test using Python's `unittest` framework.
- Opened Google and checked its page title.
- Used `tearDown()` to check whether the test failed.
- Automatically saved a screenshot with a timestamp when a test failed.

**Output:** `failure_screenshot_YYYYMMDD_HHMMSS.png`

## Lab Tasks

1. Navigated to different websites and captured screenshots.
2. Captured a screenshot of a specific website header section.
3. Created an automated test that saves a timestamped screenshot whenever a test fails.

## Important Selenium Methods

| Method | Purpose |
|---|---|
| `save_screenshot()` | Captures the browser screenshot |
| `get_screenshot_as_base64()` | Returns screenshot as Base64 |
| `get_screenshot_as_png()` | Returns screenshot as PNG bytes |
| `element.screenshot()` | Captures a specific web element |

## How to Run

Run the Python files from the project root directory:

```bash
py .\SQE_Lab06_Exercises\Exercise_1_Browser_Screenshot.py
```

```bash
py .\SQE_Lab06_Exercises\Exercise_2_Element_Screenshot.py
```

```bash
py .\SQE_Lab06_Exercises\Exercise_3_Screenshot_On_Failure.py
```

## Conclusion
In this lab, I learned how to capture full browser screenshots, take screenshots of individual web elements, and automatically save screenshots when automated tests fail. These techniques are useful for debugging and maintaining software quality.