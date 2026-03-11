from playwright.sync_api import sync_playwright

PLANKA_URL = "https://planka.nitec.kz/"
LOGIN = "Askar.Abylkhairov@nitec.kz"
PASSWORD = "Aiana130514!"

urls = []
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()

    page.on("response", lambda r: urls.append(r.url))
    
    page.goto(PLANKA_URL)
    page.wait_for_selector('input[name="emailOrUsername"]', timeout=10000)
    page.fill('input[name="emailOrUsername"]', LOGIN)
    page.fill('input[name="password"]', PASSWORD)
    page.keyboard.press("Enter")
    
    page.wait_for_timeout(5000)
    browser.close()

for i, u in enumerate(urls[-15:]):  # print last 15 exactly
    print(u)
