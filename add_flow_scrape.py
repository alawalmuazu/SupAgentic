import re

html_path = r'c:\Users\OMEN\Documents\SupAgentic\index.html'

card = '''            <!-- flow-scrape -->
            <div class="card" data-c="blue" data-cat="automation" data-search="flow scrape automation scraper" onclick="window.open('tools/flow-scrape/','_blank')">
                <div class="card-header"><div class="card-icon">🚀</div><div><div class="card-title">flow-scrape</div><div class="card-category">Automation</div></div></div>
                <div class="card-desc">A highly customizable visual web scraper built with Next.js 14, PostgreSQL, Prisma, and React Flow.</div>
                <div class="card-meta"><span class="card-tag">TypeScript</span><span class="card-tag">Web Scraping</span><a class="card-link" href="tools/flow-scrape/" target="_blank" onclick="event.stopPropagation()">Open →</a></div>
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
    
    # insert right after <div class="cards-grid" id="cardsGrid">
    content = content.replace('<div class="cards-grid" id="cardsGrid">', '<div class="cards-grid" id="cardsGrid">\n\n' + card)
    
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Successfully added flow-scrape to index.html and updated count from {old_count} to {new_count}.')
else:
    print('Count not found')
