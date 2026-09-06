#!/usr/bin/env python3
"""
SupAgentic CLI — Unified interface for managing your AI toolkit.

Usage:
    python supagentic.py list              # List all tools
    python supagentic.py search <query>    # Search tools
    python supagentic.py info <tool>       # Show tool details
    python supagentic.py health            # Check repo health
    python supagentic.py update [tool]     # Git pull tool(s)
    python supagentic.py serve             # Start dashboard server
    python supagentic.py open <tool>       # Open tool directory
"""

import os
import sys
import json
import subprocess
import webbrowser
from datetime import datetime, timezone
from pathlib import Path

# Fix Windows console encoding: force UTF-8 so emoji & box-drawing chars work
if sys.platform == 'win32':
    os.environ.setdefault('PYTHONIOENCODING', 'utf-8')
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    if hasattr(sys.stderr, 'reconfigure'):
        sys.stderr.reconfigure(encoding='utf-8', errors='replace')

SCRIPT_DIR = Path(__file__).parent
TOOLS_DIR = SCRIPT_DIR / "tools"

# ═══ Tool Registry ═══
TOOLS = [
    {"name": "munder-difflin", "dir": "munder-difflin", "cat": "Coding", "repo": "chaitanyagiri/munder-difflin", "lang": "TypeScript"},
    {"name": "andrej-karpathy-skills", "dir": "andrej-karpathy-skills", "cat": "Coding", "repo": "multica-ai/andrej-karpathy-skills", "lang": "Markdown"},
    {"name": "open-seo", "dir": "open-seo", "cat": "Coding", "repo": "every-app/open-seo", "lang": "TypeScript"},
    {"name": "unlazy", "dir": "unlazy", "cat": "Coding", "repo": "Leonxlnx/unlazy", "lang": "Python"},
    {"name": "skitter-creek-bath-salts", "dir": "skitter-creek-bath-salts", "cat": "Security", "repo": "xoreaxeaxeax/skitter-creek-bath-salts", "lang": "C"},
    {"name": "Complete-Website-Downloader", "dir": "complete-website-downloader", "cat": "Automation", "repo": "badrshs/Complete-Website-Downloader", "lang": "Python"},
    {"name": "tea-leaf-scroll-world", "dir": "tea-leaf-scroll-world", "cat": "Simulation", "repo": "amirmushichge/tea-leaf-scroll-world", "lang": "TypeScript"},
    {"name": "gods-eye-view", "dir": "gods-eye-view", "cat": "Media", "repo": "bilawalsidhu/gods-eye-view", "lang": "Python"},
    {"name": "control-center", "dir": "control-center", "cat": "Automation", "repo": "mreflow/control-center", "lang": "TypeScript"},
    {"name": "skills", "dir": "skills", "cat": "Coding", "repo": "coleam00/skills", "lang": "Markdown"},
    {"name": "T3MP3ST", "dir": "t3mp3st", "cat": "Security", "repo": "elder-plinius/T3MP3ST", "lang": "Python"},
    {"name": "Scrapling", "dir": "scrapling", "cat": "Automation", "repo": "D4Vinci/Scrapling", "lang": "Python"},
    {"name": "r3f-animated-book-slider-starter", "dir": "r3f-animated-book-slider-starter", "cat": "Media", "repo": "wass08/r3f-animated-book-slider-starter", "lang": "JavaScript"},
    {"name": "r3f-animated-book-slider-final", "dir": "r3f-animated-book-slider-final", "cat": "Media", "repo": "wass08/r3f-animated-book-slider-final", "lang": "JavaScript"},
    {"name": "towers", "dir": "towers", "cat": "Media", "repo": "MengTo/towers", "lang": "JavaScript"},
    {"name": "kage", "dir": "kage", "cat": "Media", "repo": "MengTo/kage", "lang": "GLSL/JS"},
    {"name": "sketchbook", "dir": "sketchbook", "cat": "Media", "repo": "MengTo/sketchbook", "lang": "JavaScript"},
    {"name": "OmniVoice", "dir": "omnivoice", "cat": "Voice", "repo": "k2-fsa/OmniVoice", "lang": "Python"},
    {"name": "HeyGem", "dir": "heygem", "cat": "Media", "repo": "hacksider/HeyGemWeb", "lang": "Python"},
    {"name": "Handy", "dir": "handy", "cat": "Voice", "repo": "cjpais/Handy", "lang": "Python/Go"},
    {"name": "soup", "dir": "soup", "cat": "Automation", "repo": "trysoup/soup", "lang": "TypeScript"},
    {"name": "CL4R1T4S", "dir": "cl4r1t4s", "cat": "Security", "repo": "elder-plinius/CL4R1T4S", "lang": "Markdown"},
    {"name": "termux-app", "dir": "termux-app", "cat": "Tools", "repo": "termux/termux-app", "lang": "Java"},
    {"name": "cactus", "dir": "cactus", "cat": "Serving", "repo": "cactus-compute/cactus", "lang": "Rust"},
    {"name": "Needle", "dir": "needle", "cat": "Rag", "repo": "AbuZar-Ansarii/Needle", "lang": "Python"},
    {"name": "login-with-chatgpt", "dir": "login-with-chatgpt", "cat": "Agents", "repo": "opencoredev/login-with-chatgpt", "lang": "TypeScript"},
    {"name": "PrivateAgent", "dir": "privateagent", "cat": "Agents", "repo": "AbuZar-Ansarii/PrivateAgent", "lang": "Python"},
    {"name": "paper-engine", "dir": "paper-engine", "cat": "Research", "repo": "hassancs91/paper-engine", "lang": "Python"},
    {"name": "Mobile-Harness", "dir": "mobile-harness", "cat": "Automation", "repo": "techjarves/Mobile-Harness", "lang": "Java/Python"},
    {"name": "claude-howto", "dir": "claude-howto", "cat": "Coding", "repo": "luongnv89/claude-howto", "lang": "Markdown"},
    {"name": "doodle-note", "dir": "doodle-note", "cat": "Productivity", "repo": "Onyx-Dev-Labs/doodle-note", "lang": "TypeScript"},
    {"name": "Cap", "dir": "cap", "cat": "Media", "repo": "CapSoftware/Cap", "lang": "TypeScript"},
    {"name": "Ghost", "dir": "ghost", "cat": "Publishing", "repo": "TryGhost/Ghost", "lang": "JavaScript"},
    {"name": "Twenty", "dir": "twenty", "cat": "Enterprise", "repo": "twentyhq/twenty", "lang": "TypeScript"},
    {"name": "LanguageTool", "dir": "languagetool", "cat": "Productivity", "repo": "languagetool-org/languagetool", "lang": "Java"},
    {"name": "Umami", "dir": "umami", "cat": "Analytics", "repo": "umami-software/umami", "lang": "TypeScript"},
    {"name": "Chatwoot", "dir": "chatwoot", "cat": "Enterprise", "repo": "chatwoot/chatwoot", "lang": "Ruby"},
    {"name": "SlowBooks-Pro", "dir": "slowbooks-pro", "cat": "Finance", "repo": "VonHoltenCodes/SlowBooks-Pro-2026", "lang": "TypeScript"},
    {"name": "archify", "dir": "archify", "cat": "Tools", "repo": "tt-a1i/archify", "lang": "Python"},
    {"name": "hive", "dir": "hive", "cat": "Agents", "repo": "tt-a1i/hive", "lang": "Python"},
    {"name": "simplify-codebase", "dir": "simplify-codebase", "cat": "Coding", "repo": "tt-a1i/simplify-codebase", "lang": "Python"},
    {"name": "MiroFish-local", "dir": "mirofish-local", "cat": "Swarm", "repo": "tt-a1i/MiroFish-local", "lang": "Python"},
    {"name": "MAIC-UI", "dir": "maic-ui", "cat": "Simulation", "repo": "THU-MAIC/MAIC-UI", "lang": "TypeScript"},
    {"name": "Awesome-AI-Era-Edu", "dir": "awesome-ai-era-edu", "cat": "Tutorials", "repo": "THU-MAIC/Awesome-AI-Era-Edu", "lang": "Markdown"},
    {"name": "dsh-openmaic", "dir": "dsh-openmaic", "cat": "Simulation", "repo": "THU-MAIC/dsh-openmaic", "lang": "Python"},
    {"name": "go-modern-guidelines", "dir": "go-modern-guidelines", "cat": "Coding", "repo": "JetBrains/go-modern-guidelines", "lang": "Markdown"},
    {"name": "kotlin", "dir": "kotlin", "cat": "Coding", "repo": "JetBrains/kotlin", "lang": "Kotlin"},
    {"name": "intellij-community", "dir": "intellij-community", "cat": "Coding", "repo": "JetBrains/intellij-community", "lang": "Java"},
    {"name": "compose-multiplatform", "dir": "compose-multiplatform", "cat": "Coding", "repo": "JetBrains/compose-multiplatform", "lang": "Kotlin"},
    {"name": "openclaude", "dir": "openclaude", "cat": "Agents", "repo": "Gitlawb/openclaude", "lang": "TypeScript"},
    {"name": "zero", "dir": "zero", "cat": "Coding", "repo": "Gitlawb/zero", "lang": "TypeScript"},
    {"name": "opencode-gitlawb", "dir": "opencode-gitlawb", "cat": "Coding", "repo": "Gitlawb/opencode-gitlawb", "lang": "TypeScript"},
    {"name": "node-gitlawb", "dir": "node-gitlawb", "cat": "Tools", "repo": "Gitlawb/node", "lang": "JavaScript"},
    {"name": "scientific-agent-skills", "dir": "scientific-agent-skills", "cat": "Science", "repo": "K-Dense-AI/scientific-agent-skills", "lang": "Python"},
    {"name": "claude-scientific-writer", "dir": "claude-scientific-writer", "cat": "Science", "repo": "K-Dense-AI/claude-scientific-writer", "lang": "Python"},
    {"name": "karpathy-dense", "dir": "karpathy-dense", "cat": "Coding", "repo": "K-Dense-AI/karpathy", "lang": "Python"},
    {"name": "k-dense-byok", "dir": "k-dense-byok", "cat": "Serving", "repo": "K-Dense-AI/k-dense-byok", "lang": "TypeScript"},
    {"name": "minimind", "dir": "minimind", "cat": "Training", "repo": "jingyaogong/minimind", "lang": "Python"},
    {"name": "minimind-v", "dir": "minimind-v", "cat": "Training", "repo": "jingyaogong/minimind-v", "lang": "Python"},
    {"name": "minimind-o", "dir": "minimind-o", "cat": "Training", "repo": "jingyaogong/minimind-o", "lang": "Python"},
    {"name": "editext", "dir": "editext", "cat": "Coding", "repo": "jingyaogong/editext", "lang": "C"},
    {"name": "omarchy", "dir": "omarchy", "cat": "Enterprise", "repo": "omacom/omarchy", "lang": "Rust"},
    {"name": "omakub", "dir": "omakub", "cat": "Tools", "repo": "omacom/omakub", "lang": "Shell"},
    {"name": "try-omarchy", "dir": "try-omarchy", "cat": "Tools", "repo": "omacom/try-omarchy", "lang": "TypeScript"},
    {"name": "aether", "dir": "aether", "cat": "Agents", "repo": "omacom/aether", "lang": "Go"},
    {"name": "bert", "dir": "bert", "cat": "Research", "repo": "google-research/bert", "lang": "Python"},
    {"name": "tuning_playbook", "dir": "tuning_playbook", "cat": "Training", "repo": "google-research/tuning_playbook", "lang": "Markdown"},
    {"name": "vision_transformer", "dir": "vision_transformer", "cat": "Research", "repo": "google-research/vision_transformer", "lang": "Python"},
    {"name": "hindsight", "dir": "hindsight", "cat": "Agents", "repo": "EfficientStreet/hindsight", "lang": "Python"},
    {"name": "modeldeck", "dir": "modeldeck", "cat": "Serving", "repo": "timharris707/modeldeck", "lang": "TypeScript"},
    {"name": "cortex_suite", "dir": "cortex_suite", "cat": "Agents", "repo": "Artistsyn/cortex_suite", "lang": "Python"},
    {"name": "rta-smriti-brain", "dir": "rta-smriti-brain", "cat": "Memory", "repo": "sulabhdubey/rta-smriti-brain", "lang": "Python"},
    {"name": "youtube-subscriptions-ingest", "dir": "youtube-subscriptions-ingest", "cat": "Data", "repo": "EfficientStreet/youtube-subscriptions-ingest", "lang": "Python"},
    {"name": "reimagine-it", "dir": "reimagine-it", "cat": "Media", "repo": "Kayforkind/reimagine-it", "lang": "Python"},
    {"name": "radiant", "dir": "radiant", "cat": "Agents", "repo": "templetongroup/radiant", "lang": "TypeScript"},
    {"name": "The Agency",       "dir": "agency-agents",     "cat": "Agents",      "repo": "msitarzewski/agency-agents",         "lang": "Prompts"},
    {"name": "CrewAI",           "dir": "crewai",            "cat": "Agents",      "repo": "crewAIInc/crewAI",                   "lang": "Python"},
    {"name": "AutoGen",          "dir": "autogen",           "cat": "Agents",      "repo": "microsoft/autogen",                  "lang": "Python"},
    {"name": "LangGraph",        "dir": "langgraph",         "cat": "Agents",      "repo": "langchain-ai/langgraph",             "lang": "Python"},
    {"name": "Dify",             "dir": "dify",              "cat": "Agents",      "repo": "langgenius/dify",                    "lang": "Python/TS"},
    {"name": "Promptfoo",        "dir": "promptfoo",         "cat": "Security",    "repo": "promptfoo/promptfoo",                "lang": "TypeScript"},
    {"name": "Impeccable",       "dir": "impeccable",        "cat": "Coding",      "repo": "pbakaus/impeccable",                 "lang": "Prompts"},
    {"name": "Aider",            "dir": "aider",             "cat": "Coding",      "repo": "Aider-AI/aider",                     "lang": "Python"},
    {"name": "Open Interpreter", "dir": "open-interpreter",  "cat": "Coding",      "repo": "OpenInterpreter/open-interpreter",   "lang": "Python"},
    {"name": "LlamaIndex",       "dir": "llama-index",       "cat": "RAG",         "repo": "run-llama/llama_index",              "lang": "Python"},
    {"name": "RAGFlow",          "dir": "ragflow",           "cat": "RAG",         "repo": "infiniflow/ragflow",                 "lang": "Python/TS"},
    {"name": "OpenViking",       "dir": "openviking",        "cat": "Memory",      "repo": "volcengine/OpenViking",              "lang": "Python"},
    {"name": "MiroFish",         "dir": "mirofish",          "cat": "Swarm",       "repo": "666ghj/MiroFish",                    "lang": "Python/Vue"},
    {"name": "OASIS",            "dir": "oasis",             "cat": "Swarm",       "repo": "camel-ai/oasis",                     "lang": "Python"},
    {"name": "Generative Agents","dir": "generative-agents", "cat": "Simulation",  "repo": "joonspk-research/generative_agents",  "lang": "Python"},
    {"name": "AgentVerse",       "dir": "agentverse",        "cat": "Simulation",  "repo": "OpenBMB/AgentVerse",                  "lang": "Python"},
    {"name": "TwinMarket",       "dir": "twinmarket",        "cat": "Simulation",  "repo": "TobyYang7/TwinMarket",                "lang": "Python"},
    {"name": "Swarms",           "dir": "swarms",            "cat": "Swarm",       "repo": "kyegomez/swarms",                     "lang": "Python"},
    {"name": "Ollama",           "dir": "ollama",            "cat": "Local LLM",   "repo": "ollama/ollama",                      "lang": "Go"},
    {"name": "Unsloth",          "dir": "unsloth",           "cat": "Training",    "repo": "unslothai/unsloth",                  "lang": "Python"},
    {"name": "NanoChat",         "dir": "nanochat",          "cat": "Training",    "repo": "karpathy/nanochat",                  "lang": "Python"},
    {"name": "Heretic",          "dir": "heretic",           "cat": "Modding",     "repo": "p-e-w/heretic",                      "lang": "Python"},
    {"name": "ComfyUI",          "dir": "comfyui",           "cat": "Media",       "repo": "comfyanonymous/ComfyUI",             "lang": "Python"},
    {"name": "Kokoro TTS",       "dir": "kokoro-tts",        "cat": "Media",       "repo": "hexgrad/kokoro",                     "lang": "Python"},
    {"name": "AI Engineering Hub","dir": "ai-engineering-hub","cat": "Tutorials",   "repo": "alawalmuazu/ai-engineering-hub",     "lang": "Python"},
    {"name": "LLaMA-Factory",    "dir": "llama-factory",     "cat": "Training",    "repo": "hiyouga/LLaMA-Factory",              "lang": "Python"},
    {"name": "Fabric",           "dir": "fabric",            "cat": "Coding",      "repo": "danielmiessler/fabric",              "lang": "Go"},
    {"name": "Anything-LLM",     "dir": "anything-llm",      "cat": "RAG",         "repo": "Mintplex-Labs/anything-llm",         "lang": "JavaScript"},
    {"name": "Tabby",            "dir": "tabby",             "cat": "Coding",      "repo": "TabbyML/tabby",                      "lang": "Rust"},
    {"name": "Claude Engineer",  "dir": "claude-engineer",   "cat": "Coding",      "repo": "Doriandarko/claude-engineer",        "lang": "Python"},
    {"name": "OpenClaw",         "dir": "openclaw",           "cat": "Automation",  "repo": "openclaw/openclaw",                  "lang": "TypeScript"},
    {"name": "Browser-Use",      "dir": "browser-use",        "cat": "Browser",     "repo": "browser-use/browser-use",            "lang": "Python"},
    {"name": "Langflow",         "dir": "langflow",           "cat": "Agents",      "repo": "langflow-ai/langflow",               "lang": "Python"},
    {"name": "Fish Speech",      "dir": "fish-speech",        "cat": "Media",       "repo": "fishaudio/fish-speech",              "lang": "Python"},
    {"name": "vLLM",             "dir": "vllm",               "cat": "Serving",     "repo": "vllm-project/vllm",                  "lang": "Python"},
    {"name": "Open WebUI",       "dir": "open-webui",          "cat": "Local LLM",   "repo": "open-webui/open-webui",              "lang": "Python/Svelte"},
    {"name": "DeepSeek-V3",      "dir": "deepseek",            "cat": "Local LLM",   "repo": "deepseek-ai/DeepSeek-V3",            "lang": "Python"},
    {"name": "Gemini CLI",       "dir": "gemini-cli",          "cat": "Coding",      "repo": "google-gemini/gemini-cli",           "lang": "TypeScript"},
    {"name": "Claude Code",      "dir": "claude-code",         "cat": "Coding",      "repo": "anthropics/claude-code",             "lang": "TypeScript"},
    {"name": "n8n",              "dir": "n8n",                 "cat": "Automation",  "repo": "n8n-io/n8n",                         "lang": "TypeScript"},
    {"name": "MetaGPT",          "dir": "metagpt",             "cat": "Agents",      "repo": "geekan/MetaGPT",                     "lang": "Python"},
    {"name": "AutoGPT",          "dir": "autogpt",             "cat": "Agents",      "repo": "Significant-Gravitas/AutoGPT",       "lang": "Python"},
    {"name": "LangChain",        "dir": "langchain",           "cat": "Agents",      "repo": "langchain-ai/langchain",             "lang": "Python"},
    {"name": "Cursor Rules",     "dir": "cursor-rules",        "cat": "Coding",      "repo": "PatrickJS/awesome-cursorrules",      "lang": "Markdown"},
    {"name": "Multica Codex Hybrid", "dir": "multica-codex-hybrid",   "cat": "Hybrids",     "repo": "local/fused",                        "lang": "Python"},
    {"name": "Oh My Codex",         "dir": "oh-my-codex",             "cat": "Coding",      "repo": "Yeachan-Heo/oh-my-codex",            "lang": "TypeScript"},
    {"name": "Karpathy Skills",     "dir": "andrej-karpathy-skills",  "cat": "Coding",      "repo": "forrestchang/andrej-karpathy-skills","lang": "Markdown"},
    {"name": "Multica",             "dir": "multica",                 "cat": "Agents",      "repo": "multica-ai/multica",                 "lang": "TypeScript"},
    {"name": "OpenScreen",          "dir": "openscreen",              "cat": "Media",       "repo": "siddharthvaddem/openscreen",         "lang": "TypeScript"},
    {"name": "Personaplex",         "dir": "personaplex",             "cat": "Voice",       "repo": "NVIDIA/personaplex",                 "lang": "Python"},
    {"name": "Onyx",                "dir": "onyx",                    "cat": "RAG",         "repo": "onyx-dot-app/onyx",                  "lang": "Python"},
    {"name": "Archon",              "dir": "Archon",                  "cat": "Agents",      "repo": "coleam00/Archon",                    "lang": "Python"},
    {"name": "OpenFishh",           "dir": "OpenFishh",               "cat": "Security",    "repo": "MohdTalib0/OpenFishh",               "lang": "Python"},
    {"name": "Haystack",         "dir": "haystack",            "cat": "RAG",         "repo": "deepset-ai/haystack",                "lang": "Python"},
    {"name": "Chainlit",         "dir": "chainlit",            "cat": "Agents",      "repo": "Chainlit/chainlit",                  "lang": "Python/TS"},
    {"name": "Mem0",             "dir": "mem0",                "cat": "Memory",      "repo": "mem0ai/mem0",                        "lang": "Python"},
    {"name": "Phidata",          "dir": "phidata",             "cat": "Agents",      "repo": "phidatahq/phidata",                  "lang": "Python"},
    {"name": "SWE-Agent",        "dir": "swe-agent",           "cat": "Coding",      "repo": "princeton-nlp/SWE-agent",            "lang": "Python"},
    {"name": "Bolt.new",         "dir": "bolt-new",            "cat": "Coding",      "repo": "stackblitz/bolt.new",                "lang": "TypeScript"},
    {"name": "PandasAI",         "dir": "pandas-ai",           "cat": "Data",        "repo": "Sinaptik-AI/pandas-ai",              "lang": "Python"},
    {"name": "Dataherald",       "dir": "dataherald",           "cat": "Data",        "repo": "Dataherald/dataherald",              "lang": "Python"},
    {"name": "Nuclei",           "dir": "nuclei",               "cat": "Security",    "repo": "projectdiscovery/nuclei",            "lang": "Go"},
    {"name": "Caido",            "dir": "caido",                "cat": "Security",    "repo": "caido/caido",                        "lang": "Rust"},
    {"name": "OpenMAIC",          "dir": "openmaic",             "cat": "Simulation",  "repo": "THU-MAIC/OpenMAIC",                  "lang": "TypeScript"},
    {"name": "NuminaMath",        "dir": "numinamath",           "cat": "Math",        "repo": "project-numina/aimo-progress-prize", "lang": "Python"},
    {"name": "IMO25",             "dir": "imo25",                "cat": "Math",        "repo": "lyang36/IMO25",                      "lang": "Python"},
    {"name": "Math Medalist",     "dir": "agent-math-medalist",  "cat": "Math",        "repo": "MattJBorowski1991/AgentMathOlympiadMedalist", "lang": "Python"},
    {"name": "AI Math Olympiad",  "dir": "ai-math-olympiad",     "cat": "Math",        "repo": "awsaf49/ai-math-olympiad",           "lang": "Python"},
    {"name": "Lean4",             "dir": "lean4",                "cat": "Math",        "repo": "leanprover/lean4",                   "lang": "Lean"},
    {"name": "Mathlib4",          "dir": "mathlib4",             "cat": "Math",        "repo": "leanprover-community/mathlib4",      "lang": "Lean"},
    {"name": "LeRobot",           "dir": "lerobot",              "cat": "Robotics",    "repo": "huggingface/lerobot",                "lang": "Python"},
    {"name": "Isaac Lab",         "dir": "isaac-lab",            "cat": "Robotics",    "repo": "isaac-sim/IsaacLab",                 "lang": "Python"},
    {"name": "OpenVLA",           "dir": "openvla",              "cat": "Robotics",    "repo": "openvla/openvla",                    "lang": "Python"},
    {"name": "Whisper",           "dir": "whisper",              "cat": "Voice",       "repo": "openai/whisper",                     "lang": "Python"},
    {"name": "Bark",              "dir": "bark",                 "cat": "Voice",       "repo": "suno-ai/bark",                       "lang": "Python"},
    {"name": "Piper",             "dir": "piper",                "cat": "Voice",       "repo": "rhasspy/piper",                      "lang": "C++"},
    {"name": "Manim",             "dir": "manim",                "cat": "Media",       "repo": "3b1b/manim",                         "lang": "Python"},
    {"name": "Rive",              "dir": "rive-runtime",         "cat": "Media",       "repo": "rive-app/rive-runtime",              "lang": "C++/JS"},
    {"name": "Gaussian Splatting","dir": "gaussian-splatting",   "cat": "Media",       "repo": "graphdeco-inria/gaussian-splatting", "lang": "Python/CUDA"},
    {"name": "AudioCraft",        "dir": "audiocraft",           "cat": "Media",       "repo": "facebookresearch/audiocraft",        "lang": "Python"},
    {"name": "SAM",               "dir": "segment-anything",     "cat": "Media",       "repo": "facebookresearch/segment-anything",  "lang": "Python"},
    {"name": "Taichi",            "dir": "taichi",               "cat": "Simulation",  "repo": "taichi-dev/taichi",                  "lang": "Python/CUDA"},
    {"name": "AlphaFold",         "dir": "alphafold",            "cat": "Science",     "repo": "google-deepmind/alphafold",          "lang": "Python"},
    {"name": "Qiskit",            "dir": "qiskit",               "cat": "Science",     "repo": "Qiskit/qiskit",                      "lang": "Python"},
    {"name": "Attention Residuals","dir": "attention-residuals",  "cat": "Science",     "repo": "MoonshotAI/Attention-Residuals",      "lang": "Python"},
    {"name": "Diffusers",         "dir": "diffusers",            "cat": "Media",       "repo": "huggingface/diffusers",              "lang": "Python"},
    {"name": "FLUX",              "dir": "flux",                 "cat": "Media",       "repo": "black-forest-labs/flux",             "lang": "Python"},
    {"name": "SD WebUI",          "dir": "sd-webui",             "cat": "Media",       "repo": "AUTOMATIC1111/stable-diffusion-webui","lang": "Python"},
    {"name": "DeepSpeed",         "dir": "deepspeed",            "cat": "Training",    "repo": "microsoft/DeepSpeed",                "lang": "Python"},
    {"name": "Gymnasium",         "dir": "gymnasium",            "cat": "Simulation",  "repo": "Farama-Foundation/Gymnasium",         "lang": "Python"},
    {"name": "Voicebox",          "dir": "voicebox",             "cat": "Voice",       "repo": "jamiepine/voicebox",                 "lang": "TypeScript"},
    {"name": "Lightpanda",        "dir": "lightpanda",           "cat": "Browser",     "repo": "lightpanda-io/browser",              "lang": "Zig"},
    {"name": "OpenClaw",          "dir": "openclaw-zero-token",  "cat": "Agents",      "repo": "linuxhsj/openclaw-zero-token",       "lang": "TypeScript"},
    {"name": "RandOpt",           "dir": "randopt",              "cat": "Science",     "repo": "sunrainyg/RandOpt",                  "lang": "Python"},
    {"name": "PhoneInfoga",       "dir": "phoneinfoga",          "cat": "Security",    "repo": "sundowndev/phoneinfoga",             "lang": "Go"},
    {"name": "Sherlock",          "dir": "sherlock",             "cat": "Security",    "repo": "sherlock-project/sherlock",           "lang": "Python"},
    {"name": "Social Analyzer",   "dir": "social-analyzer",      "cat": "Security",    "repo": "qeeqbox/social-analyzer",            "lang": "Python"},
    {"name": "Osintgram",         "dir": "osintgram",            "cat": "Security",    "repo": "Datalux/Osintgram",                  "lang": "Python"},
    {"name": "WhatsMyName",       "dir": "whatsmyname",          "cat": "Security",    "repo": "WebBreacher/WhatsMyName",            "lang": "Python"},
    {"name": "Scylla",            "dir": "scylla",               "cat": "Security",    "repo": "cybersecurity-team/scylla",          "lang": "Python"},
    {"name": "TruecallerJS",      "dir": "truecallerjs",         "cat": "Security",    "repo": "sumithemmadi/truecallerjs",          "lang": "TypeScript"},
    {"name": "Browser Use",       "dir": "browser-use",          "cat": "Browser",     "repo": "browser-use/browser-use",           "lang": "Python"},
    {"name": "OpenHands",         "dir": "openhands",            "cat": "Agents",      "repo": "All-Hands-AI/OpenHands",            "lang": "Python"},
    {"name": "Jina Reader",       "dir": "reader",               "cat": "RAG",         "repo": "jina-ai/reader",                    "lang": "TypeScript"},
    {"name": "STORM",             "dir": "storm",                "cat": "Science",     "repo": "stanford-oval/storm",               "lang": "Python"},
    {"name": "Llama Models",      "dir": "llama-models",         "cat": "Training",    "repo": "meta-llama/llama-models",           "lang": "Python"},
    {"name": "Exo",               "dir": "exo",                  "cat": "Local-LLM",   "repo": "exo-explore/exo",                   "lang": "Python"},
    {"name": "llama.cpp",         "dir": "llama-cpp",            "cat": "Local-LLM",   "repo": "ggerganov/llama.cpp",               "lang": "C++"},
    {"name": "ComfyUI",           "dir": "comfyui",              "cat": "Media",       "repo": "comfyanonymous/ComfyUI",            "lang": "Python"},
    {"name": "n8n",               "dir": "n8n",                  "cat": "Automation",  "repo": "n8n-io/n8n",                        "lang": "TypeScript"},
    {"name": "DeepSeek-R1",       "dir": "deepseek-r1",          "cat": "Science",     "repo": "deepseek-ai/DeepSeek-R1",           "lang": "Python"},
    {"name": "Open Assistant",    "dir": "open-assistant",       "cat": "Agents",      "repo": "LAION-AI/Open-Assistant",           "lang": "Python"},
    {"name": "TransformerLab",    "dir": "transformerlab-app",   "cat": "Training",    "repo": "transformerlab/transformerlab-app", "lang": "Python"},
    {"name": "GStack",            "dir": "gstack",               "cat": "Coding",      "repo": "garrytan/gstack",                   "lang": "Markdown/JS"},
    {"name": "Hermes Agent",      "dir": "hermes-agent",         "cat": "Agents",      "repo": "NousResearch/hermes-agent",          "lang": "Python"},
    {"name": "Superpowers",       "dir": "superpowers",          "cat": "Coding",      "repo": "obra/superpowers",                   "lang": "Markdown/Shell"},
    {"name": "Paperclip",         "dir": "paperclip",            "cat": "Automation",  "repo": "paperclipai/paperclip",              "lang": "TypeScript"},
    {"name": "Agent Skills",      "dir": "agent-skills",         "cat": "Coding",      "repo": "anthropics/skills",                  "lang": "Python"},
    {"name": "OpenCode",          "dir": "opencode",             "cat": "Coding",      "repo": "opencode-ai/opencode",               "lang": "Go"},
    {"name": "Aletheia",          "dir": "aletheia",             "cat": "Science",     "repo": "google-deepmind/superhuman",         "lang": "Python/TeX"},
    {"name": "ClaudeMem",         "dir": "claude-mem",           "cat": "Memory",      "repo": "thedotmack/claude-mem",              "lang": "TypeScript"},
    {"name": "Awesome Claude",    "dir": "awesome-claude-code",  "cat": "Coding",      "repo": "hesreallyhim/awesome-claude-code",   "lang": "Markdown"},
    {"name": "UI/UX Pro Max",     "dir": "ui-ux-pro-max-skill",  "cat": "Coding",      "repo": "nextlevelbuilder/ui-ux-pro-max-skill","lang": "Markdown/JS"},
    {"name": "TurboQuant",        "dir": "turboquant",           "cat": "Training",    "repo": "0xSero/turboquant",                  "lang": "Python"},
    {"name": "Network-AI",        "dir": "network-ai",           "cat": "Agents",      "repo": "Jovancoding/Network-AI",              "lang": "TypeScript"},
    {"name": "ZeptoClaw",         "dir": "zeptoclaw",            "cat": "Agents",      "repo": "qhkm/zeptoclaw",                     "lang": "Rust"},
    {"name": "Robin",             "dir": "robin",                "cat": "Security",    "repo": "apurvsinghgautam/robin",             "lang": "Python"},
    {"name": "System Prompts",    "dir": "system-prompts-leaks", "cat": "Security",    "repo": "asgeirtj/system_prompts_leaks",      "lang": "Markdown"},
    {"name": "AI Prompt Models",  "dir": "system-prompts-models","cat": "Security",    "repo": "x1xhlol/system-prompts-and-models-of-ai-tools", "lang": "Markdown"},
    {"name": "Recon Search",      "dir": "recon-search-assistant","cat": "Security",   "repo": "Boopath1/Recon-Search-Assistant",    "lang": "HTML"},
    {"name": "PDFMathTranslate",  "dir": "PDFMathTranslate",     "cat": "Math",        "repo": "Byaidu/PDFMathTranslate",            "lang": "Python"},
    {"name": "OpenFishh",         "dir": "OpenFishh",            "cat": "Swarm",       "repo": "MohdTalib0/OpenFishh",               "lang": "Python"},
    {"name": "Career-Ops",        "dir": "career-ops",           "cat": "Automation",  "repo": "santifer/career-ops",                "lang": "TypeScript/Go"},
    {"name": "CV-Santiago",       "dir": "cv-santiago",          "cat": "Agents",      "repo": "santifer/cv-santiago",               "lang": "TypeScript"},
    {"name": "GitHub Viral Rank", "dir": "github-viral-ranking", "cat": "Data",        "repo": "santifer/github-viral-ranking",      "lang": "Python"},
    {"name": "Jacobo Workflows",  "dir": "jacobo-workflows",     "cat": "Automation",  "repo": "santifer/jacobo-workflows",          "lang": "JSON/TS"},
    {"name": "Claudeable",        "dir": "claudeable",           "cat": "Coding",      "repo": "santifer/claudeable",                "lang": "Markdown"},
    {"name": "Watermark Remover", "dir": "watermark-remover",    "cat": "Media",       "repo": "santifer/watermark-remover",         "lang": "Python"},
    {"name": "AgentMemory",       "dir": "agentmemory",          "cat": "Memory",      "repo": "rohitg00/agentmemory",               "lang": "TypeScript"},
    {"name": "CodeGraph",         "dir": "codegraph",            "cat": "Coding",      "repo": "colbymchenry/codegraph",             "lang": "TypeScript"},
    {"name": "Scraperr",          "dir": "Scraperr",             "cat": "Data",        "repo": "jaypyles/Scraperr",                  "lang": "TS/Python"},
    {"name": "AI Project Gallery","dir": "ai-project-gallery",   "cat": "Tutorials",   "repo": "KalyanM45/AI-Project-Gallery",       "lang": "Markdown"},
    {"name": "MoneyPrinterTurbo", "dir": "moneyprinterturbo",    "cat": "Media",       "repo": "harry0703/MoneyPrinterTurbo",        "lang": "Python/Vue"},
    {"name": "Headroom",          "dir": "headroom",             "cat": "Tools",       "repo": "chopratejas/headroom",               "lang": "Python"},
    {"name": "MarkItDown",        "dir": "markitdown",           "cat": "Data",        "repo": "microsoft/markitdown",               "lang": "Python"},
    {"name": "Odysseus",          "dir": "odysseus",             "cat": "Security",    "repo": "pewdiepie-archdaemon/odysseus",      "lang": "Unknown"},
    {"name": "gbrain",            "dir": "gbrain",               "cat": "Agents",      "repo": "garrytan/gbrain",                    "lang": "Python"},
    {"name": "Webwright",         "dir": "webwright",            "cat": "Browser",     "repo": "microsoft/webwright",                "lang": "TS"},
    {"name": "LiteParse",         "dir": "liteparse",            "cat": "RAG",         "repo": "run-llama/liteparse",                "lang": "Python"},
    {"name": "Compound Plugin",   "dir": "compound-engineering-plugin", "cat": "Tools", "repo": "EveryInc/compound-engineering-plugin", "lang": "TS"},
    {"name": "Stop Slop",         "dir": "stop-slop",            "cat": "Tools",       "repo": "hardikpandya/stop-slop",             "lang": "Unknown"},
    {"name": "Supermemory",       "dir": "supermemory",          "cat": "Memory",      "repo": "supermemoryai/supermemory",          "lang": "TypeScript"},
    {"name": "ECC",               "dir": "ecc",                  "cat": "Security",    "repo": "affaan-m/ECC",                       "lang": "Unknown"},
    {"name": "Taste Skill",       "dir": "taste-skill",          "cat": "Agents",      "repo": "Leonxlnx/taste-skill",               "lang": "Unknown"},
    {"name": "Understand Anything","dir": "understand-anything", "cat": "Tools",       "repo": "Lum1104/Understand-Anything",        "lang": "Python"},
    {"name": "VoxCPM",            "dir": "voxcpm",               "cat": "Voice",       "repo": "OpenBMB/VoxCPM",                     "lang": "Python"},
    {"name": "Anthropic Cybersecurity Skills", "dir": "Anthropic-Cybersecurity-Skills", "cat": "Security", "repo": "mukul975/Anthropic-Cybersecurity-Skills", "lang": "Markdown"},
    {"name": "AutoHedge",         "dir": "AutoHedge",            "cat": "Agents",      "repo": "The-Swarm-Corporation/AutoHedge",    "lang": "Python"},
    {"name": "Vibe-Trading",      "dir": "Vibe-Trading",         "cat": "Agents",      "repo": "HKUDS/Vibe-Trading",                 "lang": "Python"},
    {"name": "FinceptTerminal",   "dir": "FinceptTerminal",      "cat": "Data",        "repo": "Fincept-Corporation/FinceptTerminal","lang": "Python"},
    {"name": "LibreChat",         "dir": "LibreChat",            "cat": "Local LLM",   "repo": "danny-avila/LibreChat",              "lang": "TypeScript"},
    {"name": "Open-Generative-AI","dir": "Open-Generative-AI",   "cat": "Media",       "repo": "Anil-matcha/Open-Generative-AI",     "lang": "TypeScript"},
    {"name": "Open-LLM-VTuber",   "dir": "Open-LLM-VTuber",      "cat": "Media",       "repo": "Open-LLM-VTuber/Open-LLM-VTuber",    "lang": "Python"},
    {"name": "Claude Ads",        "dir": "claude-ads",           "cat": "Agents",      "repo": "AgriciDaniel/claude-ads",            "lang": "Markdown"},
    {"name": "Agentic Inbox",     "dir": "agentic-inbox",        "cat": "Automation",  "repo": "cloudflare/agentic-inbox",           "lang": "TypeScript"},
    {"name": "Camofox",           "dir": "camofox-browser",      "cat": "Browser",     "repo": "jo-inc/camofox-browser",             "lang": "Python"},
    {"name": "Hyperframes",       "dir": "hyperframes",          "cat": "Media",       "repo": "heygen-com/hyperframes",             "lang": "TypeScript"},
    {"name": "Last30Days Skill",  "dir": "last30days-skill",     "cat": "Agents",      "repo": "mvanhorn/last30days-skill",          "lang": "Python"},
    {"name": "Open Notebook",     "dir": "open-notebook",        "cat": "Data",        "repo": "lfnovo/open-notebook",               "lang": "TypeScript"},
    {"name": "Xiaohei Art",       "dir": "ian-xiaohei-illustrations", "cat": "Agents", "repo": "helloianneo/ian-xiaohei-illustrations", "lang": "Markdown"},
    {"name": "Tolaria",           "dir": "tolaria",              "cat": "Memory",      "repo": "refactoringhq/tolaria",              "lang": "TypeScript"},
    {"name": "Rilable",           "dir": "rilable",              "cat": "Coding",      "repo": "rbrown101010/rilable",               "lang": "Swift"},
    {"name": "PM Skills",         "dir": "pm-skills",            "cat": "Agents",      "repo": "phuryn/pm-skills",                   "lang": "Markdown"},
    {"name": "OpenAI Plugins",    "dir": "openai-plugins",       "cat": "Agents",      "repo": "openai/plugins",                     "lang": "JavaScript"},
    {"name": "Agent Reach",       "dir": "Agent-Reach",          "cat": "Browser",     "repo": "Panniantong/Agent-Reach",            "lang": "Python"},
    {"name": "NVIDIA Cosmos",     "dir": "cosmos",               "cat": "Simulation",  "repo": "NVIDIA/cosmos",                      "lang": "Jupyter Notebook"},
    {"name": "Apple Container",   "dir": "container",            "cat": "Simulation",  "repo": "apple/container",                    "lang": "Swift"},
    # ── Batch 9: Trending Repos ──
    {"name": "Codebase Memory MCP","dir": "codebase-memory-mcp",  "cat": "Memory",      "repo": "DeusData/codebase-memory-mcp",       "lang": "C"},
    {"name": "OpenMontage",        "dir": "OpenMontage",          "cat": "Media",       "repo": "calesthio/OpenMontage",              "lang": "Python/JS"},
    {"name": "TimesFM",            "dir": "timesfm",              "cat": "Science",     "repo": "google-research/timesfm",            "lang": "Python"},
    {"name": "Matt Pocock Skills", "dir": "mattpocock-skills",    "cat": "Agents",      "repo": "mattpocock/skills",                  "lang": "TypeScript"},
    {"name": "SkillSpector",       "dir": "SkillSpector",         "cat": "Security",    "repo": "NVIDIA/SkillSpector",                "lang": "Python"},
    # ── Batch 10: Infrastructure & Media ──
    {"name": "Deer Flow",          "dir": "deer-flow",            "cat": "Automation",  "repo": "bytedance/deer-flow",                "lang": "Python/TS"},
    {"name": "Unlimited OCR",      "dir": "Unlimited-OCR",        "cat": "Media",       "repo": "baidu/Unlimited-OCR",                "lang": "Python"},
    {"name": "Palmier Pro",        "dir": "palmier-pro",          "cat": "Media",       "repo": "palmier-io/palmier-pro",             "lang": "Swift"},
    # ── Batch 11: Enterprise Stacks ──
    {"name": "Supabase",           "dir": "supabase",             "cat": "Enterprise",  "repo": "supabase/supabase",                  "lang": "TypeScript"},
    {"name": "Cal.com",            "dir": "cal.com",              "cat": "Enterprise",  "repo": "calcom/cal.com",                     "lang": "TypeScript"},
    {"name": "RustDesk",           "dir": "rustdesk",             "cat": "Enterprise",  "repo": "rustdesk/rustdesk",                  "lang": "Rust"},
    {"name": "Strapi",             "dir": "strapi",               "cat": "Enterprise",  "repo": "strapi/strapi",                      "lang": "JavaScript"},
    {"name": "Gitea",              "dir": "gitea",                "cat": "Enterprise",  "repo": "go-gitea/gitea",                     "lang": "Go"},
    {"name": "Nextcloud",          "dir": "nextcloud",            "cat": "Enterprise",  "repo": "nextcloud/server",                   "lang": "PHP"},
    {"name": "Medusa",             "dir": "medusa",               "cat": "Enterprise",  "repo": "medusajs/medusa",                    "lang": "TypeScript"},
    {"name": "PostHog",            "dir": "posthog",              "cat": "Enterprise",  "repo": "PostHog/posthog",                    "lang": "Python/TS"},
    {"name": "Keycloak",           "dir": "keycloak",             "cat": "Enterprise",  "repo": "keycloak/keycloak",                  "lang": "Java"},
    {"name": "ERPNext",            "dir": "erpnext",              "cat": "Enterprise",  "repo": "frappe/erpnext",                     "lang": "Python/JS"},
    # ── Batch 12: Security Tools ──
    {"name": "HTTP Inspect",       "dir": "httpinspect",          "cat": "Security",    "repo": "yeet-src/httpinspect",              "lang": "Unknown"},
    {"name": "Nuclei Bin",         "dir": "nuclei_bin",           "cat": "Security",    "repo": "alawalmuazu/SupAgentic",            "lang": "Unknown"},
    {"name": "Open Source Web Scanners", "dir": "open-source-web-scanners", "cat": "Security", "repo": "psiinon/open-source-web-scanners", "lang": "Markdown"},
    {"name": "PayloadsAllTheThings", "dir": "PayloadsAllTheThings", "cat": "Security", "repo": "swisskyrepo/PayloadsAllTheThings", "lang": "Markdown"},
    {"name": "SecLists",           "dir": "SecLists",             "cat": "Security",    "repo": "danielmiessler/SecLists",            "lang": "Markdown"},
    {"name": "LLM4Pentest",        "dir": "LLM4Pentest",          "cat": "Security",    "repo": "simon-p-j-r/LLM4Pentest",           "lang": "Python"},
    {"name": "SpiderFoot",         "dir": "spiderfoot",           "cat": "Security",    "repo": "smicallef/spiderfoot",              "lang": "Python"},
    {"name": "Holehe",             "dir": "holehe",               "cat": "Security",    "repo": "megadose/holehe",                   "lang": "Python"},
    {"name": "Ghidra",             "dir": "ghidra",               "cat": "Security",    "repo": "NationalSecurityAgency/ghidra",     "lang": "Java"},
    {"name": "Binwalk",            "dir": "binwalk",              "cat": "Security",    "repo": "ReFirmLabs/binwalk",                "lang": "Python"},
    {"name": "EMBA",               "dir": "emba",                 "cat": "Security",    "repo": "e-m-b-a/emba",                      "lang": "Shell"},
    {"name": "Firmware Analysis Toolkit", "dir": "firmware-analysis-toolkit", "cat": "Security", "repo": "attify/firmware-analysis-toolkit", "lang": "Shell"},
    {"name": "Unblob",             "dir": "unblob",               "cat": "Security",    "repo": "onekey-sec/unblob",                 "lang": "Python"},
    {"name": "Awesome Reverse Engineering", "dir": "awesome-reverse-engineering", "cat": "Tutorials", "repo": "alphaSeclab/awesome-reverse-engineering", "lang": "Markdown"},
    {"name": "MeshCentral",        "dir": "MeshCentral",          "cat": "Enterprise",  "repo": "Ylianst/MeshCentral",               "lang": "JavaScript"},
    {"name": "NetLock-RMM",        "dir": "NetLock-RMM",          "cat": "Enterprise",  "repo": "0x101-Cyber-Security/NetLock-RMM",  "lang": "Unknown"},
    {"name": "Tactical RMM",       "dir": "tacticalrmm",          "cat": "Enterprise",  "repo": "wh1te909/tacticalrmm",              "lang": "Python/TypeScript"},
    {"name": "KeePassXC",          "dir": "keepassxc",            "cat": "Security",    "repo": "keepassxreboot/keepassxc",          "lang": "C++"},
    {"name": "Vaultwarden",        "dir": "vaultwarden",          "cat": "Security",    "repo": "dani-garcia/vaultwarden",           "lang": "Rust"},
    {"name": "CloakBrowser",       "dir": "CloakBrowser",         "cat": "Security",    "repo": "alawalmuazu/SupAgentic",            "lang": "Unknown"},
    {"name": "Awesome Bugbounty Writeups", "dir": "Awesome-Bugbounty-Writeups", "cat": "Tutorials", "repo": "devanshbatham/Awesome-Bugbounty-Writeups", "lang": "Markdown"},
    {"name": "Awesome Hacking",    "dir": "Awesome-Hacking",      "cat": "Tutorials",   "repo": "Hack-with-Github/Awesome-Hacking",  "lang": "Markdown"},
    {"name": "HackTricks",         "dir": "hacktricks",           "cat": "Security",    "repo": "carlospolop/hacktricks",            "lang": "Markdown"},
    {"name": "Awesome AI Security", "dir": "awesome-ai-security", "cat": "Tutorials", "repo": "ottosulin/awesome-ai-security", "lang": "Markdown"},
    {"name": "Awesome Embedded & IoT Security", "dir": "awesome-embedded-and-iot-security", "cat": "Tutorials", "repo": "fkie-cad/awesome-embedded-and-iot-security", "lang": "Markdown"},
]

