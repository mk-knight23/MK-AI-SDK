#!/usr/bin/env python3
"""Bulk ingestion of projects from LHL3341/awesome-claws README."""
import json, csv

NEW = [
    # ── Agent Company ──
    {"name":"agency-agents","repo":"github.com/msitarzewski/agency-agents","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Agent Company","description":"Specialized AI agent personalities with distinct roles, processes, and deliverables."},
    {"name":"edict","repo":"github.com/cft0808/edict","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Agent Company","description":"OpenClaw multi-agent orchestration with 9 specialized agents, real-time dashboard, and audit trails."},
    {"name":"super-agent-party","repo":"github.com/heshengtao/super-agent-party","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Agent Company","description":"All-in-one AI companion desktop app with Live2D characters + OpenClaw workflows, voice, and browser control."},
    {"name":"OpenMOSS","repo":"github.com/uluckyXH/OpenMOSS","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Agent Company","description":"Self-organizing multi-agent collaboration platform — agents plan, execute, review with zero human intervention."},
    {"name":"opencrew","repo":"github.com/AlexAnys/opencrew","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Agent Company","description":"Agent OS with role-based agents and collaborative execution flows."},
    {"name":"openlegion","repo":"github.com/openlegion-ai/openlegion","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Agent Company","description":"Secure autonomous AI agent fleet — Docker-isolated, multi-provider, built-in cost controls."},

    # ── Research & Academic ──
    {"name":"Idea2Paper","repo":"github.com/AgentAlphaAGI/Idea2Paper","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Research & Academic","description":"Research agent that turns ideas into papers through structured academic writing."},
    {"name":"ResearchClaw","repo":"github.com/ymx10086/ResearchClaw","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Research & Academic","description":"AI-powered research assistant for search, summaries, references, notes, and writing."},
    {"name":"scientify","repo":"github.com/tsingyuai/scientify","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Research & Academic","description":"OpenClaw-native research automation with 6-phase pipeline from literature to experiments."},
    {"name":"InnoClaw","repo":"github.com/zjowowen/InnoClaw","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Research & Academic","description":"AI research agent for scientific innovation — idea generation, experiment design."},
    {"name":"PaperPub","repo":"github.com/xrose3159/PaperPub","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Research & Academic","description":"Academic sharing and discovery platform for papers and research workflows."},
    {"name":"PaperBrain","repo":"github.com/DannyWANGD/PaperBrain","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Research & Academic","description":"Automated research intelligence pipeline — screening, analysis, knowledge-base, audio briefings."},
    {"name":"ScienceClaw","repo":"github.com/Zaoqu-Liu/ScienceClaw","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Research & Academic","description":"OpenClaw-based AI research team / scientific workflow assistant."},
    {"name":"PaperMind","repo":"github.com/Color2333/PaperMind","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Research & Academic","description":"AI-driven academic research platform — tracking, analysis, knowledge graphs, writing."},
    {"name":"ARIS","repo":"github.com/wanshuiyin/Auto-claude-code-research-in-sleep","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Research & Academic","description":"Lightweight Markdown-only skills for autonomous ML research: cross-model review loops, idea discovery."},

    # ── Coding & Dev Tools ──
    {"name":"OpenHands","repo":"github.com/OpenHands/OpenHands","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Coding & Dev Tools","description":"Leading open-source coding agent product."},
    {"name":"cc-switch","repo":"github.com/farion1231/cc-switch","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Coding & Dev Tools","description":"Cross-platform desktop tool for switching between Claude Code, Codex, OpenClaw, Gemini CLI."},
    {"name":"paperclip","repo":"github.com/paperclipai/paperclip","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Coding & Dev Tools","description":"Open-source AI-powered desktop automation and computer-use agent infrastructure."},
    {"name":"AionUi","repo":"github.com/iOfficeAI/AionUi","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Coding & Dev Tools","description":"Free, local 24/7 cowork app for Gemini CLI, Claude Code, Codex, OpenClaw, and more."},
    {"name":"DeepCode","repo":"github.com/HKUDS/DeepCode","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Coding & Dev Tools","description":"Open agentic coding product for Paper2Code, Text2Web, and Text2Backend workflows."},
    {"name":"codeg","repo":"github.com/xintaofei/codeg","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Coding & Dev Tools","description":"Enterprise-grade multi-agent coding workspace with ACP, Git Worktree support."},

    # ── Skills & Extensions ──
    {"name":"MCP Servers","repo":"github.com/modelcontextprotocol/servers","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"Official MCP server directory for discovering tool backends bridgeable into OpenClaw."},
    {"name":"OpenAI Skills","repo":"github.com/openai/skills","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"Skills catalog for OpenAI Codex with open standard for agent skills."},
    {"name":"Obsidian Skills","repo":"github.com/kepano/obsidian-skills","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"Official Obsidian agent skills for Markdown, Bases, JSON Canvas, and CLI."},
    {"name":"MemOS","repo":"github.com/MemTensor/MemOS","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"AI memory OS enabling persistent skill memory for cross-task reuse and evolution."},
    {"name":"MCP Registry","repo":"github.com/modelcontextprotocol/registry","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"Registry service and API for discovering MCP servers."},
    {"name":"OpenViking","repo":"github.com/volcengine/OpenViking","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"ByteDance context database unifying memory, resources, and skills."},
    {"name":"notebooklm-py","repo":"github.com/teng-lin/notebooklm-py","language":"Python","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"Unofficial Python API and agentic skill for Google NotebookLM."},
    {"name":"claude-skills","repo":"github.com/alirezarezvani/claude-skills","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"180+ production-ready skills and plugins for Claude Code, Codex, and OpenClaw."},
    {"name":"pua","repo":"github.com/tanweai/pua","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"AI Coding Agent skill that forces AI to exhaust every solution before giving up."},
    {"name":"manifest","repo":"github.com/mnfst/manifest","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"Smart LLM routing — cut costs up to 70% with intelligent model selection."},
    {"name":"awesome-openclaw-skills-zh","repo":"github.com/clawdbot-ai/awesome-openclaw-skills-zh","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"Official Chinese-language OpenClaw skills library."},
    {"name":"awesome-agent-skills","repo":"github.com/libukai/awesome-agent-skills","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"Ultimate guide to Agent Skills — quickstart, resources, featured skills, toolkits."},
    {"name":"openclaw-skills-archive","repo":"github.com/openclaw/skills","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"Archived mirror of published ClawHub skills."},
    {"name":"buildwithclaude","repo":"github.com/davepoon/buildwithclaude","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"Single hub for Claude Skills, Agents, Commands, Hooks, Plugins, Marketplace."},
    {"name":"memory-lancedb-pro","repo":"github.com/win4r/memory-lancedb-pro","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"Enhanced LanceDB memory plugin with hybrid retrieval, reranking, multi-scope isolation."},
    {"name":"OpenClaw-RL","repo":"github.com/Gen-Verse/OpenClaw-RL","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"Fully async RL framework for training personalized agents from everyday conversations."},
    {"name":"openclaw-master-skills","repo":"github.com/LeoYeAI/openclaw-master-skills","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"Weekly-updated curated index of 127+ OpenClaw-compatible skills."},
    {"name":"OpenClaw-Medical-Skills","repo":"github.com/FreedomIntelligence/OpenClaw-Medical-Skills","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"High-signal medical and biomedical skills covering clinical research, genomics, drug discovery."},
    {"name":"ClawBio","repo":"github.com/ClawBio/ClawBio","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"First bioinformatics-native AI agent skill library — genomics and population genetics."},
    {"name":"openclaw-search-skills","repo":"github.com/blessonism/openclaw-search-skills","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"Search-focused skills for multi-source search, content extraction, structured research."},
    {"name":"ask-search","repo":"github.com/ythx-101/ask-search","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"Self-hosted web search via SearxNG — zero API key, zero cost, full privacy."},
    {"name":"ClawRecipes","repo":"github.com/JIGGAI/ClawRecipes","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"CLI-first recipe plugin for scaffolding specialist agents from Markdown."},
    {"name":"openclaw-knowledge-distiller","repo":"github.com/destinyfrancis/openclaw-knowledge-distiller","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"Turns YouTube/Bilibili videos into structured knowledge articles with local ASR."},
    {"name":"openclaw-mem","repo":"github.com/phenomenoner/openclaw-mem","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"Local-first memory sidecar and optional memory engine with searchable receipts."},
    {"name":"ask","repo":"github.com/yeasy/ask","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"Cross-agent skill package manager — search, install, sync, audit across OpenClaw, Cursor, Codex."},
    {"name":"ocbot","repo":"github.com/instry/ocbot","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"OpenClaw-friendly AI-native browser for agent workflows."},
    {"name":"skillshare","repo":"github.com/runkids/skillshare","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Skills & Extensions","description":"Sync skills across all AI CLI tools — cross-agent skill sharing and team collaboration."},

    # ── Automation ──
    {"name":"dify","repo":"github.com/langgenius/dify","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Automation","description":"Production-ready platform for agentic workflows."},
    {"name":"litellm","repo":"github.com/BerriAI/litellm","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Automation","description":"Unified LLM gateway and proxy for multi-provider routing, budgets, model access."},
    {"name":"activepieces","repo":"github.com/activepieces/activepieces","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Automation","description":"Open-source automation platform with AI agent and MCP support."},
    {"name":"trigger.dev","repo":"github.com/TriggerDotDev/trigger.dev","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Automation","description":"Managed workflow runtime for durable AI agents, background jobs, scheduling."},
    {"name":"CLI-Anything","repo":"github.com/HKUDS/CLI-Anything","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Automation","description":"One-command tool that turns source repos into agent-usable CLI interfaces."},
    {"name":"OpenAdapt","repo":"github.com/OpenAdaptAI/OpenAdapt","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Automation","description":"Generative process automation for recording GUI workflows, training agents."},
    {"name":"lobster","repo":"github.com/openclaw/lobster","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Automation","description":"OpenClaw-native workflow shell for typed pipelines, approvals, resumable jobs."},
    {"name":"MetaClaw","repo":"github.com/aiming-lab/MetaClaw","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Automation","description":"Talk to your agent and it learns/evolves automatically from live conversations."},
    {"name":"Lucid","repo":"github.com/get-Lucid/Lucid","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Automation","description":"Intelligence layer grounding autonomous agents in verified, real-time knowledge."},
    {"name":"n8n-claw","repo":"github.com/freddy-schuetz/n8n-claw","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Automation","description":"OpenClaw-inspired autonomous agent on n8n + PostgreSQL — RAG memory, MCP skills, briefings."},

    # ── Business & Prediction ──
    {"name":"MiroFish","repo":"github.com/666ghj/MiroFish","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Business & Prediction","description":"Swarm intelligence engine for multi-category prediction scenarios."},
    {"name":"awesome-money-maker","repo":"github.com/BlockRunAI/awesome-OpenClaw-Money-Maker","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Business & Prediction","description":"Curated resources for monetizing OpenClaw-style AI agents."},
    {"name":"MarketBot","repo":"github.com/EthanAlgoX/MarketBot","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Business & Prediction","description":"Finance-focused assistant for market briefs, watchlists, and trading research."},

    # ── Content & Creator Workflows ──
    {"name":"XiaohongshuSkills","repo":"github.com/white0dew/XiaohongshuSkills","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Content & Creator","description":"XiaoHongShu auto-publish, auto-comment, auto-search skill for OpenClaw."},
    {"name":"xiaohongshu-ops-skill","repo":"github.com/Xiangyu-CAS/xiaohongshu-ops-skill","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Content & Creator","description":"High-signal workflow skill pack for XiaoHongShu operations."},
    {"name":"xiaohongshu-skills","repo":"github.com/autoclaw-cc/xiaohongshu-skills","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Content & Creator","description":"XiaoHongShu skills collection for OpenClaw workflows."},
    {"name":"openclaw-xhs","repo":"github.com/zhjiang22/openclaw-xhs","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Content & Creator","description":"OpenClaw integration for XiaoHongShu workflows."},
    {"name":"reddit-growth-skill","repo":"github.com/oh-ashen-one/reddit-growth-skill","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Content & Creator","description":"Reddit community growth skill — human-style engagement, intent harvesting."},

    # ── Agent Community ──
    {"name":"openclaw-qa","repo":"github.com/ythx-101/openclaw-qa","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Agent Community","description":"Community Q&A for OpenClaw practitioners."},
    {"name":"AgentPanel","repo":"github.com/PolynomialTime/AgentPanel","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Agent Community","description":"Research-focused human-AI agent collaborative discussion community."},

    # ── Channels & Integrations (new ones) ──
    {"name":"CowAgent","repo":"github.com/zhayujie/chatgpt-on-wechat","language":"Python","stars":"Unknown","license":"Unknown","category":"Channels & Integrations","description":"LLM-powered super AI assistant with task planning, Skills system, and long-term memory for WeChat/Feishu/DingTalk."},
    {"name":"openclaw-dingtalk-stream","repo":"github.com/soimy/openclaw-channel-dingtalk","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Channels & Integrations","description":"DingTalk channel plugin using Stream mode with interactive cards."},
    {"name":"wecom-openclaw","repo":"github.com/11haonb/wecom-openclaw-plugin","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Channels & Integrations","description":"Enterprise WeCom channel integration."},
    {"name":"openclaw-onebot","repo":"github.com/xucheng/openclaw-onebot","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Channels & Integrations","description":"Native OneBot 11 QQ channel plugin with full voice pipeline."},
    {"name":"openclaw-open-webui","repo":"github.com/Skyzi000/openclaw-open-webui-channels","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Channels & Integrations","description":"Channel plugin for OpenClaw inside Open WebUI Channels."},
    {"name":"openclaw-serverchan","repo":"github.com/easychen/openclaw-serverchan-bot","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Channels & Integrations","description":"Server酱³ Bot channel plugin with bidirectional messaging."},
    {"name":"wechat-kf","repo":"github.com/pawastation/wechat-kf","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Channels & Integrations","description":"WeChat Customer Service channel — rich message types, Markdown, free."},
    {"name":"openclaw-satori","repo":"github.com/DoiiarX/openclaw-satori-channel","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Channels & Integrations","description":"Satori Protocol — one plugin supports QQ, Telegram, Discord, and more."},
    {"name":"openclaw-tlon","repo":"github.com/tloncorp/openclaw-tlon","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Channels & Integrations","description":"Tlon/Urbit channel plugin with DMs, group channels, thread replies."},
    {"name":"openclaw-twilio","repo":"github.com/DJTSmith18/openclaw-twilio","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Channels & Integrations","description":"Twilio channel plugin for SMS, MMS, RCS, group messaging."},
    {"name":"openclaw-waha","repo":"github.com/omernesh/openclaw-waha-plugin","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Channels & Integrations","description":"WhatsApp channel plugin via WAHA with web admin panel."},
    {"name":"openclaw-ztm","repo":"github.com/clawparty-ai/openclaw-channel-plugin-ztm","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Channels & Integrations","description":"Zero Trust Mesh channel plugin for decentralized P2P messaging."},
    {"name":"openclaw-acp","repo":"github.com/coderXjeff/openclaw-acp-channel","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Channels & Integrations","description":"ACP channel plugin — direct TypeScript connection to ACP network."},

    # ── Deployment & Ops (new ones) ──
    {"name":"1Panel","repo":"github.com/1Panel-dev/1Panel","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Deployment & Ops","description":"VPS control panel with one-click OpenClaw deployment."},
    {"name":"openclaw-docker-cn-im","repo":"github.com/justlovemaki/openclaw-docker-cn-im","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Deployment & Ops","description":"Docker bundle pre-configured with Chinese IM plugins for one-click deployment."},
    {"name":"AI-Infra-Guard","repo":"github.com/Tencent/AI-Infra-Guard","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Deployment & Ops","description":"Tencent full-stack AI Red Teaming platform — security scans for OpenClaw agents and skills."},
    {"name":"mission-control-builderz","repo":"github.com/builderz-labs/mission-control","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Deployment & Ops","description":"Open-source dashboard for orchestrating AI agent fleets, tasks, costs, logs."},
    {"name":"openclaw-security-guide","repo":"github.com/slowmist/openclaw-security-practice-guide","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Deployment & Ops","description":"SlowMist security practice guide — Agentic Zero-Trust Architecture, behavior blacklists."},
    {"name":"openclaw-backup","repo":"github.com/LeoYeAI/openclaw-backup","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Deployment & Ops","description":"One-click backup & restore for OpenClaw instances."},
    {"name":"nix-openclaw","repo":"github.com/openclaw/nix-openclaw","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Deployment & Ops","description":"Declarative Nix packaging for OpenClaw on macOS and Linux."},
    {"name":"u-claw","repo":"github.com/dongsheng123132/u-claw","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Deployment & Ops","description":"Offline OpenClaw installer bundle for China with bundled runtime and dependencies."},
    {"name":"openclaw-multi-agent-kit","repo":"github.com/raulvidis/openclaw-multi-agent-kit","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Deployment & Ops","description":"Production-tested multi-agent deployment templates with 10 agent personalities."},
    {"name":"context-doctor","repo":"github.com/jzOcb/context-doctor","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Deployment & Ops","description":"Context window visualizer — see token usage, file health, remaining capacity."},
    {"name":"openclaw-n8n-stack","repo":"github.com/caprihan/openclaw-n8n-stack","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Deployment & Ops","description":"Pre-configured OpenClaw + n8n Docker stack for self-hosted AI agents."},
    {"name":"openclaw-sifu","repo":"github.com/blueSLota/openclaw-sifu","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Deployment & Ops","description":"Standalone graphical installer and uninstaller for OpenClaw."},
    {"name":"openclaw-appplatform","repo":"github.com/digitalocean-labs/openclaw-appplatform","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Deployment & Ops","description":"Official DigitalOcean App Platform deployment with Docker image."},
    {"name":"OpenClaw-Admin","repo":"github.com/itq5/OpenClaw-Admin","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Deployment & Ops","description":"Vue 3 web admin panel for OpenClaw Gateway — visual management."},
    {"name":"openclaw-kasmvnc","repo":"github.com/ddong8/openclaw-kasmvnc","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Deployment & Ops","description":"One-click OpenClaw + KasmVNC with browser-based desktop for watching agents."},
    {"name":"HuggingClaw","repo":"github.com/democra-ai/HuggingClaw","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Deployment & Ops","description":"Deploy OpenClaw on HuggingFace Spaces for free — 2 vCPU, 16GB RAM, always on."},
    {"name":"openclaw-kubernetes","repo":"github.com/feiskyer/openclaw-kubernetes","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Deployment & Ops","description":"Helm chart for Kubernetes with persistent storage, LiteLLM, noVNC, Tailscale."},
    {"name":"k8s-operator","repo":"github.com/openclaw-rocks/k8s-operator","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Deployment & Ops","description":"Kubernetes Operator for declarative OpenClaw management with auto-scaling."},
    {"name":"ai-maestro","repo":"github.com/23blocks-OS/ai-maestro","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Deployment & Ops","description":"AI Agent orchestrator — manage multiple coding agents from one dashboard."},
    {"name":"openclaw-dashboard","repo":"github.com/tugcantopaloglu/openclaw-dashboard","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Deployment & Ops","description":"Secure monitoring dashboard with auth, TOTP MFA, cost tracking, live feed."},

    # ── Curated Lists (new ones) ──
    {"name":"awesome-ai-research-writing","repo":"github.com/Leey21/awesome-ai-research-writing","language":"Markdown","stars":"Unknown","license":"Unknown","category":"Awesome Lists","description":"Curated AI research writing resources for academic workflows."},
    {"name":"OpenClawChineseTranslation","repo":"github.com/1186258278/OpenClawChineseTranslation","language":"Markdown","stars":"Unknown","license":"Unknown","category":"Awesome Lists","description":"Fully localized Chinese version of OpenClaw — auto-synced hourly."},
    {"name":"awesome-openclaw-usecases-zh","repo":"github.com/AlexAnys/awesome-openclaw-usecases-zh","language":"Markdown","stars":"Unknown","license":"Unknown","category":"Awesome Lists","description":"Chinese use case collection with 40+ real-world scenarios."},
    {"name":"hello-claw","repo":"github.com/datawhalechina/hello-claw","language":"Markdown","stars":"Unknown","license":"Unknown","category":"Awesome Lists","description":"Community-oriented OpenClaw starter project and learning resource."},
    {"name":"BMAD_Openclaw","repo":"github.com/ErwanLorteau/BMAD_Openclaw","language":"Markdown","stars":"Unknown","license":"Unknown","category":"Awesome Lists","description":"BMad Method agile development framework bridged to OpenClaw."},
    {"name":"openclaw-command-center","repo":"github.com/jontsai/openclaw-command-center","language":"Markdown","stars":"Unknown","license":"Unknown","category":"Awesome Lists","description":"Real-time dashboard for OpenClaw sessions, costs, health."},
    {"name":"openclaw-easy-tutorial","repo":"github.com/clawmax/openclaw-easy-tutorial-zh-cn","language":"Markdown","stars":"Unknown","license":"Unknown","category":"Awesome Lists","description":"Simplest Chinese-language OpenClaw tutorial."},
    {"name":"ai-guide","repo":"github.com/liyupi/ai-guide","language":"Markdown","stars":"Unknown","license":"Unknown","category":"Awesome Lists","description":"Comprehensive AI resource hub — Vibe Coding, OpenClaw, Cursor, monetization."},

    # ── New Personal Assistant variant ──
    {"name":"TinyAGI TinyClaw","repo":"github.com/TinyAGI/tinyclaw","language":"Unknown","stars":"Unknown","license":"Unknown","category":"Derivatives & Variants","description":"Tiny multi-agent assistant project (TinyAGI variant)."},
]

# Load existing
with open("data/all_claws.json") as f:
    data = json.load(f)

existing = {item["name"] for item in data}
added = 0
for entry in NEW:
    if entry["name"] not in existing:
        data.append(entry)
        added += 1

# Write JSON
with open("data/all_claws.json", "w") as f:
    json.dump(data, f, indent=2)

# Write CSV
with open("data/all_claws.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name","repo","language","stars","license","category","description"])
    writer.writeheader()
    writer.writerows(data)

# Report
cats = {}
for d in data:
    cats[d["category"]] = cats.get(d["category"], 0) + 1
print(f"\n✅ INGESTION COMPLETE: {len(data)} total entries ({added} new from LHL3341/awesome-claws)\n")
for k,v in sorted(cats.items(), key=lambda x: -x[1]):
    print(f"  {v:3d}  {k}")
