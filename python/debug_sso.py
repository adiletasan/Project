import json
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto('https://planka.nitec.kz/')
    print("Page URL:", page.url)
    try:
        page.wait_for_selector('button:has-text("Log in with SSO")', timeout=5000)
        print("Found SSO button")
        page.locator('button:has-text("Log in with SSO")').click()
        page.wait_for_selector('input[name="username"]', timeout=5000)
        print("At Keycloak URL:", page.url)
    except Exception as e:
        print("Error:", e)
        print("Body text", page.evaluate('() => document.body.innerText'))
    browser.close()