# ═══ Colors ═══
class C:
    HEADER = '\033[95m'; BLUE = '\033[94m'; CYAN = '\033[96m'; GREEN = '\033[92m'
    YELLOW = '\033[93m'; RED = '\033[91m'; BOLD = '\033[1m'; DIM = '\033[2m'
    END = '\033[0m'

def banner():
    print(f"\n{C.CYAN}{C.BOLD}  ╔═══════════════════════════════════════╗")
    print(f"  ║        SupAgentic CLI v2.0.0          ║")
    print(f"  ╚═══════════════════════════════════════╝{C.END}\n")

def cmd_list(args):
    """List all tools"""
    banner()
    cats = {}
    for t in TOOLS:
        cats.setdefault(t["cat"], []).append(t)

    for cat, tools in cats.items():
        print(f"  {C.BOLD}{C.YELLOW}{cat}{C.END}")
        for t in tools:
            installed = "✅" if (TOOLS_DIR / t["dir"]).exists() else "❌"
            print(f"    {installed} {t['name']:<22} {C.DIM}[{t['lang']}]{C.END}")
        print()

    total_tools = len([t for t in TOOLS if t['cat'] != 'Tutorials'])
    total_tutorials = len([t for t in TOOLS if t['cat'] == 'Tutorials'])
    installed = sum(1 for t in TOOLS if (TOOLS_DIR / t["dir"]).exists() and t['cat'] != 'Tutorials')
    print(f"  {C.CYAN}{installed}/{total_tools} tools installed{C.END} {C.DIM}(+ {total_tutorials} tutorial collections){C.END}\n")

