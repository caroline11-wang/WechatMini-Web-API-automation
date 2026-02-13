# Capability: API Automation Test Framework

## Purpose
Provide a Python API automation stack using layered actions, BDD features, and Allure reporting, with shared core utilities aligned to the UI automation framework.

## Requirements

### Requirement: Layered Architecture
The framework SHALL implement a three-layer architecture (Action Layer, Service/Glue, BDD Feature) to isolate low-level HTTP interactions from business flows and test scenarios.

#### Scenario: Layer boundaries are enforced
- **GIVEN** a test suite uses action helpers and services
- **WHEN** a business flow spans multiple API calls
- **THEN** the flow is implemented in the Service/Glue layer without bypassing action abstractions

### Requirement: HTTP Action Layer
The framework SHALL provide reusable action helpers that wrap HTTP methods (`get`, `post`, `put`, `delete`, `patch`) and centralize retries, auth headers, timeouts, and error handling.

#### Scenario: Common action helper usage
- **GIVEN** a test needs to submit a POST request
- **WHEN** the test uses the action helper instead of calling the HTTP client directly
- **THEN** the helper performs the request and emits a traceable log entry

### Requirement: Service/Glue Layer
The framework SHALL define service classes that compose multiple action calls into business flows and handle test data/config loading.

#### Scenario: Service composes API calls
- **GIVEN** a flow that creates and verifies an order
- **WHEN** the service executes the flow
- **THEN** it calls multiple action helpers in a single business operation

### Requirement: BDD Feature Integration
The framework SHALL use `pytest-bdd` to bind Gherkin steps to service methods.

#### Scenario: BDD step binding
- **GIVEN** a feature file with Given/When/Then steps
- **WHEN** the steps run
- **THEN** each step resolves to a Python step definition that delegates to service methods

### Requirement: Shared Core Utilities
The framework SHALL share core utilities (config, data loading, logging, assertions, reporting) with the UI automation framework.

#### Scenario: Shared config usage
- **GIVEN** both API and UI tests use environment-driven URLs
- **WHEN** the API test loads configuration
- **THEN** it uses the shared core config module rather than duplicating settings

### Requirement: Reporting with Allure
The framework SHALL emit Allure reports with step-level annotations and attach request/response payloads on failure when possible.

#### Scenario: Allure report artifacts
- **GIVEN** an API test fails
- **WHEN** pytest finishes
- **THEN** the request and response payloads are attached to the Allure report for that failure

### Requirement: Configuration and Secrets
The framework SHALL load URLs, credentials, and feature toggles from environment variables or config files and MUST NOT hardcode secrets.

#### Scenario: Secrets are externalized
- **GIVEN** a test suite needs API credentials
- **WHEN** the test runs in CI
- **THEN** credentials are injected via environment variables or secret stores

### Requirement: Task CLI for Data Preparation
The framework SHOULD provide a Python task CLI (JSON in/JSON out) for data setup, cleanup, and environment validation.

#### Scenario: Task CLI usage
- **GIVEN** a test requires seeded data
- **WHEN** a CLI task is invoked with a JSON payload
- **THEN** the task returns JSON output for downstream automation
