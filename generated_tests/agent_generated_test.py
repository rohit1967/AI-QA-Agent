from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    
    page.wait_for_selector("input[name='username']")
    page.fill("input[name='username']", "<USERNAME>")
    
    page.fill("input[name='password']", "<PASSWORD>")
    
    page.click("button[type='submit']")
    
    # Add assertions to validate login success
    # For example: assert "Dashboard" in page.title()
    
    browser.close()