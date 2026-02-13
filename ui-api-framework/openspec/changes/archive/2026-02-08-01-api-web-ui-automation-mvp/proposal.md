---
title: "Proposal: Web UI Automation Framework MVP"
status: "approved"
date: "2026-02-07"
authors:
  - "GitHub Copilot"
reviewers:
  - "[Assign reviewer]"
---

## 1. Scope

### 1.1 In Scope
- Establish a Playwright-based web UI automation framework in Python with layered architecture.
- Provide baseline action helpers, page objects, service/glue patterns, and BDD feature wiring via `pytest-bdd`.
- Share core utilities (config, data, logging, reporting) with API automation.
- Enable Allure reporting with failure artifacts.
- Add a Python API automation scaffold (action layer, services, BDD features, and task CLI) aligned to the shared core.

### 1.2 Out of Scope
- Full CI/CD pipelines and infrastructure provisioning.
- Cross-browser grid scaling beyond local usage.
- Advanced performance/load testing.

## 2. Why
A layered Playwright stack improves maintainability by separating low-level UI actions from business flows and BDD specifications, while sharing core utilities across automation types.

## 3. What Changes
- Add an OpenSpec capability for web UI automation.
- Define requirements and scenarios based on the current skill documentation.
- Provide tasks for scaffolding and validation.
- Add API automation capability specs and scaffold tasks aligned to the API skill.

## 4. Impact
- Specs: `specs/web-ui-automation-test/spec.md`, `specs/api-automation-test/spec.md`
- Changes: `changes/1-web-ui-automation-mvp/*`

## 5. Acceptance Criteria
1. OpenSpec capability and change specs validate in strict mode.
2. Requirements cover layered architecture, Playwright action helpers, POM, BDD binding, reporting, and configuration.
3. Task list provides a minimal, actionable scaffold checklist.
