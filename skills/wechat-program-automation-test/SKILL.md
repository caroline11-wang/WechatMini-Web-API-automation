---
name: wechat-program-automation-test
description: Builds a WeChat Mini Program E2E automation framework using miniprogram-automator, TypeScript, Cucumber BDD, and layered design aligned with the web UI automation stack. Supports Python API task CLI reuse via TS subprocess.
allowed-tools: Bash(node:*|npm:*|npx:*|python:*)
---

# WeChat Mini Program E2E (miniprogram-automator + TypeScript + Cucumber)

## Quick start

```bash
npm init -y
npm i -D typescript ts-node @types/node
npm i -D @cucumber/cucumber
npm i miniprogram-automator
```

> Run with: `npx cucumber-js --require-module ts-node/register --require "mini/features/steps/**/*.ts"`

## Layered architecture (same pattern as web UI)

1. **Action layer (low-level interactions)**
   - Wrap miniprogram-automator primitives (tap, input, swipe, wait, screenshot) into helpers.
   - Centralize retries, logging, and error handling.
2. **Page Object layer**
   - Encapsulates locators and page-specific behaviors.
   - Exposes intent-style methods (e.g., `loginPage.login(user, pwd)`).
3. **Service/Glue layer**
   - Implements business flows across multiple pages.
   - Loads data/config and orchestrates page objects.
4. **BDD feature layer**
   - `*.feature` files define scenarios in Given/When/Then.
   - Step definitions bind Gherkin to service/page methods.

## Cross-language reuse (Python API tasks from TS)

When data setup/cleanup is needed, **reuse the existing Python API framework** via a Python task CLI and invoke it from TS as a child process.

- **Pattern**: TS runs Python CLI (JSON in / JSON out).
- **Scope**: data preparation, cleanup, seeding, env validation, fixture preconditions.

### Concurrency & isolation

For **shared external resources** (DBs, shared test accounts, shared datasets), ensure:

- **Data isolation** per test (unique IDs / namespaces / tenant keys), or
- **Locks / leases** around the Python task execution to avoid conflicts.

## Reference structure (shared with UI framework)

```text
project/
├── core/
│   ├── config/
│   ├── data/
│   ├── logging/
│   ├── assertions/
│   └── reporting/
├── mini/
│   ├── actionlayer/
│   │   ├── tap.ts
│   │   ├── input.ts
│   │   └── wait.ts
│   ├── pageobjects/
│   │   ├── login.page.ts
│   │   └── product-list.page.ts
│   ├── services/
│   │   └── login-and-browse.ts
│   ├── tasks/
│   │   └── python-task.ts
│   ├── features/
│   │   ├── login.feature
│   │   └── steps/
│   │       └── login.steps.ts
│   └── tests/
│       └── hooks.ts
├── api/
│   └── ... (Python API automation lives here)
├── cucumber.js
└── tsconfig.json
```

## Sample snippets

### Action layer helper

```ts
// mini/actionlayer/tap.ts
import { MiniProgramPage } from "miniprogram-automator";

export async function tap(page: MiniProgramPage, selector: string) {
  await page.tap(selector);
}
```

### Page Object

```ts
// mini/pageobjects/login.page.ts
import { MiniProgramPage } from "miniprogram-automator";
import { tap } from "../actionlayer/tap";

export class LoginPage {
  constructor(private page: MiniProgramPage) {}

  async login(username: string, password: string) {
    await this.page.setData({ username, password });
    await tap(this.page, "#submit");
  }
}
```

### Service/Glue

```ts
// mini/services/login-and-browse.ts
import { LoginPage } from "../pageobjects/login.page";

export class LoginAndBrowseFlow {
  constructor(private loginPage: LoginPage) {}

  async execute(username: string, password: string) {
    await this.loginPage.login(username, password);
  }
}
```

### Cucumber step

```ts
// mini/features/steps/login.steps.ts
import { Given, When } from "@cucumber/cucumber";
import { LoginAndBrowseFlow } from "../../services/login-and-browse";
import { getLogger } from "../../core/logging/logger";
import { bddStep } from "../../core/reporting/bdd-step";

const logger = getLogger("mini.features.steps.login");

Given("I have a valid mini program account", async function () {
  await bddStep("Given I have a valid mini program account", async () => {
    logger.info("Preparing mini program account");
    this.flow = new LoginAndBrowseFlow(this.loginPage);
  });
});

When("I login", async function () {
  await bddStep("When I login", async () => {
    logger.info("Executing login flow");
    await this.flow.execute(this.user.username, this.user.password);
  });
});
```

### Step logging requirement

- **Every BDD step MUST log** its intent and key values using the shared logger from `core/logging`.

### Reporting principle

- Define a shared decorator in `core` (wrapping the reporting step mechanism) and reference it from the BDD steps layer for traceability.
- Do not add reporting decorators in the action layer to avoid noisy, low-level steps.

### Python task CLI invocation (TS)

```ts
// mini/tasks/python-task.ts
import { spawn } from "node:child_process";

export async function runPythonTask(payload: unknown): Promise<unknown> {
  return new Promise((resolve, reject) => {
    const proc = spawn("python", ["-m", "api.tasks.cli"], {
      stdio: ["pipe", "pipe", "pipe"],
    });

    proc.stdin.write(JSON.stringify(payload));
    proc.stdin.end();

    let output = "";
    let err = "";
    proc.stdout.on("data", (d) => (output += d.toString()));
    proc.stderr.on("data", (d) => (err += d.toString()));

    proc.on("close", (code) => {
      if (code === 0) return resolve(JSON.parse(output || "{}"));
      reject(new Error(err || `Python task failed with code ${code}`));
    });
  });
}
```

## Cucumber config (TypeScript)

```js
// cucumber.js
module.exports = {
  default: {
    requireModule: ["ts-node/register"],
    require: ["mini/features/steps/**/*.ts", "mini/tests/hooks.ts"],
    format: ["progress"],
  },
};
```

## Notes

- Use WeChat DevTools automation connection for `miniprogram-automator`.
- Keep credentials/secrets in `.env` or CI secrets; load via `core/config`.
- Prefer deterministic test data and isolate shared resources when running in parallel.