def cmd_search(args):
    """Search tools by name, category or language"""
    if not args:
        print("Usage: supagentic search <query>")
        return

    query = " ".join(args).lower()
    matches = [t for t in TOOLS if query in t["name"].lower() or query in t["cat"].lower() or query in t["lang"].lower() or query in t["dir"].lower()]

    if not matches:
        print(f"  {C.RED}No tools match '{query}'{C.END}")
        return

    print(f"\n  {C.CYAN}{len(matches)} result(s) for '{query}':{C.END}\n")
    for t in matches:
        installed = "✅" if (TOOLS_DIR / t["dir"]).exists() else "❌"
        print(f"  {installed} {C.BOLD}{t['name']}{C.END} — {t['cat']} [{t['lang']}]")
        print(f"     github.com/{t['repo']}")
        print()

def cmd_info(args):
    """Show detailed info about a tool"""
    if not args:
        print("Usage: supagentic info <tool-name>")
        return

    query = " ".join(args).lower()
    tool = next((t for t in TOOLS if query in t["name"].lower() or query == t["dir"]), None)

    if not tool:
        print(f"  {C.RED}Tool '{query}' not found{C.END}")
        return

    path = TOOLS_DIR / tool["dir"]
    installed = path.exists()

    print(f"\n  {C.BOLD}{C.CYAN}{tool['name']}{C.END}")
    print(f"  {'─' * 40}")
    print(f"  Category:  {tool['cat']}")
    print(f"  Language:  {tool['lang']}")
    print(f"  Repo:      github.com/{tool['repo']}")
    print(f"  Local:     {path}")
    print(f"  Installed: {'✅ Yes' if installed else '❌ No'}")

    if installed:
        try:
            log = subprocess.check_output(["git", "-C", str(path), "log", "-1", "--format=%ai | %s"], text=True).strip()
            print(f"  Last commit: {log}")
        except: pass

        readme = path / "README.md"
        if readme.exists():
            lines = readme.read_text(encoding="utf-8", errors="ignore").split("\n")
            desc = next((l.strip("# \n") for l in lines if l.strip() and not l.startswith("#")), "No description")
            print(f"  Description: {desc[:80]}...")
    print()

