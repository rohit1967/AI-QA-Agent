from ollama import chat


def analyze_failure(
    failure_output,
    page_text="",
    screenshot_path=""
):

    prompt = f"""
You are an expert QA automation engineer.

Analyze the failed Playwright test below.

========== FAILURE OUTPUT ==========

{failure_output}

========== PAGE TEXT ==========

{page_text}

========== SCREENSHOT ==========

{screenshot_path}

Generate a concise QA failure analysis.

Use EXACTLY this format:

AI FAILURE ANALYSIS
-------------------

Root Cause:
<explain the actual reason for failure>

Failed Step:
<identify the failed test step>

Expected:
<what should have happened>

Actual:
<what actually happened>

Recommendation:
<what should be fixed or verified>

Rules:

1. Do not invent information.
2. Use the failure output and page text.
3. If the page shows an error message, mention it.
4. Distinguish between a test failure and an application failure.
5. If credentials appear to be invalid, say so.
6. Keep the explanation clear and interview-friendly.
7. Do not generate Python code.
"""

    response = chat(
        model="qwen2.5-coder:7b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"].strip()