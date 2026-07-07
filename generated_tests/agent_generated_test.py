from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.wait_for_selector("input[name='username']")
    page.fill("input[name='username']", "username")
    page.fill("input[name='password']", "password")
    page.click("button[type='submit']")

    browser.close()