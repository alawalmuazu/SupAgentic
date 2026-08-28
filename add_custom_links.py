import re

html_path = r'c:\Users\OMEN\Documents\SupAgentic\index.html'

cards = [
    {
        "name": "Void Editor",
        "url": "https://voideditor.com",
        "desc": "Open source Cursor alternative. AI code editor.",
        "cat": "coding",
        "tags": ["AI Editor", "IDE"]
    },
    {
        "name": "commit-history",
        "url": "https://commit-history.com",
        "desc": "Visualize and explore your git commit history.",
        "cat": "coding",
        "tags": ["Git", "Visualization"]
    },
    {
        "name": "Woodpecker CI",
        "url": "https://woodpecker-ci.org",
        "desc": "A simple CI engine with great extensibility.",
        "cat": "automation",
        "tags": ["CI/CD", "DevOps"]
    },
    {
        "name": "MiniMax-AI",
        "url": "https://github.com/MiniMax-AI",
        "desc": "MiniMax Organization and M3 Models.",
        "cat": "serving",
        "tags": ["LLM", "Models"]
    },
    {
        "name": "Desktop-Commander-MCP",
        "url": "https://github.com/wonderwhy-er/Desktop-Commander-MCP",
        "desc": "Desktop Commander MCP server.",
        "cat": "agents",
        "tags": ["MCP", "Server"]
    }
]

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
    content = content.replace(f'{old_count} powerful open-source AI tools', f'{new_count} powerful open-source AI tools')
    content = content.replace(f'<meta name="description" content="SupAgentic — {old_count}', f'<meta name="description" content="SupAgentic — {new_count}')
    content = content.replace(f'<div class="stat-value">{old_count}</div>', f'<div class="stat-value">{new_count}</div>')
    
    # insert right after <div class="cards-grid" id="cardsGrid">
    content = content.replace('<div class="cards-grid" id="cardsGrid">', '<div class="cards-grid" id="cardsGrid">\n\n' + '\n'.join(html_cards))
    
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Successfully added {len(cards)} tools to index.html and updated count from {old_count} to {new_count}.')
else:
    print('Count not found')
