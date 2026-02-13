---
title: "Proposal: Update Page Object Layer for Lantern Login"
status: "approved"
date: "2026-02-08"
authors:
  - "GitHub Copilot"
reviewers:
  - "[Assign reviewer]"
---

## 1. Scope

### 1.1 In Scope
- Define OpenSpec changes to generate a Page Object for the Lantern retail login page: `https://lantern.ppd.nexttao.com/retail-mgmt-ui/login`.
- Specify QR-code login handling: detect the扫码登录界面 and wait for manual扫码完成 before proceeding.
- Capture Playwright MCP traversal expectations in spec-level requirements aligned with the layered design and action helpers.

### 1.2 Out of Scope
- Implementing the actual page object Python code under `ui/pageobjects/`.
- Updating BDD steps, services, or tests.
- Runtime configuration, secrets, or CI pipeline updates.

## 2. Why
The current capability spec does not explicitly cover the Lantern retail login page nor the manual扫码登录 wait behavior. This change documents the expected Page Object layer contract and the QR login gating behavior following the existing layered architecture rules.

## 3. What Changes
- Add OpenSpec change entries under the Web UI automation capability.
- Introduce requirements for Lantern login page object structure and QR login wait handling.

## 4. Impact
- Changes: `openspec/changes/02-update-pageobject-layer/*`
- Capability touched: `openspec/specs/web-ui-automation-test/spec.md` (delta spec only in change)

## 5. Acceptance Criteria
1. OpenSpec change spec includes new requirements with at least one scenario per requirement.
2. The change documents Page Object responsibilities for the Lantern login page.
3. The change documents manual扫码登录 wait behavior prior to continuing automation steps.
