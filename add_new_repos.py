import os
import subprocess
import urllib.request
import json
import re

repos = [
    "NVIDIA/SkillSpector",
    "heygen-com/hyperframes",
    "remotion-dev/remotion",
    "firecrawl/firecrawl",
    "teamchong/pxpipe",
    "baidu/Unlimited-OCR",
    "anomalyco/opencode",
    "mvanhorn/agentcookie",
    "JuliusBrussee/caveman",
    "browser-use/browser-use",
    "immich-app/immich",
    "Graphify-Labs/graphify"
]

tools_dir = r"c:\Users\OMEN\Documents\SupAgentic\tools"
html_path = r"c:\Users\OMEN\Documents\SupAgentic\index.html"

cards = []

for repo in repos:
    name = repo.split('/')[1]
    url = f"https://github.com/{repo}"
    
    print(f"Cloning {name}...")
    subprocess.run(["git", "clone", "--depth", "1", url], cwd=tools_dir)
    
    try:
        req = urllib.request.Request(f"https://api.github.com/repos/{repo}")
        req.add_header('User-Agent', 'Mozilla/5.0')
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())
            desc = data.get('description', '') or 'Awesome AI Tool'
            topics = data.get('topics', [])
            
            # map topics to a category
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
            
            cards.append({
                "name": name,
                "url": f"tools/{name}/",
                "desc": desc.replace('"', '&quot;').replace('<', '&lt;').replace('>', '&gt;'),
                "cat": cat,
                "tags": tags
            })
    except Exception as e:
        print(f"Failed to fetch metadata for {repo}: {e}")
        cards.append({
            "name": name,
            "url": f"tools/{name}/",
            "desc": "Awesome AI Tool",
            "cat": "coding",
            "tags": ["ai", "tool"]
        })

# Now update HTML
html_cards = []
for c in cards:
    tags_html = "".join([f'<span class="card-tag">{t}</span>' for t in c["tags"]])
    card = f'''            <!-- {c["name"]} -->
            <div class="card" data-c="blue" data-cat="{c["cat"]}" data-search="{c["name"].lower()} {c["cat"]}" onclick="window.open('{c["url"]}','_blank')">
                <div class="card-header"><div class="card-icon">🚀</div><div><div class="card-title">{c["name"]}</div><div class="card-category">{c["cat"].title()}</div></div></div>
                <div class="card-desc">{c["desc"]}</div>
                <div class="card-meta">{tags_html}<a class="card-link" href="{c["url"]}" target="_blank" onclick="event.stopPropagation()">Open →</a></div>
            </div>'''
    html_cards.append(card)

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

old_count_match = re.search(r'<p>(\d+) powerful open-source AI tools', content)
if old_count_match:
    old_count = int(old_count_match.group(1))
    new_count = old_count + len(cards)
    
    # Perform exact replacements based on old_count and general patterns for others
    content = content.replace(f'{old_count} powerful open-source AI tools', f'{new_count} powerful open-source AI tools')
    content = content.replace(f'<meta name="description" content="SupAgentic — {old_count}', f'<meta name="description" content="SupAgentic — {new_count}')
    content = content.replace(f'<div class="stat-value">{old_count}</div>', f'<div class="stat-value">{new_count}</div>')
    
    content = re.sub(r'<meta property="og:description" content="\d+ open-source AI tools', f'<meta property="og:description" content="{new_count} open-source AI tools', content)
    content = re.sub(r'<meta name="twitter:title" content="SupAgentic — \d+ AI Tools Unified">', f'<meta name="twitter:title" content="SupAgentic — {new_count} AI Tools Unified">', content)
    content = re.sub(r'<meta name="twitter:description" content="SupAgentic — \d+ open-source AI tools', f'<meta name="twitter:description" content="SupAgentic — {new_count} open-source AI tools', content)
    
    # insert right after <div class="cards-grid" id="cardsGrid">
    content = content.replace('<div class="cards-grid" id="cardsGrid">', '<div class="cards-grid" id="cardsGrid">\n\n' + '\n'.join(html_cards))
    
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Successfully added {len(cards)} tools to index.html and updated count from {old_count} to {new_count}.')
else:
    print('Count not found')
