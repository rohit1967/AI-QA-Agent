def build_prompt(
    url,
    username_locator,
    password_locator,
    button_locator
):

    return f"""
Generate ONLY executable Playwright Python code.

TARGET URL:
{url}

APPLICATION TYPE:
Login Page

LOCATORS:

Username Locator:
{username_locator}

Password Locator:
{password_locator}

Login Button Locator:
{button_locator}

=========================
STRICT RULES
=========================

1. Use ONLY:

from playwright.sync_api import sync_playwright

2. Use ONLY synchronous Playwright.

3. NEVER use:

- asyncio
- async def
- await
- playwright.async_api
- Playwright.create()
- newPage()
- newContext()
- query_selector()
- page.query_selector()
- expected=True
- expected=False

4. Browser creation MUST be:

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

5. Navigate ONLY to:

{url}

Never change the URL.

6. Wait for elements before interacting.

Example:

page.wait_for_selector("input[name='username']")

7. Fill elements using ONLY:

page.fill("input[name='username']", "<USERNAME>")
page.fill("input[name='password']", "<PASSWORD>")

Never pass element handles into page.fill().

8. Click login using ONLY:

page.click("button[type='submit']")

Do NOT leave TODO for clicking.

9. After login click use:

page.wait_for_load_state("networkidle")

10. Close browser:

browser.close()

11. If credentials are unknown use:

<USERNAME>

<PASSWORD>

Do NOT use:
TODO
admin
password
sample credentials

12. Generate assertions.

Example:

assert page.url != "{url}"

or

page.wait_for_url("**/dashboard")

13. Return ONLY executable Python code.

14. No markdown.

15. No explanation.

16. No comments outside Python code.

17. If ANY forbidden API is generated, your answer is incorrect.
"""