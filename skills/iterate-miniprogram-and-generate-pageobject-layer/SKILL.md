---
name: iterate-miniprogram-and-generate-pageobject-layer
description: Uses WeChat websocket agent (weapp-dev-mcp) to traverse Mini Program pages, capture elements, and generate Page Object Layer code aligned with the Mini Program layered architecture.
allowed-tools: WeChat websocket agent (weapp-dev-mcp), Bash(node:*|npm:*|npx:*|python:*)
---

# Iterate Mini Program Pages and Generate Page Object Layer

## Goal
Use the "WeChat websocket" agent (based on weapp-dev-mcp) to traverse the current Mini Program page and all visible second-level pages, capture elements, and generate Page Object Layer code that follows the Mini Program layered architecture.

## Prerequisites
- The WeChat DevTools is open with the target Mini Program running.
- The websocket agent is connected and has permission to navigate pages.
- The user is logged in and on a stable starting page.

## Layered architecture alignment (Mini Program)
1. **Action layer (low-level interactions)**
   - Wrap weapp-dev-mcp primitives (tap, input, swipe, wait, screenshot) into helpers.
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

## Workflow

### 1) Capture current page elements
1. Use the websocket agent to query the current page node tree / view hierarchy.
2. Record:
   - Page route and title
   - Visible navigation items (tabs, menu entries)
   - Key widgets (forms, lists, buttons, filters)
   - Stable locators (id, text, dataset, component path)

### 2) Traverse all visible second-level pages
1. For each visible second-level entry:
   - Trigger navigation using the websocket agent.
   - Wait for page ready / render complete.
   - Capture a new page node tree snapshot.
   - Record route, title, and key widgets.
2. Return to the previous menu to continue.

### 3) Build Page Object model inventory
For each visited page, create a page object plan:
- Page name (e.g., `UserManagementPage`)
- Stable route (e.g., `/pages/user-management/index`)
- Locators by id/text/test-id/dataset
- Page actions (intent methods)
- Assertions (page-level checks)

### 4) Generate Page Object Layer code
For each page:
1. Create `mini/pageobjects/<page>.page.ts`.
2. Include:
   - Constructor with locators
   - Intent methods (e.g., `open()`, `search()`, `createUser()`)
   - Page assertions (e.g., `assertLoaded()`)
3. Use Action Layer helpers for interaction; do not call raw websocket primitives from services/steps.

#### Example: Page Object for 用户管理

```ts
// mini/pageobjects/user-management.page.ts
import { MiniProgramPage } from "miniprogram-automator";
import { tap } from "../actionlayer/tap";
import { inputText } from "../actionlayer/input";
import { waitForVisible } from "../actionlayer/wait";

export class UserManagementPage {
  constructor(private page: MiniProgramPage) {}

  // locators
  private readonly title = "text=用户管理";
  private readonly searchInput = "input[placeholder='请输入企微ID']";
  private readonly resetButton = "text=重置";
  private readonly searchButton = "text=搜索";
  private readonly newUserButton = "text=新建用户";
  private readonly table = "table";

  async assertLoaded() {
    await waitForVisible(this.page, this.title);
  }

  async searchUser(keyword: string) {
    await inputText(this.page, this.searchInput, keyword);
    await tap(this.page, this.searchButton);
  }

  async resetFilters() {
    await tap(this.page, this.resetButton);
  }

  async openNewUser() {
    await tap(this.page, this.newUserButton);
  }

  async assertTableVisible() {
    await waitForVisible(this.page, this.table);
  }
}
```

### 5) Update Service/Glue layer (if needed)
- Add `mini/services/<flow>.ts` to orchestrate multi-page flows.
- Reuse page objects for cross-page actions.

### 6) Update BDD steps
- Add or update `mini/features/steps/*.ts` to call Service/Page Object methods.
- Every BDD step must log intent and key values using `core/logging`.

## Output Checklist
- Websocket traversal summary (pages visited and elements recorded).
- Page Object files for each page.
- Updated Service/Glue and BDD step definitions as needed.
- All changes aligned with the Mini Program layered design.
