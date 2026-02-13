from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError

from core.logging import get_logger

logger = get_logger(__name__)

def select_from_dropdown(
    page: Page,
    trigger: str,
    option_text: str,
    list_container: str = ".ant-select-dropdown .rc-virtual-list-holder",
    max_scrolls: int = 40,
) -> None:
    logger.info("Opening dropdown: %s", trigger)
    trigger_locator = page.locator(trigger)
    select_root = trigger_locator.locator("xpath=ancestor::div[contains(@class,'ant-select')][1]")
    list_id = None
    input_locator = select_root.locator("[aria-controls], [aria-owns]")
    if input_locator.count() > 0:
        list_id = input_locator.first.get_attribute("aria-controls") or input_locator.first.get_attribute("aria-owns")
    trigger_locator.scroll_into_view_if_needed()
    try:
        trigger_locator.click()         #展开下拉框
    except Exception:
        logger.info("Trigger click failed; trying selector/input with force.")
        select_root.locator("input[role='combobox'], .ant-select-selector").first.click(force=True)

    def _click_option(target_option):
        if target_option.count() == 0:
            return False
        target_option.first.evaluate(
            """
            (el) => {
                const holder = el.closest('.rc-virtual-list-holder') || el.closest('.rc-virtual-list');
                if (holder) {
                    const top = el.offsetTop - holder.clientHeight / 2;
                    holder.scrollTop = Math.max(top, 0);
                }
            }
            """
        )
        try:
            target_option.first.wait_for(state="visible", timeout=2000)
            target_option.first.click()
        except Exception:
            target_option.first.evaluate("el => el.click()")
        return True

    def _ensure_selected():
        try:
            select_root.locator(
                ".ant-select-selection-item",
                has_text=option_text,
            ).wait_for(state="visible", timeout=2000)
            return
        except PlaywrightTimeoutError:
            logger.info("Selection text not visible yet; continuing.")
            return

    def _wheel_scroll_until_option() -> bool:
        if not dropdown_panel.is_visible():
            return False
        box = dropdown_panel.bounding_box()
        if not box:
            return False
        for _ in range(max_scrolls):
            page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
            page.mouse.wheel(0, 600)
            page.wait_for_timeout(150)
            refreshed_option = dropdown_panel.get_by_role("option", name=option_text)
            if refreshed_option.count() == 0:
                refreshed_option = dropdown_panel.locator(".ant-select-item-option", has_text=option_text)
            if refreshed_option.count() == 0:
                refreshed_option = dropdown_panel.locator(
                    ".ant-select-item-option-content",
                    has_text=option_text,
                )
            if refreshed_option.count() > 0 and refreshed_option.first.is_visible():
                _click_option(refreshed_option)
                _ensure_selected()
                return True
        return False

    if list_id:
        dropdown_panel = page.locator(f"#{list_id}").locator(
            "xpath=ancestor::div[contains(@class,'ant-select-dropdown')][1]"
        )
    else:
        dropdown_panel = page.locator(".ant-select-dropdown")
    try:
        dropdown_panel.wait_for(state="visible", timeout=2000)
    except PlaywrightTimeoutError:
        logger.info("Dropdown not visible after first click, retrying with force.")
        select_root.locator("input[role='combobox'], .ant-select-selector").first.click(force=True)
        try:
            dropdown_panel.wait_for(state="visible", timeout=2000)
        except PlaywrightTimeoutError:
            logger.info("Dropdown still hidden; trying keyboard open.")
            focus_target = select_root.locator("input, .ant-select-selector").first
            focus_target.focus()
            page.keyboard.press("ArrowDown")
            try:
                dropdown_panel.wait_for(state="visible", timeout=2000)
            except PlaywrightTimeoutError:
                dropdown_panel = page.locator(".ant-select-dropdown:not(.ant-select-dropdown-hidden)")
                dropdown_panel.wait_for(state="visible", timeout=5000)

    visible_dropdown = page.locator(".ant-select-dropdown:not(.ant-select-dropdown-hidden)")
    if visible_dropdown.count() > 0:
        dropdown_panel = visible_dropdown.last

    if dropdown_panel.count() > 0:
        dropdown_panel.wait_for(state="visible", timeout=5000)

    page.wait_for_timeout(3000)
    quick_option = dropdown_panel.locator("div", has_text=option_text)
    if quick_option.count() > 0 and quick_option.first.is_visible():
        quick_option.first.click()
        return

    if dropdown_panel.count() > 0:
        box = dropdown_panel.bounding_box()
        if box:
            for _ in range(max_scrolls):
                quick_option = dropdown_panel.locator("div", has_text=option_text)
                if quick_option.count() > 0 and quick_option.first.is_visible():
                    quick_option.first.click()
                    return
                page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
                page.mouse.wheel(0, 600)
                page.wait_for_timeout(150)
    if _wheel_scroll_until_option():
        return

    open_dropdown = page.locator(".ant-select-dropdown:not(.ant-select-dropdown-hidden)").filter(
        has=page.locator(".ant-select-item-option")
    )
    if open_dropdown.count() > 0:
        dropdown_panel = open_dropdown.last

    try:
        page.locator(".ant-select-item-option").first.wait_for(state="visible", timeout=2000)
    except PlaywrightTimeoutError:
        logger.info("Options not visible yet; continuing with scroll.")

    option = dropdown_panel.get_by_role("option", name=option_text)
    if option.count() == 0:
        option = dropdown_panel.locator(".ant-select-item-option", has_text=option_text)
    if option.count() == 0:
        option = dropdown_panel.locator(
            ".ant-select-item-option-content",
            has_text=option_text,
        )

    # try immediate click if already visible
    if option.count() > 0 and option.first.is_visible():
        _click_option(option)
        _ensure_selected()
        return

    dropdown = dropdown_panel.locator(list_container)
    if dropdown.count() == 0:
        dropdown = dropdown_panel.locator(".rc-virtual-list-holder, .rc-virtual-list, .ant-select-dropdown")
    if dropdown.count() > 1:
        dropdown = dropdown.first
    if dropdown.count() > 0:
        metrics = dropdown.evaluate(
            "el => ({ top: el.scrollTop, height: el.scrollHeight, client: el.clientHeight })"
        )
        if metrics["height"] > metrics["client"]:
            # scroll to bottom by paging until no further movement
            for _ in range(max_scrolls):
                metrics = dropdown.evaluate(
                    "el => ({ top: el.scrollTop, height: el.scrollHeight, client: el.clientHeight })"
                )
                if metrics["top"] + metrics["client"] >= metrics["height"] - 1:
                    break
                dropdown.evaluate("el => { el.scrollTop = el.scrollTop + el.clientHeight; }")
                page.wait_for_timeout(200)
        else:
            # virtual list often ignores scrollTop; use wheel instead
            if _wheel_scroll_until_option():
                return

    #if option.count() > 0 and option.first.is_visible():
    if option.count() > 0 :
        _click_option(option)
        _ensure_selected()
        return

    for _ in range(max_scrolls):
        if option.count() > 0 and option.first.is_visible():
            _click_option(option)
            _ensure_selected()
            return
        if dropdown.count() == 0:
            break
        previous_scroll = dropdown.evaluate("el => el.scrollTop")
        dropdown.evaluate("el => { el.scrollTop = el.scrollTop + el.clientHeight; }")
        page.wait_for_timeout(150)
        current_scroll = dropdown.evaluate("el => el.scrollTop")
        if current_scroll == previous_scroll:
            break

    if _wheel_scroll_until_option():
        return

    # final attempt if option exists but visibility detection failed
    if option.count() > 0:
        _click_option(option)
        _ensure_selected()
        return

    raise ValueError(f"Option not found in dropdown: {option_text}")
