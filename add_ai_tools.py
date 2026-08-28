import urllib.request
import json
import subprocess
import os
import re

html_path = r'c:\Users\OMEN\Documents\SupAgentic\index.html'
tools_dir = r'c:\Users\OMEN\Documents\SupAgentic\tools'

repos = [
    ('mendableai/firecrawl', 'firecrawl', 'scraping'),
    ('unclecode/crawl4ai', 'crawl4ai', 'scraping'),
    ('browser-use/browser-use', 'browser-use', 'agents'),
    ('apify/crawlee', 'crawlee', 'scraping'),
    ('scrapy/scrapy', 'scrapy', 'scraping'),
    ('D4Vinci/Scrapling', 'scrapling', 'scraping'),
    ('alirezamika/autoscraper', 'autoscraper', 'scraping'),
    ('lwthiker/curl-impersonate', 'curl-impersonate', 'automation')
]

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

cards_added = 0

for repo_full, repo_name, cat in repos:
    repo_url = f'https://github.com/{repo_full}'
    repo_path = os.path.join(tools_dir, repo_name)

    # Clone
    if not os.path.exists(repo_path):
        print(f'Cloning {repo_name}...')
        subprocess.run(['git', 'clone', '--depth', '1', repo_url, repo_path])
    else:
        print(f'Repo {repo_name} already exists.')

    # Fetch metadata
    desc = 'No description provided.'
    lang = 'Unknown'
    topics = []
    try:
        req = urllib.request.Request(f'https://api.github.com/repos/{repo_full}')
        req.add_header('User-Agent', 'Mozilla/5.0')
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())
        desc = data.get('description') or 'No description provided.'
        lang = data.get('language') or 'Unknown'
        topics = data.get('topics') or []
    except Exception as e:
        print(f'API failed for {repo_name}: {e}')

    desc = desc.replace('"', '&quot;').replace('<', '&lt;').replace('>', '&gt;')

    tags_html = f'<span class="card-tag">{lang}</span>'
    for t in topics[:2]:
        tags_html += f'<span class="card-tag">{t}</span>'

    card = f'''            <!-- {repo_name} -->
            <div class="card" data-c="blue" data-cat="{cat}" data-search="{repo_name} {cat}" onclick="window.open('tools/{repo_name}/','_blank')">
                <div class="card-header"><div class="card-icon">🚀</div><div><div class="card-title">{repo_name}</div><div class="card-category">{cat.title()}</div></div></div>
                <div class="card-desc">{desc}</div>
                <div class="card-meta">{tags_html}<a class="card-link" href="tools/{repo_name}/" target="_blank" onclick="event.stopPropagation()">Open →</a></div>
            </div>'''
    
    # insert right after <div class="cards-grid" id="cardsGrid">
    content = content.replace('<div class="cards-grid" id="cardsGrid">', '<div class="cards-grid" id="cardsGrid">\n\n' + card)
    cards_added += 1

old_count_match = re.search(r'<p>(\d+) powerful open-source AI tools', content)
if old_count_match:
    old_count = int(old_count_match.group(1))
    new_count = old_count + cards_added
    content = content.replace(f'{old_count} powerful open-source AI tools', f'{new_count} powerful open-source AI tools')
    content = content.replace(f'<meta name="description" content="SupAgentic — {old_count}', f'<meta name="description" content="SupAgentic — {new_count}')
    content = content.replace(f'<div class="stat-value">{old_count}</div>', f'<div class="stat-value">{new_count}</div>')
    
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Successfully added {cards_added} apps to index.html and updated count from {old_count} to {new_count}.')
else:
    print('Count not found')
