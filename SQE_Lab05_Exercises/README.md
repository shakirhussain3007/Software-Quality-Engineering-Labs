# Software Quality Engineering – Lab 05
## Waiting Mechanisms (Basic)

### Objective
To understand and implement Implicit Wait and Explicit Wait in Selenium WebDriver for handling dynamic web elements.

### Tools & Technologies
- Python
- Selenium WebDriver
- Google Chrome
- DemoQA Website

### Exercises

**Exercise 1 – Explicit Wait**
- Opened the DemoQA Dynamic Properties page.
- Waited until the Enable After button became clickable.
- Waited for the Color Change button's text color to change.
- Waited until the Visible After button became visible.
- Successfully interacted with all three buttons.

**Exercise 2 – Implicit Wait vs Explicit Wait**
- Implemented a 10-second Implicit Wait.
- Implemented a 15-second Explicit Wait.
- Measured the time taken to locate and interact with a dynamic button.
- Compared the observed execution times.

### Execution Results

| Wait Type | Time Taken |
|---|---:|
| Implicit Wait | 0.01 seconds |
| Explicit Wait | 5.17 seconds |

### Selenium Concepts Used
- `driver.implicitly_wait()`
- `WebDriverWait`
- `EC.element_to_be_clickable()`
- `EC.visibility_of_element_located()`
- `find_element()`
- `time.perf_counter()`

### How to Run

**Exercise 1:**
```bash
py SQE_Lab05_Exercises/Exercise_1_Explicit_Wait.py
```

**Exercise 2:**
```bash
py SQE_Lab05_Exercises/Exercise_2_Wait_Comparison.py
```

### Conclusion
Implicit Wait waits for an element to become present in the DOM, while Explicit Wait waits for a specific condition.

In this experiment, Implicit Wait located the button immediately, whereas Explicit Wait took approximately 5.17 seconds because it waited until the button became clickable.

Explicit Wait provides more precise control when working with dynamic web elements.