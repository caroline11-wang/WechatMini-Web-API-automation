## ADDED Requirements

### Requirement: Lantern Login Page Object
The framework SHALL provide a Page Object for the Lantern retail login page at `https://lantern.ppd.nexttao.com/retail-mgmt-ui/login` that encapsulates stable locators and intent-style methods using Action Layer helpers.

#### Scenario: Page object encapsulates Lantern login locators and actions
- **GIVEN** the Lantern login page is opened
- **WHEN** the test initializes the login page object
- **THEN** the object exposes locators for the branding/title, login entry, QR login panel/iframe, and intent methods such as `open()`, `assert_loaded()`, and `start_login()` without direct Playwright calls outside the Page Object

### Requirement: QR-Code Login Wait Handling
The framework SHALL detect a扫码登录界面 and MUST pause for manual扫码完成 before continuing any post-login actions.

#### Scenario: Manual QR login gate
- **GIVEN** the login flow lands on the QR-code login screen
- **WHEN** the automation detects the扫码登录界面
- **THEN** it waits for the user to finish扫码登录 and confirms the next authenticated page is visible before continuing

### Requirement: Space Selection Page Object
The framework SHALL provide a Page Object for the post-login space selection screen to choose a workspace after QR login.

#### Scenario: Space selection locators and actions are encapsulated
- **GIVEN** the authenticated session redirects to the space selection screen
- **WHEN** the test initializes the space selection page object
- **THEN** the object exposes locators for the title "请选择您要访问的空间", space cards (name + code), and the "进 入" action, with intent methods such as `assert_loaded()` and `enter_space(name_or_code)`

### Requirement: HQ Permission User Management Page Object
The framework SHALL provide a Page Object for the HQ permission user management page at `/retail-mgmt-ui/HQ/permission/users` that encapsulates user search, table actions, and pagination.

#### Scenario: User management page locators and actions are encapsulated
- **GIVEN** the user navigates to the HQ 权限管理 → 用户管理 page
- **WHEN** the test initializes the user management page object
- **THEN** the object exposes locators for the breadcrumb/title, "新建用户" button, search input (placeholder: "请输入企微ID"), "重置" and "搜索" buttons, results table, row-level "授权/绑定/解绑" actions, and pagination controls, with intent methods such as `assert_loaded()`, `search_user(keyword)`, `reset_filters()`, `open_new_user()`, and `click_row_action(action_name)`

### Requirement: HQ User Query Page Object
The framework SHALL provide a Page Object for the HQ user query page at `/retail-mgmt-ui/HQ/user-query` that encapsulates dealer selection and account query.

#### Scenario: User query page locators and actions are encapsulated
- **GIVEN** the user navigates to the HQ 权限管理 → 用户查询 page
- **WHEN** the test initializes the user query page object
- **THEN** the object exposes locators for the breadcrumb/title, dealer combobox ("请选择经销商"), 企微账号 input (placeholder: "请输入企微账号"), and "查询" button, with intent methods such as `assert_loaded()`, `select_dealer(name)`, `enter_wecom_account(account)`, and `submit_query()`

### Requirement: Service/Glue Layer for Lantern HQ Flows
The framework SHALL provide Service/Glue classes that orchestrate Lantern login, space selection, and HQ user flows using Page Objects only.

#### Scenario: Login + space selection flow is orchestrated in Service layer
- **GIVEN** the Lantern login and space selection page objects
- **WHEN** a test needs to enter HQ space
- **THEN** a service method (e.g., `login_and_enter_hq()`) performs `open()`, `start_login()`, `wait_for_qr_login()`, and `enter_space("总部运营")` without direct Playwright calls

#### Scenario: HQ user query flow is orchestrated in Service layer
- **GIVEN** the HQ user query page object
- **WHEN** a test needs to query by dealer and 企微账号
- **THEN** a service method (e.g., `query_user(dealer, account)`) calls `select_dealer()`, `enter_wecom_account()`, and `submit_query()`

### Requirement: BDD Steps for Lantern HQ Flows
The framework SHALL provide pytest-bdd step definitions that delegate to Service/Glue methods and log intent with `core.logging`.

#### Scenario: BDD steps call Service methods and log intent
- **GIVEN** a feature scenario for Lantern HQ user query
- **WHEN** steps execute
- **THEN** each step logs intent and calls the Service/Glue layer without direct Page Object or Playwright calls
