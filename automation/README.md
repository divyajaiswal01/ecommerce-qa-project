# Automation

Python + Pytest + Playwright starter framework.

## Install
From repository root:

```bash
pip install -r requirements.txt
playwright install chromium
```

## Run
```bash
pytest
pytest automation/tests/test_search.py -v
pytest --headed
```

The suite is intentionally small and uses user-visible behaviour. Inspect selectors if the public demo site changes. Add page objects and tests incrementally; do not automate unstable or ambiguous behaviour until expected results are agreed.
