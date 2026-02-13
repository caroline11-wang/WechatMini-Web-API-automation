---
name: execute-miniprogram-automation-and-generate-allurereport
description: Runs mini program automation tests, generates Allure report, and serves it locally for viewing.
allowed-tools: Bash(brew:*|node:*|npm:*|npx:*|allure:*)
---

# Execute Mini Program Automation Tests and Generate Allure Report

## Steps

1. Install Allure CLI (Homebrew):

   brew install allure

2. Install Node dependencies:

   cd /Users/cncarowa/Documents/github/lantern-ui-automation/mini-program-framework
   npm install

   Ensure the Allure CucumberJS reporter is installed (version pinned):

   npm install -D allure-cucumberjs@2.0.0

3. Ensure WeChat DevTools is running and automation server is up (example):

   /Applications/wechatwebdevtools.app/Contents/MacOS/cli auto \
     --project /Users/cncarowa/Documents/github/lantern-retail-sales-ui \
     --auto-port 16562

   Verify the log shows listening on http://127.0.0.1:15436 and AppID wx34f9502c66209c38.

4. Run the mini program smoke test and collect Allure results:

   cd /Users/cncarowa/Documents/github/lantern-ui-automation/mini-program-framework
   npx cucumber-js \
     --require-module ts-node/register \
     --require "mini/features/steps/**/*.ts" \
     --require "mini/tests/hooks.ts" \
     --format "allure-cucumberjs/reporter" \
     --format-options '{"resultsDir":"artifacts/allure"}'

5. Generate the HTML Allure report:

   allure generate artifacts/allure -o reports/allure --clean

6. Start a local server to host the report:

   cd /Users/cncarowa/Documents/github/lantern-ui-automation/mini-program-framework/reports/allure \
     && python -m http.server 8002

7. Open the report in a browser:

   http://localhost:8002/index.html
