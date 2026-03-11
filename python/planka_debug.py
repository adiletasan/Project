import json
import re
from playwright.sync_api import sync_playwright

PLANKA_URL = "https://planka.nitec.kz/"
LOGIN = "Askar.Abylkhairov@nitec.kz"
PASSWORD = "Aiana130514!"

frames = []

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    def process_ws_frame(frame):
        if type(frame) == bytes:
            t = frame.decode('utf-8', errors='ignore')
        else:
            t = str(frame)
        frames.append(t[:200]) # just grab the first 200 chars

    page.on("websocket", lambda ws: ws.on("framereceived", process_ws_frame))
    
    page.goto(PLANKA_URL)
    page.wait_for_selector('input[name="emailOrUsername"]', timeout=10000)
    page.fill('input[name="emailOrUsername"]', LOGIN)
    page.fill('input[name="password"]', PASSWORD)
    page.keyboard.press("Enter")
    
    # Wait for things to load
    page.wait_for_timeout(5000)
    browser.close()

print(f"Intercepted {len(frames)} frames.")
for i, f in enumerate(frames):
    print(f"[{i}] {f}")
