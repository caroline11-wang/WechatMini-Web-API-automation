---
name: execute-test-and-generate-allure-report
description: Runs API tests, generates Allure report, and serves it locally for viewing.
allowed-tools: Bash(brew:*|python:*|pytest:*|allure:*)
---

# Execute Tests and Generate Allure Report

## Steps

1. Install Allure CLI (Homebrew):

   brew install allure

2. Run the API test and collect Allure results:

   /Users/cncarowa/Documents/github/lantern-ui-automation/.venv/bin/python -m pytest -s api/tests/test_login_status_bdd.py --alluredir=artifacts/allure

3. Generate the HTML Allure report:

   allure generate artifacts/allure -o reports/allure --clean

4. Start a local server to host the report:

   cd /Users/cncarowa/Documents/github/lantern-ui-automation/ui-api-framework/reports/allure && /Users/cncarowa/Documents/github/lantern-ui-automation/.venv/bin/python -m http.server 8001

5. Open the report via MCP server or browser:

   http://localhost:8001/index.html
