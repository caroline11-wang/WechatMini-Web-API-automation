# Mini Program Automation (Change Spec)

## ADDED Requirements

### 1. MVP Layered Architecture
The MVP framework SHALL implement Action, Page Object, Service/Glue, and BDD layers aligned with the mini-program skill principles.

#### Scenario: Layered structure is present
- GIVEN a new MVP framework workspace
- WHEN the structure is created
- THEN the Action, Page Object, Service/Glue, and BDD layers exist

### 2. Action Layer Scope
The MVP Action layer SHALL wrap miniprogram-automator primitives and centralize retries and error handling.

#### Scenario: Action helper wraps tap
- GIVEN a tap operation
- WHEN implemented in Action layer
- THEN it calls miniprogram-automator and applies retries

### 3. BDD Step Logging
All BDD steps SHALL log intent and key values using the shared logger.

#### Scenario: Step logs intent
- GIVEN a step definition
- WHEN executed
- THEN it logs the step intent and inputs

### 4. Reporting Decorator Location
The reporting decorator SHALL be defined in core and referenced from BDD steps only; Action layer MUST NOT add reporting decorators.

#### Scenario: Action layer stays silent
- GIVEN an Action helper
- WHEN invoked
- THEN it does not emit reporting steps

### 5. Python Task CLI Reuse
The MVP SHALL provide a TypeScript helper that calls the Python task CLI using JSON input/output for data setup/cleanup/validation.

#### Scenario: TS calls Python task
- GIVEN a setup request payload
- WHEN the TS helper runs the Python CLI
- THEN it returns JSON output or raises an error

### 6. Concurrency Isolation
The MVP SHALL provide guidance or helpers for data isolation or locks when using shared resources.

#### Scenario: Parallel runs use isolation
- GIVEN parallel executions
- WHEN they share external resources
- THEN each run uses isolated data or lock/lease

### 7. Cucumber TypeScript Execution
The MVP SHALL include a Cucumber TypeScript runner configuration that loads step definitions and hooks.

#### Scenario: Cucumber loads steps
- GIVEN a cucumber-js config
- WHEN the runner starts
- THEN TypeScript step files and hooks are loaded

### 8. DevTools Connection Configuration
The MVP SHALL provide configuration for connecting to WeChat DevTools automation, including host, port, and project path, sourced from environment variables or a .env file.

#### Scenario: Connect to DevTools server
- GIVEN a configured DevTools host, port, and project path
- WHEN the framework initializes the automation client
- THEN it connects to the DevTools server using those values

#### Scenario: Document default DevTools values
- GIVEN the MVP default configuration
- WHEN running locally
- THEN the DevTools values default to:
	- host: 127.0.0.1
	- port: 46208
	- wsEndpoint: ws://127.0.0.1:16562
	- project path: /Users/cncarowa/Documents/github/lantern-retail-sales-ui
	- appId: wx34f9502c66209c38
	- start page: pages/TabList/SA/home/index
