# Test Plan

## 1. Scope
Functional testing of registration, login/logout, search, product details, and shopping cart on the Tricentis Demo Web Shop.

## 2. Out of scope
Payment gateway certification, real payment transactions, security penetration testing, load/performance testing, production data validation, and formal accessibility certification.

## 3. Test approach
- Exploratory testing to understand workflows.
- Positive and negative functional tests.
- Boundary value checks for password length and product quantity.
- UI content and navigation checks.
- Regression automation for stable, high-value flows using Pytest + Playwright.

## 4. Test data
Use dedicated test accounts and non-sensitive test data. Never commit real passwords, session cookies, or private user information. Use fresh email addresses for duplicate-registration scenarios.

## 5. Entry criteria
- Demo site is reachable.
- Test browser is available.
- Test account/test data are prepared where required.

## 6. Exit criteria
- Planned manual cases have an execution status and actual result.
- Open observations are documented.
- Automation tests have been run and actual results recorded.
- No unresolved critical issue is silently reported as passed.

## 7. Risks
- Public demo application may be unavailable or changed.
- Test data may persist across sessions.
- UI selectors and expected messages may change.
- No official requirements are available; some expected results remain assumptions.

## 8. Deliverables
Test scenarios, test cases, execution log, observation log, automation source, and test summary report.
