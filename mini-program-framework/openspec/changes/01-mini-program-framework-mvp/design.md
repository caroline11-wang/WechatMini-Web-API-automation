# Design Notes: Mini Program Framework MVP (Spec-Only)

## Layered Architecture

- **Action Layer**: Wrap miniprogram-automator primitives (tap, input, swipe, wait, screenshot). Centralize retries and error handling.
- **Page Object Layer**: Encapsulate selectors and page-level behaviors.
- **Service/Glue Layer**: Orchestrate flows across pages and manage test data.
- **BDD Layer**: Bind Gherkin steps to services; log intent in every step.

## Reporting & Logging

- Use a shared core reporting wrapper (e.g., `core/reporting/bdd-step`) in BDD steps.
- Avoid reporting decorators in Action layer to prevent noisy reports.
- Each BDD step logs intent and key parameters via shared logger.

## Cross-Language Reuse

- Provide a TypeScript helper to call the Python task CLI with JSON input/output.
- Use for setup/cleanup/validation tasks; return JSON or error.

## Concurrency & Isolation

- Use unique test IDs or locks for shared resources to avoid cross-test interference.
- Prefer deterministic test data and explicit cleanup.

## Cucumber Execution

- Use `cucumber-js` with TypeScript support (`ts-node/register`).
- Load step definitions and hooks from `mini/features/steps/**/*.ts` and `mini/tests/hooks.ts`.

## DevTools Connection Config

- Provide config values for DevTools host, port, and project path.
- Load from environment variables or a `.env` file for local defaults.

### Default values (current environment)
- host: 127.0.0.1
- port: 46208
- wsEndpoint: ws://127.0.0.1:16562
- project path: /Users/cncarowa/Documents/github/lantern-retail-sales-ui
- appId: wx34f9502c66209c38
- start page: pages/TabList/SA/home/index
