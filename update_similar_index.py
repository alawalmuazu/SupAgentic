import re
import os

repos = [
    {"name": "aider", "cat": "agents", "color": "blue", "desc": "Aider - AI pair programming in your terminal", "icon": "🚀"},
    {"name": "cline", "cat": "agents", "color": "blue", "desc": "Cline - Autonomous coding agent", "icon": "🚀"},
    {"name": "langchain", "cat": "agents", "color": "blue", "desc": "LangChain - Building applications with LLMs through composability", "icon": "🔗"},
    {"name": "AutoGPT", "cat": "agents", "color": "blue", "desc": "AutoGPT - An experimental open-source attempt to make GPT-4 fully autonomous", "icon": "🤖"},
    {"name": "mem0", "cat": "agents", "color": "blue", "desc": "Mem0 - The Memory layer for Personalized AI", "icon": "🧠"},
    {"name": "MemGPT", "cat": "agents", "color": "blue", "desc": "MemGPT - Teaching LLMs memory management", "icon": "🧠"},
    {"name": "awesome-ai-agents", "cat": "agents", "color": "blue", "desc": "Awesome AI Agents", "icon": "📋"},
    {"name": "awesome-langchain", "cat": "agents", "color": "blue", "desc": "Awesome LangChain", "icon": "📋"},
    {"name": "v0-chat", "cat": "coding", "color": "indigo", "desc": "v0-chat - Vercel v0 clone", "icon": "🎨"},
    {"name": "screenshot-to-code", "cat": "coding", "color": "indigo", "desc": "Drop in a screenshot and convert it to clean code", "icon": "🖼️"},
    {"name": "swarm", "cat": "agents", "color": "blue", "desc": "OpenAI Swarm - Educational framework exploring ergonomic, lightweight multi-agent orchestration", "icon": "🐝"},
    {"name": "autogen", "cat": "agents", "color": "blue", "desc": "AutoGen - A programming framework for agentic AI", "icon": "🤖"},
    {"name": "browser-use", "cat": "browser", "color": "teal", "desc": "Make websites accessible for AI agents", "icon": "🌐"},
    {"name": "skyvern", "cat": "browser", "color": "teal", "desc": "Automate browser-based workflows with LLMs and Computer Vision", "icon": "🌐"},
    {"name": "MeshCentral", "cat": "automation", "color": "cyan", "desc": "A complete computer management web site", "icon": "🛠️"},
    {"name": "rustdesk", "cat": "automation", "color": "cyan", "desc": "Open source virtual / remote desktop infrastructure", "icon": "🖥️"},
    {"name": "ansible", "cat": "automation", "color": "cyan", "desc": "Ansible is a radically simple IT automation platform", "icon": "⚙️"},
    {"name": "salt", "cat": "automation", "color": "cyan", "desc": "Software to automate the management and configuration of any infrastructure", "icon": "⚙️"},
    {"name": "chatwoot", "cat": "automation", "color": "cyan", "desc": "Open-source customer engagement suite", "icon": "💬"},
    {"name": "freescout", "cat": "automation", "color": "cyan", "desc": "FreeScout — Free self-hosted help desk & shared mailbox", "icon": "🎫"},
    {"name": "glpi", "cat": "automation", "color": "cyan", "desc": "GLPI is a Free Asset and IT Management Software package", "icon": "📦"},
    {"name": "InvenTree", "cat": "automation", "color": "cyan", "desc": "Open Source Inventory Management System", "icon": "📦"},
    {"name": "homebox", "cat": "automation", "color": "cyan", "desc": "Homebox is the inventory and organization system built for the Home User", "icon": "📦"},
    {"name": "erpnext", "cat": "automation", "color": "cyan", "desc": "Free and Open Source Enterprise Resource Planning (ERP)", "icon": "🏢"},
    {"name": "odoo", "cat": "automation", "color": "cyan", "desc": "Odoo. Open Source Apps To Grow Your Business", "icon": "🏢"},
    {"name": "invoiceninja", "cat": "automation", "color": "cyan", "desc": "A free, open-source invoice app", "icon": "💰"},
    {"name": "crater", "cat": "automation", "color": "cyan", "desc": "Open Source Invoicing Solution for Web & Mobile", "icon": "💰"},
    {"name": "community-skeleton", "cat": "automation", "color": "cyan", "desc": "UVdesk Community Helpdesk System", "icon": "🎫"},
    {"name": "ultralytics", "cat": "media", "color": "pink", "desc": "NEW - YOLOv8 in PyTorch", "icon": "👁️"},
    {"name": "opencv", "cat": "media", "color": "pink", "desc": "Open Source Computer Vision Library", "icon": "👁️"},
    {"name": "datasets", "cat": "media", "color": "pink", "desc": "Sign Language Processing Datasets", "icon": "🖐️"},
    {"name": "Retrieval-based-Voice-Conversion-WebUI", "cat": "voice", "color": "violet", "desc": "An easy-to-use Voice Conversion framework based on VITS", "icon": "🎙️"},
    {"name": "video-retalking", "cat": "media", "color": "pink", "desc": "VideoReTalking: Audio-based Lip Synchronization for Talking Head Video Editing", "icon": "🗣️"},
    {"name": "VideoCrafter", "cat": "media", "color": "pink", "desc": "VideoCrafter: A Toolkit for Text-to-Video Generation and Editing", "icon": "🎬"},
    {"name": "linkedIn_auto_jobs_applier_with_AI", "cat": "automation", "color": "amber", "desc": "AI LinkedIn Job Applier", "icon": "💼"},
    {"name": "cal.com", "cat": "automation", "color": "amber", "desc": "Scheduling infrastructure for absolutely everyone", "icon": "📅"},
    {"name": "raycast-extensions", "cat": "coding", "color": "indigo", "desc": "Everything you need to extend Raycast", "icon": "🔍"},
    {"name": "llama_index", "cat": "rag", "color": "amber", "desc": "LlamaIndex is a data framework for your LLM applications", "icon": "🦙"},
    {"name": "langgraph", "cat": "agents", "color": "blue", "desc": "Build resilient language agents as graphs", "icon": "🕸️"},
    {"name": "kong", "cat": "automation", "color": "red", "desc": "The Cloud-Native API Gateway", "icon": "🛣️"},
    {"name": "tyk", "cat": "automation", "color": "red", "desc": "Tyk Open Source API Gateway written in Go", "icon": "🛣️"},
    {"name": "awesome-chatgpt-prompts", "cat": "agents", "color": "blue", "desc": "Awesome ChatGPT Prompts", "icon": "💡"},
    {"name": "fabric", "cat": "agents", "color": "blue", "desc": "fabric is an open-source framework for augmenting humans using AI", "icon": "🧶"},
    {"name": "tree-sitter", "cat": "coding", "color": "indigo", "desc": "An incremental parsing system for programming tools", "icon": "🌳"}
]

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
