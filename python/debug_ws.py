from playwright.sync_api import sync_playwright

PLANKA_URL = "https://planka.nitec.kz/"
LOGIN = "Askar.Abylkhairov@nitec.kz"
PASSWORD = "Aiana130514!"

frames = []
urls = []

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()

    def process_ws_frame(frame):
        if type(frame) == bytes:
            t = frame.decode('utf-8', errors='ignore')
        else:
            t = str(frame)
        frames.append(t)

    page.on("websocket", lambda ws: ws.on("framereceived", process_ws_frame))
    page.on("response", lambda r: urls.append(r.url))
    
    page.goto(PLANKA_URL)
    page.locator('button[type="button"]').first.click()
    page.wait_for_selector('input[name="username"]', timeout=15000)
    
    page.fill('input[name="username"]', LOGIN)
    page.fill('input[name="password"]', PASSWORD)
    page.locator('input[name="login"]').click()
    
    # Wait for navigation back to planka or just some time
    page.wait_for_timeout(10000)
    page.screenshot(path="after_login.png")
    
    for i in range(10):
        try:
            # Let's try to click randomly on first board or project
            page.locator('.project-title, .board-title, a[href*="projects"]').first.click()
            page.wait_for_timeout(1000)
        except:
            break

    browser.close()

print(f"Intercepted {len(frames)} frames.")
for i, f in enumerate(frames[:5]):
    print(f"[{i}] {f[:200]}")
print(f"URLs: {len(urls)}")
for u in urls[-10:]:
    print(u)
