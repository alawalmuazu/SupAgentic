import re
import urllib.request
import json

html_path = r"c:\Users\OMEN\Documents\SupAgentic\index.html"
repo = "andrewyng/openworker"
name = repo.split('/')[1]
url = f"https://github.com/{repo}"

try:
    req = urllib.request.Request(f"https://api.github.com/repos/{repo}")
    req.add_header('User-Agent', 'Mozilla/5.0')
    with urllib.request.urlopen(req) as response:
        data = json.loads(response.read().decode())
        desc = data.get('description', '') or 'Awesome AI Tool'
        topics = data.get('topics', [])
        
        cat = "coding"
        if any(t in ["agent", "agents", "llm-agent"] for t in topics):
            cat = "agents"
        elif any(t in ["scraping", "crawl", "web-scraper", "crawler"] for t in topics):
            cat = "scraping"
        elif any(t in ["automation", "browser-automation"] for t in topics):
            cat = "automation"
        elif any(t in ["vision", "ocr", "media", "video"] for t in topics):
            cat = "media"
        elif any(t in ["security"] for t in topics):
            cat = "security"
        elif any(t in ["data", "database"] for t in topics):
            cat = "data"
            
        tags = topics[:3] if topics else ["ai", "tool"]
        desc = desc.replace('"', '&quot;').replace('<', '&lt;').replace('>', '&gt;')
except Exception as e:
    desc = "Awesome AI Tool"
    cat = "coding"
    tags = ["ai", "tool"]

tags_html = "".join([f'<span class="card-tag">{t}</span>' for t in tags])
card = f'''            <!-- {name} -->
            <div class="card" data-c="blue" data-cat="{cat}" data-search="{name.lower()} {cat}" onclick="window.open('tools/{name}/','_blank')">
                <div class="card-header"><div class="card-icon">🚀</div><div><div class="card-title">{name}</div><div class="card-category">{cat.title()}</div></div></div>
                <div class="card-desc">{desc}</div>
                <div class="card-meta">{tags_html}<a class="card-link" href="tools/{name}/" target="_blank" onclick="event.stopPropagation()">Open →</a></div>
            </div>'''

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

old_count_match = re.search(r'<p>(\d+) powerful open-source AI tools', content)
if old_count_match:
    old_count = int(old_count_match.group(1))
    new_count = old_count + 1
    
    content = content.replace(f'{old_count} powerful open-source AI tools', f'{new_count} powerful open-source AI tools')
    content = content.replace(f'<meta name="description" content="SupAgentic — {old_count}', f'<meta name="description" content="SupAgentic — {new_count}')
    content = content.replace(f'<div class="stat-value">{old_count}</div>', f'<div class="stat-value">{new_count}</div>')
    
    content = re.sub(r'<meta property="og:description" content="\d+ open-source AI tools', f'<meta property="og:description" content="{new_count} open-source AI tools', content)
    content = re.sub(r'<meta name="twitter:title" content="SupAgentic — \d+ AI Tools Unified">', f'<meta name="twitter:title" content="SupAgentic — {new_count} AI Tools Unified">', content)
    content = re.sub(r'<meta name="twitter:description" content="SupAgentic — \d+ open-source AI tools', f'<meta name="twitter:description" content="SupAgentic — {new_count} open-source AI tools', content)
    
    content = content.replace('<div class="cards-grid" id="cardsGrid">', '<div class="cards-grid" id="cardsGrid">\n\n' + card)
    
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Successfully added {name} to index.html and updated count from {old_count} to {new_count}.')
else:
    print('Count not found')
