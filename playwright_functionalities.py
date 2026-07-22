from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://thenirvaa.ae")
    page.wait_for_load_state("networkidle")
    page.click("text=About")
    page.screenshot(path="thenirvaa.png")
    browser.close()

    