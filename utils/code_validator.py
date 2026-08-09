def validate_code(
    code,
    expected_url=None,
    username_locator=None,
    password_locator=None,
    button_locator=None,
):

    bad_patterns = [
        "asyncio",
        "async def",
        "await ",
        "async_api",
        "Playwright.create",
        "newPage(",
        "newContext(",
        "query_selector",
        "sync_playwright().chromium(",
        "#username",
        "#password",
        "#loginbutton",
        "```"
    ]

    # Check forbidden patterns
    for pattern in bad_patterns:
        if pattern in code:
            return False, f"Forbidden pattern: {pattern}"

    # Mandatory Playwright structure
    if "with sync_playwright() as p:" not in code:
        return False, "Missing sync_playwright context"

    if "browser = p.chromium.launch" not in code:
        return False, "Incorrect browser launch"

    if "page = browser.new_page()" not in code:
        return False, "Missing browser.new_page()"

    # URL validation
    if expected_url and expected_url not in code:
        return False, "URL changed"

    # Reject Markdown URLs
    if 'page.goto("[' in code:
        return False, "Markdown URL detected"

    if "](" in code:
        return False, "Markdown URL detected"

    # Required Playwright actions
    required = [
        "page.goto(",
        "page.wait_for_selector(",
        "page.fill(",
        "page.click("
    ]

    for item in required:
        if item not in code:
            return False, f"Missing: {item}"

    # Validate extracted locators
    if username_locator and username_locator not in code:
        return False, "Username locator not used"

    if password_locator and password_locator not in code:
        return False, "Password locator not used"

    if button_locator and button_locator not in code:
        return False, "Button locator not used"

    return True, None