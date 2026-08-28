import urllib.request
import json
import os
import re

html_path = r'c:\Users\OMEN\Documents\SupAgentic\index.html'
tools_dir = r'c:\Users\OMEN\Documents\SupAgentic\tools'

repos = [
    ('apache/ossie', 'ossie', 'coding'),
    ('PostHog/posthog', 'posthog', 'data'),
    ('Shubhamsaboo/awesome-llm-apps', 'awesome-llm-apps', 'tutorials'),
    ('github/copilot-sdk', 'copilot-sdk', 'coding'),
    ('google-labs-code/stitch-skills', 'stitch-skills', 'agents'),
    ('pbakaus/impeccable', 'impeccable', 'coding'),
    ('ogulcancelik/herdr', 'herdr', 'coding'),
    ('kunchenguid/no-mistakes', 'no-mistakes', 'coding'),
    ('team-reflect/reflect-open', 'reflect-open', 'coding'),
    ('wowu/docker-rollout', 'docker-rollout', 'automation'),
    ('xai-org/grok-build', 'grok-build', 'coding'),
    ('pixel-point/aval', 'aval', 'coding'),
    ('RockxyApp/Rockxy', 'Rockxy', 'coding'),
    ('darrylmorley/whatcable', 'whatcable', 'coding'),
    ('haydenbleasel/blume', 'blume', 'coding'),
    ('headroomlabs-ai/headroom', 'headroom', 'agents'),
    ('Retro-Diffusion/pixel-art-fixer', 'pixel-art-fixer', 'media'),
    ('theMackabu/ant', 'ant', 'coding'),
    ('joelbqz/writer-computer', 'writer-computer', 'agents'),
    ('openai/plugins', 'plugins', 'agents')
]

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

cards_added = 0

for repo_full, repo_name, cat in repos:
    repo_path = os.path.join(tools_dir, repo_name)
    
    if f'<!-- {repo_name} -->' in content or f'tools/{repo_name}/' in content:
        print(f'Card for {repo_name} already in index.html. Skipping HTML insertion.')
        already_in_html = True
    else:
        already_in_html = False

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

    if not os.path.exists(repo_path):
        print(f'\n--- Cloning {repo_full} into {repo_name} ---')
        os.system(f'git clone https://github.com/{repo_full}.git "{repo_path}"')
    else:
        print(f'\nRepo {repo_name} already exists in tools dir.')

    if not already_in_html:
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
        
        content = content.replace('<div class="cards-grid" id="cardsGrid">', '<div class="cards-grid" id="cardsGrid">\n\n' + card)
        cards_added += 1

if cards_added > 0:
    old_count_match = re.search(r'<p>(\d+) powerful open-source AI tools', content)
    if old_count_match:
        old_count = int(old_count_match.group(1))
        new_count = old_count + cards_added
        content = re.sub(r'<p>\d+ powerful open-source AI tools', f'<p>{new_count} powerful open-source AI tools', content)
        content = re.sub(r'<meta name="description" content="SupAgentic — \d+', f'<meta name="description" content="SupAgentic — {new_count}', content)
        content = re.sub(r'<div class="stat-value">\d+</div>', f'<div class="stat-value">{new_count}</div>', content, count=1)
        
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f'\nSuccessfully added {cards_added} apps to index.html and updated count to {new_count}.')
    else:
        print('\nCount not found')
else:
    print('\nNo new cards added to index.html.')
