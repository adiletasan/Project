import json
import re
import pandas as pd
from playwright.sync_api import sync_playwright

def export_planka_tasks(url):
    all_cards = []
    all_lists = {}
    all_users = {}
    
    # We will intercept web socket traffic
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False) # Keep it visible so you can see what's happening
        context = browser.new_context()
        page = context.new_page()

        # Listen to all websocket connections
        def handle_websocket(ws):
            # When WS receives frames, we process them
            ws.on("framereceived", process_ws_frame)

        def process_ws_frame(frame):
            try:
                # Planka websocket payloads look like JSON or start with some characters before the actual JSON
                # Using our original regex, applying it to frame text payload
                if type(frame) == bytes:
                    frame = frame.decode('utf-8')
                matches = re.findall(r'\[\{"body".*?\}\](?=\d|$)', frame)
                
                for match in matches:
                    valid = json.loads(match)
                    for data in valid:
                        body = data.get('body', {})
                        included = body.get('included', {})
                        
                        # Collect cards
                        cards = included.get('cards', [])
                        all_cards.extend(cards)
                        
                        # Collect lists and users for mapping
                        for l in included.get('lists', []):
                            all_lists[l['id']] = l['name']
                        
                        for u in included.get('users', []):
                            all_users[u['id']] = u['name']
            except Exception as e:
                pass


        page.on("websocket", handle_websocket)
        
        print("Открываю браузер...")
        page.goto(url)

        print("---------------------------------------------------------")
        print("ВВЕДИТЕ СОЗДАННЫЕ ДАННЫЕ В БРАУЗЕРЕ И ВЫБЕРИТЕ ДОСКУ")
        print("---------------------------------------------------------")
        print("1. Введите логин, пароль и код OTP самостоятельно.")
        print("2. Зайдите на нужную вам доску (где находятся нужные задачи).")
        print("3. ОБНОВИТЕ СТРАНИЦУ (F5) чтобы все задачи доски загрузились заново через WebSocket.")
        print("4. Как только вы загрузите нужную доску, вернитесь в это терминальное окно и нажмите ENTER.")
        input('Нажмите ENTER здесь в терминале, когда доска будет готова: ')
        
        print("Парсинг завершен, сохраняем данные...")
        
        # Cleanup
        browser.close()

    print(f"Intercepted {len(all_cards)} raw card messages...")
    
    if not all_cards:
        print("❌ Задачи не найдены. Убедитесь, что вы обновили страницу на нужной доске, прежде чем нажать ENTER.")
        return

    # Формируем таблицу
    tasks_list = []
    for card in all_cards:
        tasks_list.append({
            'Название задачи': card.get('name'),
            'Статус (Колонка)': all_lists.get(card.get('listId'), 'Неизвестно'),
            'Описание': card.get('description'),
            'Создатель': all_users.get(card.get('creatorUserId'), 'Система'),
            'Дата создания': card.get('createdAt'),
            'Дедлайн': card.get('dueDate')
        })

    df = pd.DataFrame(tasks_list)
    # Удаляем дубликаты
    df = df.drop_duplicates(subset=['Название задачи', 'Дата создания'])
    
    output_file = 'auto_tasks_export.xlsx'
    df.to_excel(output_file, index=False)
    print(f"✅ Готово! Автоматическая таблица создана: {output_file}")
    print(f"📊 Всего выгружено уникальных задач: {len(df)}")

if __name__ == "__main__":
    PLANKA_URL = "https://planka.nitec.kz/"
    
    print("Запускаю автоматическую выгрузку через браузер...")
    export_planka_tasks(PLANKA_URL)
