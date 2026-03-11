import json
import re

content = open('data.txt').read()
matches = re.findall(r'\[\{"body":\{.*?\}\}\]', content)
print(f"Original regex matches: {len(matches)}")
for match in matches:
    try:
        data = json.loads(match)[0]
        print("Success for original match")
    except Exception as e:
        print(f"Error parsing: {e}")

# Trying another regex
matches2 = re.findall(r'(\[\{"body":.*\}\])\d*:\d+:\d+', content)
print(f"Regex 2 matches: {len(matches2)}")

# Or just searching for [ ... ] blocks that are valid JSON
import json
valid_jsons = []
for m in re.finditer(r'\[\{"body":.*?\}\]', content):
    s = m.group(0)
    try:
        j = json.loads(s)
        valid_jsons.append(j)
    except:
        pass
print(f"Valid json via regex3: {len(valid_jsons)}")
