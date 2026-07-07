def validate_code(code, expected_url=None):

    bad_patterns = [
        "asyncio",
        "async def",
        "await ",
        "async_api",
        "Playwright.create",
        "newPage(",
        "newContext(",
        "query_selector",
        "```",
        "page.fill(username_input",
        "page.fill(password_input",
        "page.click(submit_button"
    ]

    for pattern in bad_patterns:
        if pattern in code:
            return False, f"Forbidden pattern: {pattern}"

    if "from playwright.sync_api import sync_playwright" not in code:
        return False, "sync_playwright import missing"

    if expected_url and expected_url not in code:
        return False, "Generated code changed the target URL"

    return True, None