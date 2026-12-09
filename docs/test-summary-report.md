# Test Summary Report

## Summary
Manual exploratory checks were performed on the Tricentis Demo Web Shop across Registration, Login, Search, Product Details, and Shopping Cart.

The detailed execution record is in `manual-testing/test-execution.csv`. Counts should be calculated from the current CSV rather than copied into this document because provisional and investigation statuses may change after retesting.

## Key observations
- Registration validation was observed for required fields, duplicate email, invalid email, password mismatch, and minimum password length.
- Login/logout and common login validation messages were explored.
- Search behaviour was explored across keywords, casing, partial strings, numeric terms, punctuation, spacing, and minimum search length.
- Product details, quantity handling, product tags, breadcrumbs, and browser navigation were explored.
- Shopping cart item display, quantity recalculation, totals, removal, multiple items, refresh/navigation persistence, and logout/login behaviour were explored.

## Items requiring follow-up
1. Confirm expected cart behaviour after logout.
2. Retest negative and zero quantity in the cart with a clean, known cart state.
3. Confirm whether decimal quantity should be rejected and improve expected-message criteria.
4. Confirm search rules for reordered words and whitespace.
5. Revisit login cases where a generic or unexpected message appeared.

## Automation status
The repository contains an automation starter framework. Automated execution results must be generated locally and recorded after running `pytest`. No automated pass count is claimed by this report.

## Automation Execution Summary

| Metric | Result |
|---|---|
| Total automated tests | 3 |
| Passed | 3 |
| Failed | 0 |
| Skipped | 0 |
| Browser | Chromium |
| Framework | Playwright with Python |
| Test runner | Pytest |

### Execution Report
JUnit XML report: `reports/junit-report.xml`


## Conclusion
The manual exercise provides a useful initial functional coverage baseline. The project should be treated as exploratory QA work until requirements are confirmed and open observations are retested.

