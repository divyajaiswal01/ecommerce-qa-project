# E-Commerce Web Shop – Manual & Automation Testing

A QA portfolio project demonstrating manual testing and test automation of the [Tricentis Demo Web Shop](https://demowebshop.tricentis.com/).

## Project Overview

This project focuses on validating the functionality of an e-commerce application through manual testing and browser automation.

**Application Under Test:** https://demowebshop.tricentis.com/

**Testing Approach:** Manual Testing + Automation Testing

**Project Status:** In Progress

## Testing Scope

### Manual Testing

The following modules have been explored and tested:

- Registration
- Login and Logout
- Product Search
- Product Details
- Shopping Cart

Manual test scenarios, test cases, execution results, and observations are documented in CSV files.

### Automation Testing

Automation is implemented using:

- Python
- Pytest
- Playwright
- Chromium

Currently automated test cases:

- Homepage loads successfully.
- Search returns matching products.
- Search displays an appropriate result for a non-existing product.

## Automation Execution Results

| Metric | Result |
|---|---:|
| Total automated tests | 3 |
| Passed | 3 |
| Failed | 0 |
| Skipped | 0 |
| Browser | Chromium |

**Execution status:** All 3 automated tests passed.

JUnit XML report: `reports/junit-report.xml`

## Repository Structure

```text
ecommerce-qa-project/
├── README.md
├── requirements.txt
├── .gitignore
├── pytest.ini
├── docs/
│   ├── project-overview.md
│   ├── requirements.md
│   ├── test-plan.md
│   ├── test-summary-report.md
│   └── test-strategy.md
├── manual-testing/
│   ├── test-scenarios.csv
│   ├── test-cases.csv
│   └── test-execution.csv
├── bug-reports/
│   ├── README.md
│   └── observations.csv
├── automation/
│   ├── conftest.py
│   ├── pages/
│   │   └── home_page.py
│   └── tests/
│       ├── test_home_page.py
│       └── test_search.py
├── reports/
│   ├── README.md
│   └── junit-report.xml
└── screenshots/
    └── README.md
```

## Installation and Setup

**Prerequisites:** Python 3.11 or newer.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install Playwright Chromium:

```bash
playwright install chromium
```

## Execute Automated Tests

Run all tests:

```bash
pytest
```

Run a specific test file:

```bash
pytest automation/tests/test_home_page.py -v
pytest automation/tests/test_search.py -v
```

Run tests with a visible browser:

```bash
pytest --headed
```

Generate a JUnit XML report:

```bash
pytest --junitxml=reports/junit-report.xml
```

## Manual Testing Documentation

| File | Description |
|---|---|
| `test-scenarios.csv` | High-level testing scenarios |
| `test-cases.csv` | Detailed test cases |
| `test-execution.csv` | Actual execution observations and results |

Some observations are marked Provisional or Needs Investigation where expected behaviour requires further clarification or retesting.

## Bug Reports and Observations

Potential issues and unusual behaviours are recorded in `bug-reports/observations.csv`.

No confirmed defects are claimed without sufficient reproduction evidence and a validated expected result.

## Important Note

This is an independent QA portfolio project conducted on a publicly available demo application. It is not an official Tricentis testing report.

## Future Improvements

- Expand Playwright automation coverage.
- Implement Page Object Model consistently.
- Add registration and login automation.
- Add negative and boundary-value test scenarios.
- Integrate GitHub Actions for CI execution.
- Capture screenshots for failed tests.

## Author
DIVYA JAISWAL \n
QA Testing Portfolio Project | Python | Pytest | Playwright