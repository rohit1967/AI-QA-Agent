import requests

def generate_test_cases(user_story):

    prompt = f"""
Generate ONLY executable Playwright Python code.

User Story:
{user_story}

STRICT RULES:

- Use: from playwright.sync_api import sync_playwright
- Use synchronous Playwright only
- Do NOT use async
- Do NOT use play_async
- Do NOT use fill_name
- Do NOT invent Playwright APIs
- Use TODO comments where information is missing
- Return ONLY Python code
- No markdown
- No explanations
- No comments outside code
- Do not guess URLs
- Do not guess locators
- Use TODO if information is unavailable
- Generate assertions instead of print statements
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "qwen2.5-coder:7b",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]