# Selenium + Python End-to-End Testing

This project provides a simple local-first setup for end-to-end testing with Selenium and Python. It includes a manual execution workflow, HTML report generation, screenshot capture, and a Jenkins pipeline example.

## Features
- Selenium-based browser automation with Python
- Local execution instructions
- HTML test report generation
- Screenshot capture in the screenshots folder
- Jenkins pipeline example for CI execution

## Prerequisites
- Python 3.8+
- Google Chrome or Chromium installed
- ChromeDriver available in your PATH or configured in the script

## Installation
1. Clone the repository.
2. Install Python dependencies:
   ```bash
   pip install selenium pytest html-testRunner
   ```
3. Verify ChromeDriver is available:
   ```bash
   chromedriver --version
   ```

## Running Tests Locally
Run the test runner directly:

```bash
python run_selenium_tests.py
```

This will:
- launch a browser
- execute the sample Selenium test
- save a screenshot to screenshots/google_homepage.png
- generate an HTML report at reports/pytest_report.html

## Viewing the HTML Report
Open the generated report in a browser:

```bash
start reports/pytest_report.html
```

Open the captured screenshot from the screenshots folder:

```bash
start screenshots/google_homepage.png
```

## Manual Test Execution Flow
1. Open the project folder.
2. Run the test runner with Python.
3. Review the console output.
4. Open the HTML report from the reports folder.

## Jenkins Pipeline
A sample pipeline is available in [Jenkinsfile](Jenkinsfile). It installs dependencies, runs the tests, and publishes the report as an artifact.