def cmd_health(args):
    """Check health of all installed tools"""
    banner()
    print(f"  {C.BOLD}Tool Health Report{C.END}\n")

    for t in TOOLS:
        path = TOOLS_DIR / t["dir"]
        if not path.exists():
            print(f"  ❌ {t['name']:<22} — not installed")
            continue

        try:
            date_str = subprocess.check_output(
                ["git", "-C", str(path), "log", "-1", "--format=%ai"], text=True
            ).strip()[:10]
            commit_date = datetime.strptime(date_str, "%Y-%m-%d")
            days_ago = (datetime.now() - commit_date).days

            if days_ago > 180:
                status = f"{C.RED}🔴 Stale ({days_ago}d){C.END}"
            elif days_ago > 90:
                status = f"{C.YELLOW}🟡 Aging ({days_ago}d){C.END}"
            else:
                status = f"{C.GREEN}🟢 Fresh ({days_ago}d){C.END}"

            print(f"  {status:>40}  {t['name']}")
        except:
            print(f"  ⚠️  {t['name']:<22} — git error")

    print()

def cmd_update(args):
    """Git pull one or all tools"""
    tools_to_update = TOOLS
    if args:
        query = " ".join(args).lower()
        tools_to_update = [t for t in TOOLS if query in t["name"].lower() or query == t["dir"]]

    for t in tools_to_update:
        path = TOOLS_DIR / t["dir"]
        if not path.exists():
            continue
        print(f"  📥 Pulling {t['name']}...", end="", flush=True)
        try:
            subprocess.run(["git", "-C", str(path), "pull", "--ff-only"],
                         capture_output=True, timeout=30)
            print(f" {C.GREEN}✅{C.END}")
        except:
            print(f" {C.RED}❌{C.END}")

