import json
import re

content = open('data.txt').read()
matches = re.findall(r'\[\{"body".*?\}\](?=\d)', content)
valid = []
for match in matches:
    try:
        valid.append(json.loads(match))
    except:
        pass
print("matches:", len(matches))
print("valid:", len(valid))
if len(valid) > 0:
    all_cards = []
    for data_arr in valid:
        data_obj = data_arr[0]
        inc = data_obj.get("body", {}).get("included", {})
        cards = inc.get("cards", [])
        all_cards.extend(cards)
    print("total cards extracted:", len(all_cards))
