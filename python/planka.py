import json
import pandas as pd
import re

def extract_data():
    try:
        with open('data.txt', 'r', encoding='utf-8') as f:
            content = f.read()

        # Ищем блок, который начинается с {"body":{"item" или {"body":{"items"
        # Это сообщения от Planka со всеми данными
        matches = re.findall(r'\[\{"body".*?\}\](?=\d)', content)
        
        all_cards = []
        all_lists = {}
        all_users = {}

        for match in matches:
            try:
                data = json.loads(match)[0]
                body = data.get('body', {})
                included = body.get('included', {})
                
                # Собираем карточки
                cards = included.get('cards', [])
                all_cards.extend(cards)
                
                # Собираем словари для маппинга имён
                for l in included.get('lists', []):
                    all_lists[l['id']] = l['name']
                
                for u in included.get('users', []):
                    all_users[u['id']] = u['name']
            except:
                continue

        if not all_cards:
            print("❌ Задачи не найдены. Проверьте, что в data.txt вставлен текст сообщения 433.")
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
        # Удаляем дубликаты, если одни и те же задачи попали в разные сообщения
        df = df.drop_duplicates(subset=['Название задачи', 'Дата создания'])
        
        output_file = 'tasks_export.xlsx'
        df.to_excel(output_file, index=False)
        print(f"✅ Готово! Файл создан: {output_file}")
        print(f"📊 Всего выгружено уникальных задач: {len(df)}")

    except FileNotFoundError:
        print("❌ Файл data.txt не найден в папке со скриптом.")
    except Exception as e:
        print(f"❌ Произошла ошибка: {e}")

if __name__ == "__main__":
    extract_data()