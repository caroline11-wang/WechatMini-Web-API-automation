# Design Notes: Lantern Login Page Object (Spec-Only)

## Page Object Skeleton (Intent Methods Only)

- Purpose: provide a dedicated Page Object for the Lantern retail login page and a QR login wait gate.
- Location (implementation target): `ui/pageobjects/lantern_login_page.py`.
- Layering: use Action Layer helpers (`ui.actionlayer.buttons`, `ui.actionlayer.inputs`, `ui.actionlayer.waits`).

### Suggested Class Shape
- `LanternLoginPage`
  - `open()`
  - `assert_loaded()`
  - `start_login()` (e.g., click login entry, choose login mode)
  - `wait_for_qr_login()` (detect扫码登录界面, wait for successful login)

### Locator Guidance (to be discovered via Playwright MCP)
- Login page title / branding label (e.g., banner title)
- Login form container or QR login iframe
- QR-code region and扫码登录提示文案
- Post-login landing element for authenticated state

## Space Selection Page Object (Post-Login)

### Suggested Class Shape
- `LanternSpaceSelectionPage`
  - `assert_loaded()`
  - `enter_space(name_or_code)`
  - `list_spaces()` (optional for test diagnostics)

### Locator Guidance (observed)
- Page title: "请选择您要访问的空间"
- Space card title: strong text (e.g., "易智乐", "总部运营")
- Space code text: "代码: EBT" / "代码: HQ"
- Enter button: "进 入" within each space card
- User menu area: "Welcome 138969" (dynamic; use role/label, not hardcoded user text)

## HQ Permission User Management Page

### Suggested Class Shape
- `HqUserManagementPage`
  - `assert_loaded()`
  - `search_user(keyword)`
  - `reset_filters()`
  - `open_new_user()`
  - `click_row_action(action_name, row_keyword=None)`
  - `go_to_page(page_number)` / `next_page()` / `prev_page()`
  - Composition: instantiate `HeaderUserMenu` in `__init__` and expose as `self.header` for header actions

### Locator Guidance (observed)
- Page title: "用户管理"
- Breadcrumb: "权限管理 / 用户管理"
- New user button: "新建用户"
- Search input: textbox with placeholder "请输入企微ID"
- Reset button: "重置"
- Search button: "搜索"
- Results table headers: "企微 ID", "POS Code", "已绑定POS", "操作"
- Row actions: "授权", "绑定", "解绑"
- Pagination: "上一页" (disabled on first page), page numbers, "下一页", page size selector ("10 条/页"), jump-to-page textbox
- User menu area: "Welcome <user>" (dynamic)
- User menu dropdown (observed): "切换空间", menu items "易智乐", "总部运营 (当前)", and "登出"

## HQ User Query Page

### Suggested Class Shape
- `HqUserQueryPage`
  - `assert_loaded()`
  - `select_dealer(name)`
  - `enter_wecom_account(account)`
  - `submit_query()`
  - Composition: instantiate `HeaderUserMenu` in `__init__` and expose as `self.header` for header actions

### Locator Guidance (observed)
- Page title: "用户信息查询"
- Breadcrumb: "权限管理 / 用户查询"
- Dealer combobox: label "经销商 *" with placeholder "请选择经销商"
- WeCom account input: label "企微账号 *" with placeholder "请输入企微账号"
- Query button: "查询" (disabled until required fields set)
  - Dealer dropdown options (observed): "品牌直营", "博乐汇", "乐达高志", "亨通达", "布瑞克", "浩联云凡", "凯奇乐", "乐承", "鑫积慕", "龙粤"
- User menu area: "Welcome <user>" (dynamic)
- User menu dropdown (observed): "切换空间", menu items "易智乐", "总部运营 (当前)", and "登出"

## QR Login Handling
- If QR-code login appears, pause and wait until the authenticated page indicator is visible.
- The wait method should be invoked before any subsequent navigation or assertions.

## Shared Header Component (User Menu)

### Suggested Class Shape
- `HeaderUserMenu`
  - `open_menu()`
  - `assert_menu_open()`
  - `switch_space(name)`
  - `logout()`
  - `get_current_space()`

### Locator Guidance (observed)
- User menu trigger: text "Welcome <user>" with avatar and dropdown icon (dynamic user text)
- Menu title: "切换空间"
- Space menu items: "易智乐", "总部运营 (当前)"
- Logout action: "登出"

### Usage Guidance
- Header component SHOULD be composed into page objects for HQ pages to avoid duplicating locators.
- Space switch action SHOULD return to a space selection or refresh current area before further steps.
