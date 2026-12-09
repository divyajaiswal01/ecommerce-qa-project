# Test Strategy

## Test levels
- System-level functional testing through the browser.
- UI workflow testing for core customer journeys.
- Browser automation regression checks for selected stable flows.

## Test design techniques used
- Equivalence partitioning: valid/invalid email, numeric/non-numeric quantity.
- Boundary value analysis: password lengths around the observed minimum; quantity values such as zero and negative values.
- Negative testing: invalid login, empty fields, malformed email, invalid quantity.
- Exploratory testing: search variations, product navigation, cart persistence.

## Status definitions
- **PASS:** observed result matches the stated expected result.
- **FAIL:** observed result clearly violates a confirmed expected result.
- **PROVISIONAL:** behaviour appears consistent with an assumption but needs requirement confirmation.
- **NEEDS INVESTIGATION:** observation is ambiguous, surprising, or cannot be judged without clarification.
- **NOT RUN:** no execution evidence available.

## Evidence
Capture screenshots for failures and important successful flows. Include test ID, browser, date/time, and a sanitized description. Do not include passwords or personal information.