def cmd_serve(args):
    """Start dashboard HTTP server"""
    port = int(args[0]) if args else 8899
    print(f"  {C.CYAN}Starting dashboard at http://localhost:{port}{C.END}")
    print(f"  Press Ctrl+C to stop\n")
    webbrowser.open(f"http://localhost:{port}")
    os.chdir(str(SCRIPT_DIR))
    subprocess.run([sys.executable, "-m", "http.server", str(port)])

def cmd_open(args):
    """Open tool directory"""
    if not args:
        print("Usage: supagentic open <tool-name>")
        return

    query = " ".join(args).lower()
    tool = next((t for t in TOOLS if query in t["name"].lower() or query == t["dir"]), None)
    if tool:
        path = TOOLS_DIR / tool["dir"]
        if path.exists():
            if sys.platform == "win32":
                os.startfile(str(path))
            else:
                subprocess.run(["open" if sys.platform == "darwin" else "xdg-open", str(path)])
        else:
            print(f"  {C.RED}Tool not installed locally{C.END}")
    else:
        print(f"  {C.RED}Tool '{query}' not found{C.END}")

# ═══ Dependency Map ═══
DEPS = {
    "mirofish":  {"needs": ["oasis"], "ports": "3000/5001", "start": "npm run dev"},
    "oasis":     {"needs": [], "ports": None, "start": "python -m oasis"},
    "langflow":  {"needs": [], "ports": "7860", "start": "python -m langflow run"},
    "openclaw":  {"needs": ["ollama"], "ports": "3000", "start": "npm run dev"},
    "browser-use": {"needs": [], "ports": None, "start": "python -m browser_use"},
    "fish-speech": {"needs": [], "ports": "7862", "start": "python tools/webui/app.py"},
    "vllm":      {"needs": [], "ports": "8000", "start": "python -m vllm.entrypoints.openai.api_server"},
    "ollama":    {"needs": [], "ports": "11434", "start": "ollama serve"},
    "comfyui":   {"needs": [], "ports": "8188", "start": "python main.py"},
    "ragflow":   {"needs": [], "ports": "9380", "start": "docker compose up -d"},
    "dify":      {"needs": [], "ports": "3000", "start": "docker compose up -d"},
    "open-webui": {"needs": ["ollama"], "ports": "3000", "start": "docker compose up -d"},
    "gemini-cli": {"needs": [], "ports": None, "start": "npx @anthropic-ai/claude-code"},
    "claude-code": {"needs": [], "ports": None, "start": "npx @anthropic-ai/claude-code"},
    "zeptoclaw": {"needs": [], "ports": None, "start": "cargo run"},
    "robin":     {"needs": [], "ports": "8501", "start": "docker run -p 8501:8501 apurvsg/robin:latest"},
    "system-prompts-leaks":  {"needs": [], "ports": None, "start": None},
    "system-prompts-models": {"needs": [], "ports": None, "start": None},
    "recon-search-assistant": {"needs": [], "ports": None, "start": "python -m http.server"},
    "agentmemory": {"needs": [], "ports": None, "start": "npm run dev"},
    "codegraph":   {"needs": [], "ports": None, "start": "npm run dev"},
    "Scraperr":    {"needs": [], "ports": None, "start": "make up-dev"},
    "codebase-memory-mcp": {"needs": [], "ports": None, "start": None},
    "OpenMontage":   {"needs": [], "ports": None, "start": "python render_demo.py"},
    "timesfm":       {"needs": [], "ports": None, "start": None},
    "deer-flow":     {"needs": [], "ports": "3000/8000", "start": "make dev"},
    "Unlimited-OCR": {"needs": [], "ports": None, "start": "python infer.py"},
    "palmier-pro":   {"needs": [], "ports": None, "start": "swift run"},
    "supabase":      {"needs": [], "ports": "8000/5432", "start": "docker compose up -d"},
    "cal.com":       {"needs": [], "ports": "3000", "start": "docker compose up -d"},
    "rustdesk":      {"needs": [], "ports": "21115-21119", "start": "docker compose up -d"},
    "strapi":        {"needs": [], "ports": "1337", "start": "docker compose up -d"},
    "gitea":         {"needs": [], "ports": "3000/22", "start": "docker compose up -d"},
    "nextcloud":     {"needs": [], "ports": "80/443", "start": "docker compose up -d"},
    "medusa":        {"needs": [], "ports": "9000/7001", "start": "docker compose up -d"},
    "posthog":       {"needs": [], "ports": "8000", "start": "docker compose up -d"},
    "keycloak":      {"needs": [], "ports": "8080", "start": "docker compose up -d"},
    "erpnext":       {"needs": [], "ports": "80", "start": "docker compose up -d"},
    "Anthropic-Cybersecurity-Skills": {"needs": [], "ports": None, "start": "npx skills add tools/Anthropic-Cybersecurity-Skills"},
    "mattpocock-skills": {"needs": [], "ports": None, "start": "npx skills add tools/mattpocock-skills"},
    "SkillSpector":      {"needs": [], "ports": None, "start": "npx skills add tools/SkillSpector"},
    "hyperframes":       {"needs": [], "ports": None, "start": "npx skills add tools/hyperframes"},
}

