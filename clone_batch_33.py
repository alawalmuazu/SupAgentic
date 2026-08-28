import urllib.request
import json
import subprocess
import os
import re
import time

repos = [
    'tt-a1i/archify',
    'simplex-chat/simplex-chat',
    'apple/container',
    'bitsandbytes-foundation/bitsandbytes',
    'temporalio/ui',
    'abundantbeing/hermes-browser-extension',
    'michaelshimeles/boring-computers',
    'MaximeRivest/riddle',
    'can1357/pon',
    'Shpigford/knockoff',
    'nexu-io/motion-anything',
    'JustVugg/colibri',
    'programmersd21/flow',
    'pillar-labs/sail-skill',
    'lucid-softworks/lumen',
    'NicholasSlattery/sony-head-tracker',
    'olemeyer/rocketplaneIO',
    'avifenesh/bw24',
    'oxbshw/watch-skill',
    'SmileLikeYe/agent-chief',
    'iyaja/llama-fs',
    'louislam/dockge',
    'karakeep-app/karakeep',
    'gitroomhq/postiz-app',
    'jlowin/fastmcp',
    'simon-p-j-r/LLM4Pentest',
    'pbakaus/impeccable',
    'nutlope/hallmark',
    'MadsLorentzen/ai-job-search',
    'wonderwhy-er/Desktop-Commander-MCP',
    'abseil/abseil-cpp',
    'iOfficeAI/OfficeCLI',
    'stablyai/orca',
    'TencentCloud/CubeSandbox',
    'ogulcancelik/herdr',
    'diegosouzapw/OmniRoute',
    'openai/codex-plugin-cc',
    'bradautomates/claude-video'
]

html_cards = []
tools_dir = r'c:\Users\OMEN\Documents\SupAgentic\tools'
html_path = r'c:\Users\OMEN\Documents\SupAgentic\index.html'

def fix_git_paths(repo_path):
    subprocess.run(['git', 'config', 'core.quotePath', 'false'], cwd=repo_path)
    try:
        out = subprocess.check_output(['git', 'ls-tree', '-r', 'HEAD', '--name-only'], cwd=repo_path)
        files = out.decode('utf-8').splitlines()
        bad_files = [f for f in files if ':' in f]
        if not bad_files:
            return
        for f in bad_files:
            subprocess.run(['git', 'rm', '--cached', f], cwd=repo_path)
        subprocess.run(['git', 'checkout', '.'], cwd=repo_path)
        for f in bad_files:
            good_f = f.replace(':', '-')
            good_path = os.path.join(repo_path, good_f)
            os.makedirs(os.path.dirname(good_path), exist_ok=True)
            content = subprocess.check_output(['git', 'show', f'HEAD:{f}'], cwd=repo_path)
            with open(good_path, 'wb') as fp:
                fp.write(content)
            subprocess.run(['git', 'add', good_f], cwd=repo_path)
        subprocess.run(['git', 'commit', '-m', 'Fix Windows paths'], cwd=repo_path)
    except Exception as e:
        print(f'Error fixing {repo_path}: {e}')

actual_added = 0

for r in repos:
    print(f'Processing {r}...')
    repo_url = f'https://github.com/{r}'
    repo_name = r.split('/')[1]
    repo_path = os.path.join(tools_dir, repo_name)
    
    # Clone if not exists
    if not os.path.exists(repo_path):
        try:
            subprocess.run(['git', 'clone', '--depth', '1', repo_url, repo_path], timeout=120)
            if os.path.exists(repo_path):
                fix_git_paths(repo_path)
            else:
                print(f'Failed to clone {repo_name}')
                continue
        except subprocess.TimeoutExpired:
            print(f'Clone timed out for {repo_name}')
            continue
        except Exception as e:
            print(f'Clone failed for {repo_name}: {e}')
            continue
    else:
        print(f'Repo {repo_name} already exists. Skipping clone.')
    
    # Get metadata
    req = urllib.request.Request(f'https://api.github.com/repos/{r}')
    req.add_header('User-Agent', 'Mozilla/5.0')
    try:
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())
        desc = data.get('description') or 'No description provided.'
        lang = data.get('language') or 'Unknown'
        topics = data.get('topics') or []
    except Exception as e:
        print(f'API failed for {r}: {e}')
        desc = 'No description provided.'
        lang = 'Unknown'
        topics = []
        time.sleep(1) # rate limit backoff
    
    actual_added += 1

    # Clean description for HTML
    desc = desc.replace('"', '&quot;').replace('<', '&lt;').replace('>', '&gt;')

    # Assign category based on topics or name
    cat = 'coding'
    if 'agent' in desc.lower() or 'agent' in r.lower(): cat = 'agents'
    elif 'rag' in desc.lower(): cat = 'rag'
    elif 'memory' in desc.lower(): cat = 'memory'
    elif 'security' in desc.lower(): cat = 'security'
    elif 'automation' in desc.lower(): cat = 'automation'
    elif 'chat' in desc.lower(): cat = 'serving'
    
    tags_html = f'<span class="card-tag">{lang}</span>'
    for t in topics[:2]:
        tags_html += f'<span class="card-tag">{t}</span>'
    
    card = f'''            <!-- {repo_name} -->
            <div class="card" data-c="blue" data-cat="{cat}" data-search="{repo_name.replace("-", " ")} {cat}" onclick="window.open('https://github.com/{r}','_blank')">
                <div class="card-header"><div class="card-icon">🚀</div><div><div class="card-title">{repo_name}</div><div class="card-category">{cat.title()}</div></div></div>
                <div class="card-desc">{desc}</div>
                <div class="card-meta">{tags_html}<a class="card-link" href="tools/{repo_name}/" target="_blank" onclick="event.stopPropagation()">Open →</a></div>
            </div>'''
    html_cards.append(card)

with open('new_cards.html', 'w', encoding='utf-8') as f:
    f.write('\n'.join(html_cards))

# Read index.html
with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

old_count_match = re.search(r'<p>(\d+) powerful open-source AI tools', content)
if old_count_match:
    old_count = int(old_count_match.group(1))
    new_count = old_count + actual_added
    content = content.replace(f'{old_count} powerful open-source AI tools', f'{new_count} powerful open-source AI tools')
    content = content.replace(f'<meta name="description" content="SupAgentic — {old_count}', f'<meta name="description" content="SupAgentic — {new_count}')
    content = content.replace(f'<div class="stat-value">{old_count}</div>', f'<div class="stat-value">{new_count}</div>')
    
    # insert right after <div class="cards-grid" id="cardsGrid">
    content = content.replace('<div class="cards-grid" id="cardsGrid">', '<div class="cards-grid" id="cardsGrid">\n\n' + '\n'.join(html_cards))
    
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Successfully added {actual_added} tools to index.html and updated count to {new_count}.')
else:
    print('Could not find tool count in index.html')
