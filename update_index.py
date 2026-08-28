import re
import os

repos = [
    {"name": "Dive-into-Claude-Code", "cat": "agents", "color": "blue", "desc": "Research on Claude Code", "icon": "🚀"},
    {"name": "tacticalrmm", "cat": "automation", "color": "cyan", "desc": "Tactical RMM", "icon": "🛠️"},
    {"name": "NetLock-RMM", "cat": "automation", "color": "cyan", "desc": "NetLock RMM", "icon": "🛠️"},
    {"name": "breeze", "cat": "automation", "color": "cyan", "desc": "Breeze", "icon": "🌬️"},
    {"name": "peppermint", "cat": "automation", "color": "cyan", "desc": "Peppermint", "icon": "🍬"},
    {"name": "zammad", "cat": "automation", "color": "cyan", "desc": "Zammad", "icon": "🛠️"},
    {"name": "snipe-it", "cat": "automation", "color": "cyan", "desc": "Snipe-IT", "icon": "🎯"},
    {"name": "shelf.nu", "cat": "automation", "color": "cyan", "desc": "Shelf.nu", "icon": "📚"},
    {"name": "mapos", "cat": "automation", "color": "cyan", "desc": "MapOS", "icon": "🗺️"},
    {"name": "InvoicePlane", "cat": "automation", "color": "cyan", "desc": "InvoicePlane", "icon": "💰"},
    {"name": "tiket", "cat": "automation", "color": "cyan", "desc": "Tiket", "icon": "🎫"},
    {"name": "mediapipe", "cat": "media", "color": "pink", "desc": "MediaPipe", "icon": "🎥"},
    {"name": "fingerspelling-MediaPipeSVMNet", "cat": "media", "color": "pink", "desc": "Fingerspelling with MediaPipe SVM Net", "icon": "🖐️"},
    {"name": "LSTM_AUSLAN_Real_Time_FigerSpelling_Recognization", "cat": "media", "color": "pink", "desc": "LSTM AUSLAN Real-Time Fingerspelling Recognition", "icon": "🖐️"},
    {"name": "ASL-Finger-Spelling-To-Text", "cat": "media", "color": "pink", "desc": "ASL Finger Spelling To Text", "icon": "🖐️"},
    {"name": "seed-vc", "cat": "voice", "color": "violet", "desc": "Seed VC", "icon": "🎙️"},
    {"name": "ai-job-search", "cat": "automation", "color": "amber", "desc": "AI Job Search", "icon": "🔍"},
    {"name": "meetily", "cat": "automation", "color": "amber", "desc": "Meetily", "icon": "📅"},
    {"name": "CodexBar", "cat": "coding", "color": "indigo", "desc": "CodexBar", "icon": "💻"},
    {"name": "codex-plugin-cc", "cat": "coding", "color": "indigo", "desc": "Codex Plugin CC", "icon": "🔌"},
    {"name": "herdr", "cat": "agents", "color": "blue", "desc": "Herdr", "icon": "🐑"},
    {"name": "page-agent", "cat": "browser", "color": "teal", "desc": "Page Agent", "icon": "🌐"},
    {"name": "OmniRoute", "cat": "automation", "color": "red", "desc": "OmniRoute", "icon": "🛣️"},
    {"name": "claude-video", "cat": "media", "color": "pink", "desc": "Claude Video", "icon": "🎬"}
]

# Note: The user also listed these, but I checked and they are already in the dir (some are missing from HTML perhaps, but let's just add them all safely if they are not in HTML).
already_cloned_but_in_list = [
    {"name": "superpowers", "cat": "agents", "color": "blue", "desc": "superpowers", "icon": "🚀"},
    {"name": "claude-mem", "cat": "agents", "color": "blue", "desc": "claude-mem", "icon": "🚀"},
    {"name": "awesome-claude-code", "cat": "agents", "color": "blue", "desc": "awesome-claude-code", "icon": "🚀"},
    {"name": "ui-ux-pro-max-skill", "cat": "coding", "color": "indigo", "desc": "ui-ux-pro-max-skill", "icon": "🚀"},
    {"name": "strix", "cat": "coding", "color": "indigo", "desc": "strix", "icon": "🚀"},
    {"name": "PixelRAG", "cat": "rag", "color": "amber", "desc": "PixelRAG", "icon": "🚀"},
    {"name": "improve", "cat": "coding", "color": "indigo", "desc": "improve", "icon": "🚀"},
    {"name": "astryx", "cat": "coding", "color": "indigo", "desc": "astryx", "icon": "🚀"},
    {"name": "system_prompts_leaks", "cat": "agents", "color": "blue", "desc": "system_prompts_leaks", "icon": "🚀"}
]

repos.extend(already_cloned_but_in_list)

file_path = r"c:\Users\OMEN\Documents\SupAgentic\index.html"
with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

html_snippets = []
for repo in repos:
    if f'href="tools/{repo["name"]}/"' not in content:
        html = f'''            <div class="card" data-c="{repo["color"]}" data-cat="{repo["cat"]}" data-search="{repo["name"].replace("-", " ").lower()} {repo["cat"]} {repo["name"].lower()}" onclick="window.open('tools/{repo["name"]}/','_blank')">
                <div class="card-header"><div class="card-icon">{repo["icon"]}</div><div><div class="card-title">{repo["name"]}</div><div class="card-category">{repo["cat"].capitalize()}</div></div></div>
                <div class="card-desc">{repo["desc"]}</div>
                <div class="card-meta"><span class="card-tag">{repo["cat"]}</span><a class="card-link" href="tools/{repo["name"]}/" target="_blank" onclick="event.stopPropagation()">Open →</a></div>
            </div>'''
        html_snippets.append(html)

if html_snippets:
    new_html = "\n".join(html_snippets) + "\n        </div>\n\n        <!-- ═══ MCP SERVER ═══ -->"
    content = content.replace("</div>\n\n        <!-- ═══ MCP SERVER ═══ -->", new_html)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Added {len(html_snippets)} new repos to index.html")
else:
    print("No new repos to add.")
