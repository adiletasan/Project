from playwright.sync_api import sync_playwright
import json

responses = []

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()

    def handle_res(res):
        if "/api/" in res.url:
            try:
                txt = res.text()
                responses.append({"url": res.url, "length": len(txt), "content": txt[:200]})
            except:
                pass

    page.on("response", handle_res)
    
    page.goto("https://planka.nitec.kz/")
    page.wait_for_selector('input[name="emailOrUsername"]')
    page.fill('input[name="emailOrUsername"]', "Askar.Abylkhairov@nitec.kz")
    page.fill('input[name="password"]', "Aiana130514!")
    page.locator('form button.primary').first.click()
    
    page.wait_for_timeout(5000)
    browser.close()

for r in responses:
    print(r["url"], r["length"])
