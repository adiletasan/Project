import json
import re

content = open('data.txt').read()
# Let's extract everything inside the square brackets after numbers like 430
matches = re.findall(r'(\[\{"body":.*?\}(?=\]\d))', content)
#Wait, the trailing ] is followed by maybe numbers
matches = re.findall(r'\[\{"body":.*\}\]', content) # This might be too greedy!
for m in re.finditer(r'\d+?(\[\{"body".*?\}\])(?=\d{3,}|$)', content):
    s = m.group(1)
    try:
        j = json.loads(s)
        print("Success!", len(str(j)))
        print(j[0].get('body', {}).keys())
    except Exception as e:
        print("Error:", e, s[-50:])
