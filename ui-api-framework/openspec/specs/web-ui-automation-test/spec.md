# Capability: Web UI Automation Test Framework

## Purpose
Provide a Playwright-based web UI automation stack using a layered Page Object Model, BDD features, and Allure reporting, with shared core utilities aligned to the API automation framework.

## Requirements

### Requirement: Layered Architecture
The framework SHALL implement a four-layer architecture (Action Layer, Page Object Model, Service/Glue, BDD Feature) to isolate low-level interactions from business flows and test scenarios.

#### Scenario: Layer boundaries are enforced
- **GIVEN** a test suite uses action helpers and page objects
- **WHEN** a business flow spans multiple pages
- **THEN** the flow is implemented in the Service/Glue layer without bypassing action or POM abstractions

### Requirement: Playwright Action Layer
The framework SHALL provide reusable action helpers that wrap Playwright `page` primitives and centralize logging, retries, and screenshots on failure.

#### Scenario: Common action helper usage
- **GIVEN** a test needs to click a UI element
- **WHEN** the test uses the action helper instead of calling Playwright directly
- **THEN** the helper performs the click and emits a traceable log entry

### Requirement: Page Object Model
The framework SHALL define page objects that encapsulate locators and expose intent-style methods for user flows.

#### Scenario: Page object encapsulates locators
- **GIVEN** a login screen with multiple fields
- **WHEN** the test performs login
- **THEN** the page object uses stored locators and provides a `login()` method for the workflow

### Requirement: BDD Feature Integration
The framework SHALL use `pytest-bdd` to bind Gherkin steps to service or page methods.

#### Scenario: BDD step binding
- **GIVEN** a feature file with Given/When/Then steps
- **WHEN** the steps run
- **THEN** each step resolves to a Python step definition that delegates to service/page methods

### Requirement: Shared Core Utilities
The framework SHALL share core utilities (config, data loading, logging, assertions, reporting) with the API automation framework.

#### Scenario: Shared config usage
- **GIVEN** both API and UI tests use environment-driven URLs
- **WHEN** the UI test loads configuration
- **THEN** it uses the shared core config module rather than duplicating settings

### Requirement: Reporting with Allure
The framework SHALL emit Allure reports with step-level annotations and failure artifacts.

#### Scenario: Allure report artifacts
- **GIVEN** a UI test fails
- **WHEN** pytest finishes
- **THEN** a screenshot is attached to the Allure report for that failure

### Requirement: Configuration and Secrets
The framework SHALL load URLs, credentials, and feature toggles from environment variables or config files and MUST NOT hardcode secrets.

#### Scenario: Secrets are externalized
- **GIVEN** a test suite needs login credentials
- **WHEN** the test runs in CI
- **THEN** credentials are injected via environment variables or secret stores
