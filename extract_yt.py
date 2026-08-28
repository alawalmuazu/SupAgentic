import re
import json

with open(r'C:\Users\OMEN\.gemini\antigravity-ide\brain\a4f3324a-77fc-40b4-a74c-3f8a0f8dd13b\.system_generated\steps\369\content.md', 'r', encoding='utf-8') as f:
    text = f.read()

match = re.search(r'var ytInitialData = ({.*?});</script>', text)
if match:
    data = json.loads(match.group(1))
    
    dump = json.dumps(data)
    urls = re.findall(r'https://[^\s\"\'\\]+', dump)
    print('URLs found in data:')
    for u in set(urls):
        if 'github.com' in u or 'github.io' in u:
            print('  -', u)
    
    matches = re.findall(r'"text":\s*"([^"]+)"', dump)
    print('\nText snippets:')
    for m in set(matches):
        if len(m) > 20 and '\\u' not in m and '{' not in m:
            print('  -', m)
else:
    print('ytInitialData not found')
