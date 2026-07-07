from playwright.sync_api import sync_playwright

def test_google_search():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        page = browser.new_page()

        page.goto("https://google.com")

        page.fill("textarea", "AI Automation")

        page.keyboard.press("Enter")

        page.screenshot(path="screenshots/google.png")

        browser.close()