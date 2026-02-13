---
name: iterate-webpages-and-generate-pageobject-layer
description: Uses Playwright MCP to traverse UI pages, capture elements, and generate Page Object Layer code following the layered design principles.
allowed-tools: Playwright MCP, Bash(playwright-cli:*|python:*|node:*)
---

# Iterate Webpages and Generate Page Object Layer

## Goal
Use MCP Playwright to traverse the current page and all visible second‑level pages, then generate Page Object Layer code that follows the layered design in the web UI automation skill.

## Prerequisites
- User has logged in and granted permission to navigate pages.
- The target site is open in Playwright MCP.

## Workflow

### 1) Capture current page elements
1. Use MCP snapshot to capture the accessibility tree.
2. Record:
   - Page URL and title
   - Navigation menu items (links, menu items)
   - Key widgets (forms, tables, buttons, filters)
   - Unique locators and visible labels

### 2) Traverse all visible second‑level pages
1. For each visible second‑level menu item:
   - Click the menu link via MCP.
   - Wait for page load.
   - Take a new MCP snapshot.
   - Record URL, title, and key widgets.
2. Return to the previous menu to continue.

### 3) Build Page Object model inventory
For each visited page, create a page object plan:
- Page name (e.g., `UserManagementPage`)
- Stable URL path
- Locators by role/label/test-id
- Page actions (intent methods)
- Assertions (page‑level checks)

### 4) Generate Page Object Layer code
For each page:
1. Create `ui/pageobjects/<page>_page.py`.
2. Include:
   - Constructor with locators
   - Intent methods (e.g., `open()`, `search()`, `create_user()`)
   - Page assertions (e.g., `assert_loaded()`)
3. Use Action Layer helpers for interaction; no direct `page.locator` calls in service/steps.

#### Example: Page Object for 权限管理 → 用户管理

```python
# ui/pageobjects/user_management_page.py
from playwright.sync_api import Page, expect

from ui.actionlayer import buttons, inputs, waits


class UserManagementPage:
   def __init__(self, page: Page):
      self.page = page

      # locators (member variables)
      self._title = "text=用户管理"
      self._search_input = "input[placeholder='请输入企微ID']"
      self._reset_btn = "button:has-text('重置')"
      self._search_btn = "button:has-text('搜索')"
      self._new_user_btn = "button:has-text('新建用户')"
      self._table = "table"

   # page actions (methods)
   def assert_loaded(self) -> None:
      waits.wait_for_visible(self.page, self._title)
      expect(self.page.locator(self._title)).to_be_visible()

   def search_user(self, keyword: str) -> None:
      inputs.fill(self.page, self._search_input, keyword)
      buttons.click(self.page, self._search_btn)

   def reset_filters(self) -> None:
      buttons.click(self.page, self._reset_btn)

   def open_new_user(self) -> None:
      buttons.click(self.page, self._new_user_btn)

   def assert_table_visible(self) -> None:
      waits.wait_for_visible(self.page, self._table)
      expect(self.page.locator(self._table)).to_be_visible()
```

### 5) Update Service/Glue layer (if needed)
- Add `ui/services/<flow>.py` to orchestrate multi‑page flows.
- Expose the service in `ui/services/__init__.py`.

### 6) Update BDD steps
- Add or update `ui/features/steps/*.py` to call Service/Page Object methods.
- Ensure **every step logs** intent and key values using `core.logging`.

## Output Checklist
- MCP traversal summary (pages visited and elements recorded).
- Page Object files for each page.
- Updated Service/Glue and BDD step definitions as needed.
- All changes aligned with the layered design in web UI automation skill.

