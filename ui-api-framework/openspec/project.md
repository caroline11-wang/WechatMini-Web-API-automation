# Project Context (Web UI + API Automation)

## Purpose
Build a Python automation framework covering both web UI (Playwright) and API testing (requests) using a layered architecture. The framework targets maintainable tests with reusable components, shared core utilities, and consistent reporting.

## Tech Stack
- Language: Python 3.10+
- UI Automation: Playwright
- API Automation: requests
- BDD: pytest-bdd (Cucumber syntax)
- Reporting: Allure
- Configuration: .env / YAML / JSON

## Repository Layout (OpenSpec)
- `specs/`: Current capability spec
- `changes/`: Proposed changes and deltas

## Conventions
- Use layered design: Action → POM → Service/Glue → BDD (UI) and Action → Service/Glue → BDD (API)
- Reuse shared core utilities across UI and API frameworks
- Keep secrets in environment variables or CI secret stores
- Keep tests deterministic and data-driven

## Testing Strategy
- Tag scenarios with markers (`@smoke`, `@regression`, `@api`, `@ui`)
- Run selective suites via `pytest -m` filters
- Capture UI screenshots on failure and attach to Allure
- Attach API request/response payloads on failure when possible