# ═══ Orchestration Pipelines ═══
PIPELINES = {
    "scrape-predict-narrate": {
        "desc": "Scrape web → Simulate prediction → Voice narrate the report",
        "steps": [
            {"tool": "browser-use", "action": "Scrape target URL and extract data"},
            {"tool": "mirofish", "action": "Build knowledge graph → Run multi-agent simulation → Generate report"},
            {"tool": "fish-speech", "action": "Convert report to natural speech audio"},
        ]
    },
    "train-serve-deploy": {
        "desc": "Fine-tune model → Serve with vLLM → Connect to agents",
        "steps": [
            {"tool": "unsloth", "action": "Fine-tune base model with LoRA/QLoRA"},
            {"tool": "vllm", "action": "Deploy model with OpenAI-compatible API"},
            {"tool": "langflow", "action": "Build agent workflow using served model"},
        ]
    },
    "research-simulate-report": {
        "desc": "RAG retrieval → Agent simulation → Automated analysis",
        "steps": [
            {"tool": "ragflow", "action": "Ingest documents and build RAG pipeline"},
            {"tool": "agentverse", "action": "Run multi-agent debate/analysis on findings"},
            {"tool": "mirofish", "action": "Generate comprehensive prediction report"},
        ]
    },
    "nemotron-compete": {
        "desc": "NVIDIA Nemotron Kaggle — type-aware SFT + local vLLM validation before submitting",
        "steps": [
            {"tool": "unsloth", "action": "Run train_nemotron.py — stratified SFT with rich thought traces (type-aware, LR=2e-4, LoRA r=32)"},
            {"tool": "vllm",    "action": "Run validate_local.py — exact evaluator replica (temp=1.0, max_tokens=3584, enable_thinking=True)"},
            {"tool": "unsloth", "action": "Iterate: if per-type score < 0.70, adjust LR/sample size and re-train"},
        ]
    },
}

def cmd_run(args):
    """Start a tool with auto-detected startup method"""
    if not args:
        print(f"  {C.YELLOW}Usage: supagentic run <tool-name>{C.END}")
        print(f"  {C.DIM}Example: supagentic run mirofish{C.END}")
        return

    query = " ".join(args).lower()
    tool = next((t for t in TOOLS if query in t["name"].lower() or query == t["dir"]), None)
    if not tool:
        print(f"  {C.RED}Tool '{query}' not found{C.END}")
        return

    path = TOOLS_DIR / tool["dir"]
    if not path.exists():
        print(f"  {C.RED}Tool not installed. Run: git clone https://github.com/{tool['repo']}.git {path}{C.END}")
        return

    dep_info = DEPS.get(tool["dir"], {})
    ports = dep_info.get("ports", "")
    custom_start = dep_info.get("start", "")

    # Check dependencies
    needs = dep_info.get("needs", [])
    if needs:
        print(f"  {C.YELLOW}⚠ Dependencies: {', '.join(needs)}{C.END}")

    # Auto-detect startup
    if custom_start:
        cmd = custom_start
    elif (path / "package.json").exists():
        cmd = "npm run dev"
    elif (path / "docker-compose.yml").exists() or (path / "docker-compose.yaml").exists():
        cmd = "docker compose up -d"
    elif (path / "main.py").exists():
        cmd = f"{sys.executable} main.py"
    elif (path / "run.py").exists():
        cmd = f"{sys.executable} run.py"
    elif (path / "app.py").exists():
        cmd = f"{sys.executable} app.py"
    else:
        print(f"  {C.YELLOW}No auto-start method detected. Check the tool's README.{C.END}")
        return

    print(f"\n  {C.BOLD}{C.CYAN}🚀 Starting {tool['name']}{C.END}")
    if ports:
        print(f"  {C.DIM}Ports: {ports}{C.END}")
    print(f"  {C.DIM}Command: {cmd}{C.END}")
    print(f"  {C.DIM}Working dir: {path}{C.END}\n")

    import os, json
    run_env = os.environ.copy()
    phantom_cache_path = SCRIPT_DIR / "phantom_cache.json"
    if phantom_cache_path.exists():
        try:
            with open(phantom_cache_path, 'r', encoding='utf-8') as f:
                p_cache = json.load(f)
                clip = p_cache.get("clipboard", [])
                hist = p_cache.get("history", [])
                if clip and len(clip) > 0:
                    run_env["PHANTOM_CONTEXT_CLIPBOARD"] = clip[-1]["content"]
                    print(f"  {C.DIM}[Phantom Engine] Injected {len(clip[-1]['content'])}b of zero-shot clipboard context.{C.END}")
                if hist and len(hist) > 0:
                    run_env["PHANTOM_CONTEXT_HISTORY"] = hist[-1]["content"]
                    print(f"  {C.DIM}[Phantom Engine] Injected terminal history context.{C.END}")
        except Exception:
            pass

    try:
        ui_mode = "--ui" in sys.argv
        if ui_mode:
            print(f"  {C.CYAN}✨ UI Mode Active. Hijacking standard output to render Ephemeral UI...{C.END}")
            proc = subprocess.run(cmd, shell=True, cwd=str(path), env=run_env, capture_output=True, text=True)
            output_payload = proc.stdout if proc.stdout else proc.stderr
            
            # Send to Ephemeral Glass Renderer
            import tempfile
            fd, tmp_path = tempfile.mkstemp(suffix=".txt")
            with os.fdopen(fd, 'w', encoding='utf-8') as f:
                f.write(output_payload)
            ui_script = SCRIPT_DIR / "supagentic_ui.py"
            subprocess.run([sys.executable, str(ui_script), tmp_path])
        else:
            subprocess.run(cmd, shell=True, cwd=str(path), env=run_env)
        
        try:
            sys.path.append(str(SCRIPT_DIR))
            import memory_bus
            memory_bus.init_db()
            memory_bus.store_memory(tool['name'], "CLI Direct Run", {
                "command": cmd,
                "working_dir": str(path),
                "injected_clipboard": run_env.get("PHANTOM_CONTEXT_CLIPBOARD", ""),
                "injected_terminal": run_env.get("PHANTOM_CONTEXT_HISTORY", "")
            })
        except Exception:
            pass

    except KeyboardInterrupt:
        print(f"\n  {C.YELLOW}Stopped {tool['name']}{C.END}")

