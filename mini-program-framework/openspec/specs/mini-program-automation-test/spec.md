# Mini Program Automation (Capability Spec)

## Requirements

### 1. Layered Framework Architecture
The framework SHALL implement a layered architecture with Action, Page Object, Service/Glue, and BDD layers.

#### Scenario: Organize test code by layer
- GIVEN a new mini program feature
- WHEN adding automation support
- THEN the implementation uses Action, Page Object, Service/Glue, and BDD layers

### 2. Action Layer Responsibilities
The Action layer SHALL wrap miniprogram-automator primitives (tap, input, swipe, wait, screenshot) and centralize retries and error handling.

#### Scenario: Encapsulate low-level actions
- GIVEN a UI interaction (tap)
- WHEN implementing the action helper
- THEN it calls the miniprogram-automator API and applies retries

### 3. BDD Step Logging
Every BDD step SHALL log its intent and key values using the shared logger.

#### Scenario: Log step intent
- GIVEN a step definition
- WHEN it executes
- THEN it logs the step purpose and key input values

### 4. Reporting Decorator Location
The reporting decorator SHALL be defined in core and referenced only from BDD steps; the Action layer MUST NOT add reporting decorators.

#### Scenario: Avoid noisy action steps
- GIVEN an Action helper
- WHEN it is called
- THEN it does not emit reporting steps

### 5. Python Task CLI Reuse
The framework SHALL provide a TypeScript helper that invokes the existing Python task CLI using JSON input/output for data setup and cleanup.

#### Scenario: Run data preparation via Python CLI
- GIVEN a data preparation request
- WHEN the TS helper runs the Python CLI
- THEN it returns JSON output or surfaces an error

### 6. Concurrency Isolation
For shared external resources, the framework SHALL use unique identifiers or locks to avoid cross-test conflicts.

#### Scenario: Parallel runs avoid conflicts
- GIVEN two test runs in parallel
- WHEN they use shared accounts or datasets
- THEN each run uses isolated data or a lock/lease

### 7. Cucumber TypeScript Execution
The framework SHALL provide a TypeScript Cucumber configuration that loads step definitions and hooks.

#### Scenario: Execute BDD steps
- GIVEN cucumber-js configuration
- WHEN the runner starts
- THEN it loads TypeScript step files and hooks

### 8. DevTools Connection Configuration
The framework SHALL provide configuration for connecting to WeChat DevTools automation, including host, port, and project path, sourced from environment variables or a .env file.

#### Scenario: Connect to DevTools server
- GIVEN a configured DevTools host, port, and project path
- WHEN the framework initializes the automation client
- THEN it connects to the DevTools server using those values
