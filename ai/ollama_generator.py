import requests


def generate_assertions(url, page_context):

    prompt = f"""
You are an expert QA automation engineer.

Generate the SINGLE most appropriate assertion for the LOGIN TEST
that will be executed using the configured username and password.

TARGET LOGIN URL:
{url}

PAGE CONTEXT:
{page_context}

IMPORTANT TEST INTENT:

This is a POSITIVE LOGIN TEST.

The test will:
1. Open the login page.
2. Enter the configured username.
3. Enter the configured password.
4. Click the login button.
5. Verify that login was successful.

IMPORTANT:

The PAGE CONTEXT is captured BEFORE the test is executed.

Therefore, any text such as:
"Invalid credentials"

inside the initial page context may be stale information from a
previous login attempt.

DO NOT use the presence of "Invalid credentials" in the initial
page context as proof that the current login attempt should fail.

For this test, verify SUCCESSFUL LOGIN.

For OrangeHRM, successful login is indicated by navigation to a
dashboard URL.

Preferred assertion:

assert "dashboard" in page.url.lower()

SCENARIO RULES:

1. Generate ONLY a successful-login assertion.
2. Do NOT generate an invalid-login assertion.
3. Do NOT check for "Invalid credentials".
4. Do NOT mix positive and negative assertions.
5. Verify that login succeeded after clicking the login button.
6. Prefer checking that the URL contains "dashboard".
7. The assertion must use the existing Playwright object named `page`.
8. Do not invent locators.
9. Do not use query_selector.
10. Do not use asyncio.
11. Do not use await.

STRICT OUTPUT RULES:

1. Return ONLY executable Python.
2. Return exactly ONE assertion.
3. The assertion must be on ONE line.
4. The line must begin with `assert`.
5. Do NOT return explanations.
6. Do NOT return Markdown.
7. Do NOT return code fences.
8. Do NOT return headings.
9. Do NOT return comments.
10. Do NOT generate imports.
11. Do NOT generate sync_playwright().
12. Do NOT generate browser.launch().
13. Do NOT generate page.goto().
14. Do NOT generate page.fill().
15. Do NOT generate page.click().
16. Do NOT generate additional statements.

Return ONLY ONE assertion.

Preferred output:

assert "dashboard" in page.url.lower()
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "qwen2.5-coder:7b",
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    response.raise_for_status()

    result = response.json()["response"]

    return result.strip()