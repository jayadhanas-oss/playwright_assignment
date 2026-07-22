from playwright.sync_api import sync_playwright
import pyautogui
import time


# Screenshot file name
screenshot_file = "cricbuzz_live_score.png"


# Step 1: Open Cricbuzz and take screenshot
with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)

    page = browser.new_page(
        viewport={"width": 1280, "height": 800}
    )

    page.goto("https://www.cricbuzz.com")

    # Wait for website loading
    page.wait_for_timeout(5000)

    # Take screenshot
    page.screenshot(
        path=screenshot_file,
        full_page=True
    )

    browser.close()


# Step 2: Open Paint
pyautogui.hotkey("win", "r")
time.sleep(1)

pyautogui.write("mspaint")
pyautogui.press("enter")

time.sleep(3)


# Step 3: Open screenshot in Paint
pyautogui.hotkey("ctrl", "o")
time.sleep(2)

pyautogui.write(screenshot_file)
pyautogui.press("enter")

time.sleep(5)


# Step 4: Save as required name
pyautogui.hotkey("ctrl", "shift", "s")

time.sleep(3)

pyautogui.write("cricbuzz live score.png")

pyautogui.press("enter")

time.sleep(5)

print("Task completed successfully!")