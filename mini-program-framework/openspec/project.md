# Project Context (WeChat Mini Program Automation)

## Purpose
Build a WeChat Mini Program E2E automation framework using miniprogram-automator, TypeScript, and Cucumber BDD. The framework follows the same layered design as the web UI automation stack and reuses the Python API task CLI for data preparation.

## Tech Stack
- Language: TypeScript (Node.js)
- Mini Program Automation: miniprogram-automator
- BDD: Cucumber (cucumber-js)
- Reporting: Shared core BDD step wrapper (aligned with web UI principles)
- Configuration: .env / CI secrets
- Cross-language tasks: Python task CLI (JSON in / JSON out)

## Repository Layout (OpenSpec)
- `specs/`: Current capability spec
- `changes/`: Proposed changes and deltas

## Conventions
- Layered design: Action → Page Object → Service/Glue → BDD
- BDD steps MUST log intent and key values using shared logger
- Reporting decorator MUST live in core; no reporting in action layer
- Reuse Python API task CLI for data setup/cleanup/validation
- Isolate shared resources (unique IDs or locks) for concurrent runs
