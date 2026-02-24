import json
import re

with open('/opt/ecommerce/products_utf8.json', 'r', encoding='utf-8') as f:
    lines = f.readlines()

in_content = False
raw_json = ""
for line in lines:
    if line.startswith('Content           :'):
        in_content = True
        raw_json += line.replace('Content           :', '').strip()
    elif in_content:
        # Check if we hit the next property
        if re.match(r'^[A-Z][a-zA-Z]+ *:', line):
            break
        # PowerShell wraps lines at exactly 80 chars, often breaking in middle of strings
        # We just need to join them without spaces
        raw_json += line.strip()

try:
    parsed = json.loads(raw_json)
    with open('/opt/ecommerce/products_clean.json', 'w', encoding='utf-8') as f:
        json.dump(parsed, f, indent=2)
    print("Success")
except Exception as e:
    print(f"Error: {e}")
    print(f"Got: {raw_json}")