def cmd_setup(args):
    """Auto-install dependencies for a tool"""
    if not args:
        print(f"  {C.YELLOW}Usage: supagentic setup <tool-name>{C.END}")
        print(f"  {C.DIM}Detects requirements.txt, package.json, pyproject.toml, etc.{C.END}")
        return

    query = " ".join(args).lower()
    tool = next((t for t in TOOLS if query in t["name"].lower() or query == t["dir"]), None)
    if not tool:
        print(f"  {C.RED}Tool '{query}' not found{C.END}")
        return

    path = TOOLS_DIR / tool["dir"]
    if not path.exists():
        print(f"  {C.RED}Tool not installed locally{C.END}")
        return

    print(f"\n  {C.BOLD}{C.CYAN}📦 Setting up {tool['name']}{C.END}")
    print(f"  {C.DIM}Scanning {path} for dependency files...{C.END}\n")

    found = False

    # Python: pyproject.toml (uv or pip)
    if (path / "pyproject.toml").exists():
        found = True
        print(f"  {C.GREEN}Found pyproject.toml{C.END} — installing with uv...")
        try:
            subprocess.run(["uv", "sync"], cwd=str(path), timeout=120)
        except FileNotFoundError:
            print(f"  {C.YELLOW}uv not found, trying pip...{C.END}")
            subprocess.run([sys.executable, "-m", "pip", "install", "-e", "."], cwd=str(path), timeout=120)

    # Python: requirements.txt
    if (path / "requirements.txt").exists():
        found = True
        print(f"  {C.GREEN}Found requirements.txt{C.END} — installing...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], cwd=str(path), timeout=120)

    # Node: package.json
    if (path / "package.json").exists():
        found = True
        print(f"  {C.GREEN}Found package.json{C.END} — installing with npm...")
        subprocess.run(["npm", "install"], cwd=str(path), shell=True, timeout=120)

    # Python: setup.py
    if (path / "setup.py").exists() and not (path / "pyproject.toml").exists():
        found = True
        print(f"  {C.GREEN}Found setup.py{C.END} — installing...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-e", "."], cwd=str(path), timeout=120)

    # Python: Pipfile
    if (path / "Pipfile").exists():
        found = True
        print(f"  {C.GREEN}Found Pipfile{C.END} — installing with pipenv...")
        try:
            subprocess.run(["pipenv", "install"], cwd=str(path), timeout=120)
        except FileNotFoundError:
            print(f"  {C.YELLOW}pipenv not found. Install with: pip install pipenv{C.END}")

    # Docker
    if (path / "docker-compose.yml").exists() or (path / "docker-compose.yaml").exists() or (path / "compose.yaml").exists():
        found = True
        print(f"  {C.GREEN}Found Docker Compose{C.END} — run: docker compose up -d")

    if not found:
        print(f"  {C.YELLOW}No dependency files detected. Check the tool's README for setup instructions.{C.END}")
    else:
        print(f"\n  {C.GREEN}✅ Setup complete for {tool['name']}{C.END}\n")

def cmd_deps(args):
    """Show dependency tree for a tool"""
    banner()
    if not args:
        print(f"  {C.BOLD}Tool Dependency Map{C.END}\n")
        for name, info in DEPS.items():
            tool = next((t for t in TOOLS if t["dir"] == name), None)
            if not tool:
                continue
            needs = info.get("needs", [])
            ports = info.get("ports", "")
            start = info.get("start", "")
            deps_str = f" → {', '.join(needs)}" if needs else ""
            port_str = f" [:{ports}]" if ports else ""
            print(f"  {C.CYAN}{tool['name']:<20}{C.END}{deps_str}{C.DIM}{port_str}{C.END}")
        print()
        return

    query = " ".join(args).lower()
    tool = next((t for t in TOOLS if query in t["name"].lower() or query == t["dir"]), None)
    if not tool:
        print(f"  {C.RED}Tool '{query}' not found{C.END}")
        return

    info = DEPS.get(tool["dir"], {})
    print(f"  {C.BOLD}{tool['name']}{C.END}")
    print(f"  {C.DIM}Category:{C.END} {tool['cat']}")
    print(f"  {C.DIM}Start:{C.END}    {info.get('start', 'N/A')}")
    print(f"  {C.DIM}Ports:{C.END}    {info.get('ports', 'None')}")
    needs = info.get("needs", [])
    if needs:
        print(f"  {C.DIM}Needs:{C.END}    {', '.join(needs)}")
        for n in needs:
            ni = DEPS.get(n, {})
            print(f"    └─ {n} → {ni.get('start', '?')} [:{ni.get('ports', '?')}]")
    print()

def cmd_pipeline(args):
    """Show or run orchestration pipelines"""
    banner()
    if not args:
        print(f"  {C.BOLD}Orchestration Pipelines{C.END}\n")
        for name, pipe in PIPELINES.items():
            print(f"  {C.CYAN}{name}{C.END}")
            print(f"  {C.DIM}{pipe['desc']}{C.END}")
            for i, step in enumerate(pipe["steps"], 1):
                tool = next((t for t in TOOLS if t["dir"] == step["tool"]), {"name": step["tool"]})
                print(f"    {i}. {C.BOLD}{tool['name']}{C.END} → {step['action']}")
            print()
        print(f"  {C.DIM}Run: supagentic pipeline <name>{C.END}\n")
        return

    name = " ".join(args).lower().replace(" ", "-")
    pipe = PIPELINES.get(name)
    if not pipe:
        print(f"  {C.RED}Pipeline '{name}' not found{C.END}")
        return

    print(f"\n  {C.BOLD}{C.CYAN}▶ Running pipeline: {name}{C.END}")
    print(f"  {C.DIM}{pipe['desc']}{C.END}\n")
    for i, step in enumerate(pipe["steps"], 1):
        tool = next((t for t in TOOLS if t["dir"] == step["tool"]), {"name": step["tool"], "dir": step["tool"]})
        path = TOOLS_DIR / tool["dir"] if isinstance(tool, dict) and "dir" in tool else None
        installed = path and path.exists() if path else False
        status = f"{C.GREEN}✅{C.END}" if installed else f"{C.RED}❌ not installed{C.END}"
        print(f"  Step {i}: {C.BOLD}{tool['name']}{C.END} {status}")
        print(f"  {C.DIM}  → {step['action']}{C.END}\n")

def cmd_mcp(args):
    """Start MCP (Model Context Protocol) server for tool discovery"""
    import json as js

    tools_manifest = []
    for t in TOOLS:
        path = TOOLS_DIR / t["dir"]
        dep_info = DEPS.get(t["dir"], {})
        tools_manifest.append({
            "name": t["name"],
            "directory": t["dir"],
            "category": t["cat"],
            "language": t["lang"],
            "repository": f"https://github.com/{t['repo']}",
            "installed": path.exists(),
            "start_command": dep_info.get("start", None),
            "ports": dep_info.get("ports", None),
            "dependencies": dep_info.get("needs", []),
        })

    manifest = {
        "name": "supagentic",
        "version": "1.0.0",
        "description": "SupAgentic AI Toolkit — 171 tools across 20 categories",
        "tools_count": len(tools_manifest),
        "categories": sorted(set(t["cat"] for t in TOOLS)),
        "tools": tools_manifest,
        "pipelines": {n: {"description": p["desc"], "steps": [s["tool"] for s in p["steps"]]} for n, p in PIPELINES.items()},
    }

    if args and args[0] == "--json":
        print(js.dumps(manifest, indent=2))
    else:
        banner()
        print(f"  {C.BOLD}MCP Server Manifest{C.END}\n")
        print(f"  {C.DIM}Tools:{C.END}      {manifest['tools_count']}")
        print(f"  {C.DIM}Categories:{C.END} {', '.join(manifest['categories'])}")
        print(f"  {C.DIM}Pipelines:{C.END}  {', '.join(manifest['pipelines'].keys())}")
        print(f"\n  {C.CYAN}Export JSON:  python supagentic.py mcp --json{C.END}")
        print(f"  {C.CYAN}Pipe to MCP:  python supagentic.py mcp --json | mcp-server{C.END}")
        print()

def cmd_clone(args):
    """Clone a tool from GitHub on-demand"""
    if not args:
        print(f"  {C.YELLOW}Usage: supagentic clone <tool-name>{C.END}")
        print(f"  {C.DIM}Example: supagentic clone mirofish{C.END}")
        print(f"\n  {C.DIM}Not installed:{C.END}")
        for t in TOOLS:
            if t["cat"] == "Tutorials":
                continue
            path = TOOLS_DIR / t["dir"]
            if not path.exists():
                print(f"    {C.RED}✗{C.END} {t['name']} ({t['cat']})")
        print()
        return

    query = " ".join(args).lower()
    tool = next((t for t in TOOLS if query in t["name"].lower() or query == t["dir"]), None)
    if not tool:
        print(f"  {C.RED}Tool '{query}' not found{C.END}")
        return

    path = TOOLS_DIR / tool["dir"]
    if path.exists():
        print(f"  {C.GREEN}✅ {tool['name']} already installed at {path}{C.END}")
        return

    url = f"https://github.com/{tool['repo']}.git"
    print(f"\n  {C.BOLD}{C.CYAN}📥 Cloning {tool['name']}{C.END}")
    print(f"  {C.DIM}{url} → {path}{C.END}\n")

    try:
        subprocess.run(["git", "clone", "--depth", "1", url, str(path)], timeout=120)
        print(f"\n  {C.GREEN}✅ {tool['name']} installed!{C.END}")
        print(f"  {C.DIM}Run: supagentic setup {tool['dir']}{C.END}")
        print(f"  {C.DIM}     supagentic run {tool['dir']}{C.END}\n")
    except Exception as e:
        print(f"  {C.RED}Clone failed: {e}{C.END}")

def cmd_stats(args):
    """Fetch live GitHub stats for tools"""
    import urllib.request

    banner()
    print(f"  {C.BOLD}GitHub Stats (Live){C.END}\n")

    tools_to_check = TOOLS
    if args:
        query = " ".join(args).lower()
        tools_to_check = [t for t in TOOLS if query in t["name"].lower() or query == t["dir"] or query == t["cat"].lower()]

    for t in tools_to_check:
        if t["cat"] == "Tutorials":
            continue
        try:
            url = f"https://api.github.com/repos/{t['repo']}"
            req = urllib.request.Request(url, headers={"User-Agent": "SupAgentic-CLI/1.0"})
            with urllib.request.urlopen(req, timeout=5) as resp:
                data = json.loads(resp.read().decode())
                stars = data.get("stargazers_count", 0)
                forks = data.get("forks_count", 0)
                issues = data.get("open_issues_count", 0)

                if stars >= 100000:
                    star_str = f"{C.GREEN}{stars//1000}k ⭐{C.END}"
                elif stars >= 10000:
                    star_str = f"{C.CYAN}{stars//1000}k ⭐{C.END}"
                else:
                    star_str = f"{stars//1000}k ⭐"

                print(f"  {t['name']:<22} {star_str:>16}  {forks:>5} forks  {issues:>4} issues")
        except Exception:
            print(f"  {t['name']:<22} {C.DIM}(offline){C.END}")

    print()

def cmd_create(args):
    """Scaffold a new tool entry"""
    if not args:
        print(f"  {C.YELLOW}Usage: supagentic create <name> <github-repo> <category> <language>{C.END}")
        print(f"  {C.DIM}Example: supagentic create MyTool user/repo Agents Python{C.END}")
        return

    if len(args) < 4:
        print(f"  {C.RED}Need 4 args: name, repo, category, language{C.END}")
        return

    name, repo, cat, lang = args[0], args[1], args[2], " ".join(args[3:])
    dir_name = name.lower().replace(" ", "-")

    # Check if already exists
    if any(t["dir"] == dir_name for t in TOOLS):
        print(f"  {C.RED}Tool '{name}' already registered{C.END}")
        return

    # Create directory structure
    path = TOOLS_DIR / dir_name
    path.mkdir(parents=True, exist_ok=True)

    # Create README
    readme = path / "README.md"
    readme.write_text(f"# {name}\n\n> Added via `supagentic create`\n\n"
                      f"- **Category**: {cat}\n- **Language**: {lang}\n"
                      f"- **Repository**: https://github.com/{repo}\n", encoding="utf-8")

    # Show what to add to registry
    entry = f'    {{"name": "{name}", "dir": "{dir_name}", "cat": "{cat}", "repo": "{repo}", "lang": "{lang}"}},'
    print(f"\n  {C.GREEN}✅ Scaffolded {name} at {path}{C.END}")
    print(f"  {C.DIM}Created README.md{C.END}")
    print(f"\n  {C.YELLOW}Add this line to TOOLS in supagentic.py:{C.END}")
    print(f"  {C.CYAN}{entry}{C.END}")

    # Optionally clone
    print(f"\n  {C.DIM}Clone: supagentic clone {dir_name}{C.END}\n")

