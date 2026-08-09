from textwrap import dedent


def generate_playwright_skeleton(
    url,
    username_locator,
    password_locator,
    button_locator,
    assertions=""
):

    return dedent(
        f'''
import sys
from pathlib import Path

# Allow generated test to import project modules
sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent)
)

from playwright.sync_api import sync_playwright
from config.test_config import USERNAME, PASSWORD


with sync_playwright() as p:

    browser = p.chromium.launch(
        headless=False
    )

    page = browser.new_page()

    try:

        # ============================================
        # 1. OPEN APPLICATION
        # ============================================

        page.goto(
            "{url}"
        )

        # ============================================
        # 2. USERNAME
        # ============================================

        page.wait_for_selector(
            "{username_locator}"
        )

        page.fill(
            "{username_locator}",
            USERNAME
        )

        # ============================================
        # 3. PASSWORD
        # ============================================

        page.wait_for_selector(
            "{password_locator}"
        )

        page.fill(
            "{password_locator}",
            PASSWORD
        )

        # ============================================
        # 4. LOGIN
        # ============================================

        page.click(
            "{button_locator}"
        )

        # Give the application time to process login
        page.wait_for_timeout(2000)

        # ============================================
        # 5. AI GENERATED ASSERTIONS
        # ============================================

        {assertions}

        print(
            "TEST_STATUS: PASS"
        )

    except Exception as e:

        # ============================================
        # 6. FAILURE EVIDENCE
        # ============================================

        screenshot_dir = Path(
            "screenshots"
        )

        screenshot_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        screenshot_path = (
            screenshot_dir /
            "test_failure.png"
        )

        # ============================================
        # CAPTURE SCREENSHOT
        # ============================================

        try:

            page.wait_for_timeout(
                2000
            )

            page.screenshot(
                path=str(
                    screenshot_path
                ),
                full_page=False
            )

            print(
                "SCREENSHOT_CREATED:",
                screenshot_path
            )

        except Exception as screenshot_error:

            print(
                "SCREENSHOT_ERROR:",
                screenshot_error
            )

        # ============================================
        # FAILURE INFORMATION
        # ============================================

        print(
            "TEST_STATUS: FAIL"
        )

        print(
            "FAILURE_TYPE:",
            type(e).__name__
        )

        print(
            "FAILURE_MESSAGE:",
            str(e)
        )

        print(
            "ACTUAL_URL:",
            page.url
        )

        print(
            "PAGE_TITLE:",
            page.title()
        )

        # ============================================
        # CAPTURE PAGE TEXT
        # ============================================

        try:

            page_text = page.locator(
                "body"
            ).inner_text()

            print(
                "PAGE_TEXT:"
            )

            print(
                page_text
            )

        except Exception as page_text_error:

            print(
                "PAGE_TEXT_ERROR:",
                page_text_error
            )

        # ============================================
        # SCREENSHOT PATH
        # ============================================

        print(
            "SCREENSHOT:",
            str(screenshot_path)
        )

        raise

    finally:

        browser.close()
'''
    ).strip()