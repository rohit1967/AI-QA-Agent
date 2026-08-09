def build_prompt(
    url,
    username_locator,
    password_locator,
    button_locator,
    elements
):

    return f"""
Generate ONLY executable Playwright Python code.

TARGET URL:
{url}

Use ONLY these locators.

Username:
{username_locator}

Password:
{password_locator}

Login Button:
{button_locator}

Rules:

1. Use:

from playwright.sync_api import sync_playwright

2. Use:

with sync_playwright() as p:

3. Use:

browser = p.chromium.launch(headless=False)

4. Use:

page = browser.new_page()

5. Use:

page.goto("{url}")

6. Use:

page.wait_for_selector("{username_locator}")

7. Use:

page.fill("{username_locator}", "<USERNAME>")

8. Use:

page.fill("{password_locator}", "<PASSWORD>")

9. Use:

page.click("{button_locator}")

10. Close browser.

Do NOT use:

- asyncio
- await
- query_selector
- async_api
- Playwright.create
- newPage
- newContext

Return ONLY executable Python.
"""