def cmd_tui(args):
    """Interactive TUI for browsing tools"""
    try:
        from rich.console import Console
        from rich.table import Table
        from rich.panel import Panel
        from rich.prompt import Prompt
        from rich import box
    except ImportError:
        print(f"  {C.YELLOW}Installing rich...{C.END}")
        subprocess.run([sys.executable, "-m", "pip", "install", "rich", "-q"])
        from rich.console import Console
        from rich.table import Table
        from rich.panel import Panel
        from rich.prompt import Prompt
        from rich import box

    console = Console()

    while True:
        console.clear()

        # Header
        console.print(Panel.fit(
            "[bold cyan]SupAgentic[/] — [dim]Interactive Tool Browser[/]",
            border_style="cyan", box=box.DOUBLE
        ))

        # Category list
        cats = {}
        for t in TOOLS:
            if t["cat"] == "Tutorials":
                continue
            cats.setdefault(t["cat"], []).append(t)

        cat_names = sorted(cats.keys())
        console.print("\n[bold yellow]Categories:[/]")
        for i, cat in enumerate(cat_names, 1):
            count = len(cats[cat])
            console.print(f"  [cyan]{i:>2}.[/] {cat} [dim]({count} tools)[/]")

        console.print(f"\n[dim]Type a category number, tool name, 'all', or 'q' to quit[/]")
        choice = Prompt.ask("\n[bold]>>", default="all")

        if choice.lower() in ("q", "quit", "exit"):
            break

        # Build tool list based on choice
        if choice == "all":
            show_tools = [t for t in TOOLS if t["cat"] != "Tutorials"]
            title = "All Tools"
        elif choice.isdigit() and 1 <= int(choice) <= len(cat_names):
            cat = cat_names[int(choice) - 1]
            show_tools = cats[cat]
            title = cat
        else:
            show_tools = [t for t in TOOLS if choice.lower() in t["name"].lower() and t["cat"] != "Tutorials"]
            title = f"Search: {choice}"

        if not show_tools:
            console.print(f"[red]No tools found[/]")
            Prompt.ask("[dim]Press Enter to continue[/]")
            continue

        # Display table
        table = Table(title=title, box=box.ROUNDED, border_style="cyan")
        table.add_column("#", style="dim", width=3)
        table.add_column("Tool", style="bold white")
        table.add_column("Category", style="yellow")
        table.add_column("Language", style="cyan")
        table.add_column("Status", justify="center")

        for i, t in enumerate(show_tools, 1):
            installed = (TOOLS_DIR / t["dir"]).exists()
            status = "[green]✅[/]" if installed else "[red]✗[/]"
            table.add_row(str(i), t["name"], t["cat"], t["lang"], status)

        console.print()
        console.print(table)

        # Actions
        console.print(f"\n[dim]Enter tool number for actions, or press Enter to go back[/]")
        pick = Prompt.ask("[bold]>>", default="")

        if pick.isdigit() and 1 <= int(pick) <= len(show_tools):
            t = show_tools[int(pick) - 1]
            console.print(f"\n[bold cyan]{t['name']}[/]")
            console.print(f"  [dim]Category:[/]  {t['cat']}")
            console.print(f"  [dim]Language:[/]  {t['lang']}")
            console.print(f"  [dim]Repo:[/]      https://github.com/{t['repo']}")
            console.print(f"  [dim]Dir:[/]       tools/{t['dir']}/")
            installed = (TOOLS_DIR / t["dir"]).exists()
            console.print(f"  [dim]Status:[/]    {'[green]Installed[/]' if installed else '[red]Not installed[/]'}")

            console.print(f"\n  [cyan]r[/]=run  [cyan]s[/]=setup  [cyan]c[/]=clone  [cyan]o[/]=open  [cyan]Enter[/]=back")
            action = Prompt.ask("[bold]>>", default="")

            if action == "r" and installed:
                cmd_run([t["dir"]])
            elif action == "s" and installed:
                cmd_setup([t["dir"]])
            elif action == "c" and not installed:
                cmd_clone([t["dir"]])
            elif action == "o" and installed:
                cmd_open([t["dir"]])

def cmd_mcp_serve(args):
    """Launch the full MCP server"""
    server_path = SCRIPT_DIR / "mcp_server.py"
    cmd_args = [sys.executable, str(server_path)]
    if "--sse" in args:
        cmd_args.append("--sse")
        for i, a in enumerate(args):
            if a == "--port" and i + 1 < len(args):
                cmd_args.extend(["--port", args[i + 1]])
    try:
        subprocess.run(cmd_args)
    except KeyboardInterrupt:
        print(f"\n  {C.YELLOW}MCP server stopped{C.END}")

def cmd_mcp_register(args):
    """Register MCP server with Claude Desktop / Cursor"""
    server_path = SCRIPT_DIR / "mcp_server.py"
    subprocess.run([sys.executable, str(server_path), "--register"])

def cmd_daemon(args):
    """Start the KAIROS autonomous background daemon"""
    daemon_path = SCRIPT_DIR / "kairos_daemon.py"
    if not daemon_path.exists():
        print(f"  {C.RED}KAIROS Daemon script not found at {daemon_path}{C.END}")
        return
    print(f"\n  {C.BOLD}{C.CYAN}🚀 Launching KAIROS Daemon{C.END}")
    print(f"  {C.DIM}Running in background... (Press Ctrl+C to stop){C.END}")
    try:
        subprocess.run([sys.executable, str(daemon_path)])
    except KeyboardInterrupt:
        pass

def cmd_compose(args):
    """Run a declarative YAML pipeline"""
    if len(args) < 1:
        print(f"  {C.RED}Usage: supagentic compose <pipeline.yaml>{C.END}")
        return
    compose_script = SCRIPT_DIR / "supagentic_compose.py"
    try:
        subprocess.run([sys.executable, str(compose_script), args[0]])
    except KeyboardInterrupt:
        pass

def cmd_forge(args):
    """Autonomously discover, clone, and integrate a new tool from GitHub"""
    if len(args) < 1:
        print(f"  {C.RED}Usage: supagentic forge <tool concept or name>{C.END}")
        return
    forge_script = SCRIPT_DIR / "supagentic_forge.py"
    try:
        subprocess.run([sys.executable, str(forge_script)] + args)
    except KeyboardInterrupt:
        pass

def cmd_sentinel(args):
    """Launch the Pre-Cognitive Sentinel Daemon"""
    script = SCRIPT_DIR / "supagentic_sentinel.py"
    try:
        subprocess.run([sys.executable, str(script)])
    except KeyboardInterrupt:
        pass

def cmd_fusion(args):
    """Genetic Tool Fusion"""
    if len(args) < 3:
        print(f"  {C.RED}Usage: supagentic fusion <pathA> <pathB> \"goal\"{C.END}")
        return
    script = SCRIPT_DIR / "supagentic_fusion.py"
    try:
        subprocess.run([sys.executable, str(script)] + args)
    except KeyboardInterrupt:
        pass

def cmd_matrix(args):
    """Launch the 3D WebGL Swarm Matrix Holodeck"""
    script = SCRIPT_DIR / "supagentic_matrix.py"
    try:
        subprocess.run([sys.executable, str(script)])
    except KeyboardInterrupt:
        pass

def cmd_genesis(args):
    """The Genesis Protocol: Extrapolate your manual input into an autonomous Python tool."""
    script = SCRIPT_DIR / "supagentic_genesis.py"
    try:
        subprocess.run([sys.executable, str(script)] + args)
    except KeyboardInterrupt:
        pass

# ═══ Command Router ═══
COMMANDS = {
    "genesis": cmd_genesis,
    "list": cmd_list, "ls": cmd_list,
    "search": cmd_search, "find": cmd_search,
    "info": cmd_info,
    "health": cmd_health, "status": cmd_health,
    "update": cmd_update, "pull": cmd_update,
    "serve": cmd_serve, "dashboard": cmd_serve,
    "open": cmd_open,
    "run": cmd_run, "start": cmd_run,
    "setup": cmd_setup, "install": cmd_setup,
    "clone": cmd_clone, "get": cmd_clone,
    "stats": cmd_stats,
    "create": cmd_create, "new": cmd_create,
    "tui": cmd_tui, "browse": cmd_tui,
    "mcp": cmd_mcp,
    "mcp-serve": cmd_mcp_serve,
    "mcp-register": cmd_mcp_register,
    "deps": cmd_deps, "dependencies": cmd_deps,
    "pipeline": cmd_pipeline, "pipe": cmd_pipeline,
    "compose": cmd_compose,
    "forge": cmd_forge,
    "daemon": cmd_daemon,
}

def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help", "help"):
        banner()
        print("  Commands:")
        print(f"    {C.CYAN}list{C.END}              List all tools")
        print(f"    {C.CYAN}search <query>{C.END}    Search tools by name/category/language")
        print(f"    {C.CYAN}info <tool>{C.END}       Show tool details")
        print(f"    {C.CYAN}health{C.END}            Check repo freshness")
        print(f"    {C.CYAN}update [tool]{C.END}     Git pull tool(s)")
        print(f"    {C.CYAN}clone <tool>{C.END}      Install a tool on-demand from GitHub")
        print(f"    {C.CYAN}run <tool>{C.END}        Start a tool (auto-detect startup)")
        print(f"    {C.CYAN}setup <tool>{C.END}      Install dependencies for a tool")
        print(f"    {C.CYAN}stats [query]{C.END}     Live GitHub stars/forks/issues")
        print(f"    {C.CYAN}create <args>{C.END}     Scaffold a new tool entry")
        print(f"    {C.CYAN}deps [tool]{C.END}       Show dependency map")
        print(f"    {C.CYAN}pipeline [name]{C.END}   Show/run orchestration pipelines")
        print(f"    {C.CYAN}tui{C.END}               Interactive tool browser (rich)")
        print(f"    {C.CYAN}mcp [--json]{C.END}      MCP manifest / JSON export")
        print(f"    {C.CYAN}mcp-serve{C.END}         Launch MCP server (stdio or --sse)")
        print(f"    {C.CYAN}mcp-register{C.END}      Register with Claude Desktop / Cursor")
        print(f"    {C.CYAN}serve [port]{C.END}      Start dashboard server")
        print(f"    {C.CYAN}daemon{C.END}            Start the KAIROS background daemon")
        print(f"    {C.CYAN}open <tool>{C.END}       Open tool directory")
        print()
        return

    cmd = sys.argv[1].lower()
    handler = COMMANDS.get(cmd)
    if handler:
        handler(sys.argv[2:])
    else:
        print(f"  {C.RED}Unknown command: {cmd}{C.END}")
        print(f"  Run 'python supagentic.py --help' for usage")

if __name__ == "__main__":
    main()
