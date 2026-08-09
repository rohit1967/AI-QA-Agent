import requests


def generate_assertions(url, page_context):

    prompt = f"""
Generate ONLY executable Python assertion statements.

TARGET LOGIN URL:
{url}

PAGE CONTEXT:
{page_context}

STRICT RULES:

1. Return ONLY Python code.
2. Use assert statements only.
3. Do NOT use Markdown.
4. Do NOT use ``` or backticks.
5. Do NOT use Markdown links.
6. Do NOT write URLs in this format:
   [text](url)
7. Use the exact plain URL provided above.
8. Do NOT generate imports.
9. Do NOT generate sync_playwright().
10. Do NOT generate browser.launch().
11. Do NOT generate page.goto().
12. Do NOT generate page.fill().
13. Do NOT generate page.click().
14. Do NOT invent locators.
15. Do NOT use query_selector.
16. Do NOT use asyncio.
17. Do NOT use await.
18. Verify successful login.
19. Prefer checking that the current URL is different from the login URL.

Preferred assertion:

assert page.url != "{url}"

Return ONLY the assertion statement.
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

    return result