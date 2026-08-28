import os
import subprocess
import re

repos = [
    "https://github.com/badrshs/Complete-Website-Downloader",
    "https://github.com/amirmushichge/tea-leaf-scroll-world",
    "https://github.com/bilawalsidhu/gods-eye-view",
    "https://github.com/mreflow/control-center",
    "https://github.com/coleam00/skills",
    "https://github.com/elder-plinius/T3MP3ST"
]

tools_dir = r'c:\Users\OMEN\Documents\SupAgentic\tools'
html_path = r'c:\Users\OMEN\Documents\SupAgentic\index.html'

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

added_count = 0
cards = ""

for repo in repos:
    repo_name = repo.split('/')[-1]
    repo_path = os.path.join(tools_dir, repo_name)
    
    if not os.path.exists(repo_path):
        print(f"Cloning {repo}...")
        subprocess.run(["git", "clone", repo], cwd=tools_dir)
    else:
        print(f"{repo_name} already exists.")
    
    if repo_name not in content:
        print(f"Adding {repo_name} to index.html...")
        card = f'''
            <!-- {repo_name} -->
            <div class="card" data-c="blue" data-cat="coding" data-search="{repo_name.lower()} coding" onclick="window.open('tools/{repo_name}/','_blank')">
                <div class="card-header"><div class="card-icon">🚀</div><div><div class="card-title">{repo_name}</div><div class="card-category">Coding</div></div></div>
                <div class="card-desc">{repo_name} repository</div>
                <div class="card-meta"><span class="card-tag">repo</span><a class="card-link" href="tools/{repo_name}/" target="_blank" onclick="event.stopPropagation()">Open →</a></div>
            </div>'''
        cards += card
        added_count += 1
    else:
        print(f"{repo_name} already in index.html.")

if added_count > 0:
    old_count_match = re.search(r'<p>(\d+) powerful open-source AI tools', content)
    if old_count_match:
        old_count = int(old_count_match.group(1))
        new_count = old_count + added_count
        
        content = content.replace(f'{old_count} powerful open-source AI tools', f'{new_count} powerful open-source AI tools')
        content = content.replace(f'<meta name="description" content="SupAgentic — {old_count}', f'<meta name="description" content="SupAgentic — {new_count}')
        content = content.replace(f'<div class="stat-value">{old_count}</div>', f'<div class="stat-value">{new_count}</div>')
        
        content = content.replace('<div class="cards-grid" id="cardsGrid">', '<div class="cards-grid" id="cardsGrid">\n' + cards)
        
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated index.html count from {old_count} to {new_count}")

subprocess.run(["git", "add", "."], cwd=r'c:\Users\OMEN\Documents\SupAgentic')
subprocess.run(["git", "commit", "-m", "Add new repos"], cwd=r'c:\Users\OMEN\Documents\SupAgentic')
subprocess.run(["git", "push"], cwd=r'c:\Users\OMEN\Documents\SupAgentic')
print("Pushed to github.")
