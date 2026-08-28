import re

html_path = r'c:\Users\OMEN\Documents\SupAgentic\index.html'

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

card_pattern = r'            <!-- flow-scrape -->\n            <div class="card" data-c="blue" data-cat="automation" data-search="flow scrape automation scraper" onclick="window\.open\(\'tools/flow-scrape/\',\'_blank\'\)">\n                <div class="card-header"><div class="card-icon">🚀</div><div><div class="card-title">flow-scrape</div><div class="card-category">Automation</div></div></div>\n                <div class="card-desc">A highly customizable visual web scraper built with Next\.js 14, PostgreSQL, Prisma, and React Flow\.</div>\n                <div class="card-meta"><span class="card-tag">TypeScript</span><span class="card-tag">Web Scraping</span><a class="card-link" href="tools/flow-scrape/" target="_blank" onclick="event\.stopPropagation\(\)">Open →</a></div>\n            </div>\n\n'

# Count occurrences
count = len(re.findall(r'<!-- flow-scrape -->', content))

if count > 1:
    # Replace all but one
    content = re.sub(card_pattern, '', content, count - 1)
    
    # Fix the global tool count back to 303
    old_count_match = re.search(r'<p>(\d+) powerful open-source AI tools', content)
    if old_count_match:
        old_count = int(old_count_match.group(1))
        content = content.replace(f'{old_count} powerful open-source AI tools', f'303 powerful open-source AI tools')
        content = content.replace(f'<meta name="description" content="SupAgentic — {old_count}', f'<meta name="description" content="SupAgentic — 303')
        content = content.replace(f'<div class="stat-value">{old_count}</div>', f'<div class="stat-value">303</div>')

    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Removed {count - 1} duplicate flow-scrape cards and fixed count to 303.')
else:
    print('No duplicates found.')
