# 🦞 THE COMPLETE CLAW AI AGENT ECOSYSTEM (April 2026)

**Compiled:** April 10, 2026
**Sources:** `LHL3341/awesome-claws`, `machinae/awesome-claws`, `qhkm/awesome-claw`, `rohitg00/awesome-openclaw`, direct GitHub analysis, security reports (Bitdefender, Trend Micro, Microsoft), and creator documentation.

---

## 📊 EXECUTIVE SUMMARY

- **Origin**: Peter Steinberger (PSPDFKit founder) launched as **Clawdbot** in Nov 2025.
- **Explosive Growth**: From a single experiment to **94+ identified projects** in ~5 months.
- **Core Philosophy**: Self-hosted "24/7 Jarvis" using **chat as UI**, configured via **SOUL.md**, executing real-world tasks.
- **Primary Driver**: A **security vs. features/performance trade-off** spectrum, with OpenClaw's vulnerabilities catalyzing most alternatives.
- **Key Markets**: Global open-source, with a massive **"Lobster Fever"** wave in China driving localized variants and commercial adaptations.

### Repository Sources Overview

| Repository | Stars | Last Commit | Focus |
|-----------|-------|------------|---------|
| `machinae/awesome-claws` | **394** | Mar 17, 2026 | OpenClaw-inspired agents, broad coverage |
| `qhkm/awesome-claw` | **20** | Feb 16, 2026 | Family tree, lightweight/embedded focus, security |
| `rohitg00/awesome-openclaw` | **461** | Feb 20, 2026 | Most comprehensive: hosting, costs, security, 80+ projects |
| `LHL3341/awesome-claws` | **45** | Mar 23, 2026 | Use-case organized: products, skills, communities |

---

## 🔥 TIER 1: CORE FRAMEWORK VARIANTS (19 Projects)

These are standalone, re-implemented agent frameworks that define the ecosystem's architectural diversity.

| # | Name | Repository | Language | Est. Stars | License | Primary Differentiator |
|---|------|-----------|----------|------------|---------|-----------------------|
| 1 | **OpenClaw** | `openclaw/openclaw` | TypeScript/Node.js | **~353k** | MIT | The originator; largest ecosystem, skills marketplace, 22+ channels. |
| 2 | **Nanobot** | `HKUDS/nanobot` | Python | **26,800** | Unknown | Python/ML native; Jupyter/pandas integration; academic research speed. |
| 3 | **OpenFang** | `RightNow-AI/openfang` | Rust | **21,500** | Unknown | Agent Operating System; 137K LOC; per-agent sandboxing; enterprise-ready. |
| 4 | **NanoClaw** | `qwibitai/nanoclaw` | TypeScript | **21,500** | MIT | Security-first; mandatory container isolation; tiny (~700 line) codebase. |
| 5 | **PicoClaw** | `sipeed/picoclaw` | Go | **11,622** | MIT | Embedded pioneer; <10MB RAM; sub-second boot; runs on $10 RISC-V boards. |
| 6 | **Moltworker** | `cloudflare/moltworker` | TypeScript | **9,000** | Unknown | Serverless edge; Cloudflare Workers; no local system access; $35/mo. |
| 7 | **ZeroClaw** | `theonlyhennygod/zeroclaw` | Rust | **4,618** | MIT | Performance emperor; 3.4MB binary; <10ms startup; 400x faster than OpenClaw. |
| 8 | **MimiClaw** | `memovai/mimiclaw` | C | **1,964** | MIT | Ultra-embedded; $5 ESP32-S3 chip; no OS; pure C; Telegram + Claude. |
| 9 | **TinyClaw** | `jlia0/tinyclaw` | Shell/TS/Python | **1,793** | Unknown | Minimalist multi-agent; ~400 lines; self-healing teams via tmux. |
| 10 | **IronClaw** | `nearai/ironclaw` | Rust | **1,300+** | Unknown | Cryptographic zero-trust; WASM sandbox; AES-256; TEE-secured inference. |
| 11 | **Moltis** | `fabienpenso/moltis` | Rust | **~2,000** | MIT | Enterprise fortress; Prometheus/OpenTelemetry; voice I/O; lifecycle hooks. |
| 12 | **ZeptoClaw** | `qhkm/zeptoclaw` | Rust | Unknown | Apache 2.0 | "Final form"; ~4MB binary; 7-layer security; 3,100+ tests. |
| 13 | **NemoClaw** | `NVIDIA/NemoClaw` | TypeScript | Unknown | Apache 2.0 | NVIDIA Enterprise Standard; OpenShell sandbox; DGX Spark integration. |
| 14 | **NullClaw** | `nullclaw/nullclaw` | Zig | Unknown | MIT | Ultra-minimalist; 678KB binary; <1MB RAM; <2ms boot; bare-metal. |
| 15 | **MicroClaw** | `microclaw/microclaw` | Rust | Unknown | Unknown | Multi-platform adapter; 15+ channels (Nostr, Signal, DingTalk, QQ). |
| 16 | **SeaClaw** | `haeli05/seaclaw` | C | **19** | Unknown | Ultra-minimalist; <2MB binary; <50ms cold start; zero dependencies. |
| 17 | **FemtoClaw** | `mcotdev/femtoclaw` | Rust | **2** | Unknown | Tiny Rust implementation. |
| 18 | **FemtoClaw MCU** | `samiul000/femtoclaw` | C++/Python | Unknown | Apache 2.0 | ESP32/Pico W port with Python GUI. |
| 19 | **Autobot** | `crystal-autobot/autobot` | Crystal | Unknown | Unknown | Ultra-fast; 2MB binary; ~5MB RAM; <20ms startup. |

---

## 🧩 TIER 2: ADDITIONAL VARIANTS & SPECIALIZED TOOLS (40+ Projects)

Plugins, adapters, management UIs, and experimental forks that extend the core frameworks.

| # | Name | Repository | Category | Description |
|---|------|-----------|----------|-------------|
| 20 | **Clawlet** | `Kxrbx/Clawlet` | Lightweight Framework | 2-min setup; identity-aware; inspired by OpenClaw. |
| 21 | **LispClaw** | `jsmorph/lispclaw` | Experimental | Dynamic language implementation in Common Lisp. |
| 22 | **HermitClaw** | `brendanhogan/hermitclaw` | Folder-Native | Lives in a folder; continuous research assistant. |
| 23 | **TrinityClaw** | Unknown | Self-Hosted | Local-only with web automation. |
| 24 | **shrew** | Unknown | Compact Runtime | Speed-optimized, minimal resources. |
| 25 | **subzeroclaw** | Unknown | Edge Hardware | Skill-driven daemon for edge devices. |
| 26 | **zclaw** | `tnm/zclaw` | Minimalist | Smallest ESP32 assistant. |
| 27 | **ClawX** | `ValueCell-ai/ClawX` | Desktop GUI | No terminal required; visual interface. |
| 28 | **EasyClaw** | `gaoyangz77/easyclaw` | Desktop UI | Non-technical user friendly. |
| 29 | **KKClaw** | `kk43994/kkclaw` | Desktop Pet | Lobster pet with emotions. |
| 30 | **SafeClaw** | `princezuda/safeclaw` | Safety-Focused | Intent recognition vs. raw LLM. |
| 31 | **DroidClaw** | `unitedbyai/droidclaw` | Mobile-First | Android workflows. |
| 32 | **LettaBot** | `letta-ai/lettabot` | Memory-Focused | Persistent memory across platforms. |
| 33 | **IonClaw** | `ionclaw-org/ionclaw` | Cross-Platform | iOS/Android native implementation. |
| 34 | **MeowHub** | `zhaojiaqi/MeowHub` | Android | Phone automation. |
| 35 | **BotDrop Android** | `zhixianio/botdrop-android` | Android | Guided setup, no CLI. |
| 36 | **BitFun** | `GCWing/BitFun` | Agent System | Personality + memory system. |
| 37 | **Star-Office-UI** | `ringhyacinth/Star-Office-UI` | Virtual Office | Pixel-art virtual office for agents. |
| 38 | **ClawDroid** | `ClawDroid` | Android Native | PicoClaw fork for Android. |
| 39 | **OpenClaw Termux** | `mithun50/openclaw-termux` | Android Terminal | Termux package for Android. |
| 40 | **Mini-Claw** | `htlin222/mini-claw` | Minimalist | Uses Claude Pro directly, minimal setup. |
| 41 | **Debot** | `BotMesh/debot` | Cost-Optimized | Auto conversation compaction. |
| 42 | **ScallopBot** | Unknown | Cost-Optimized | Multi-provider routing for cost savings. |
| 43 | **Ralv** | Unknown | 3D Orchestration | StarCraft-like UI for 100+ agents. |
| 44 | **GitClaw** | `SawyerHood/gitclaw` | Serverless | Runs via GitHub Issues/Actions. |
| 45 | **ClosedClaw** | `asafelobotomy/ClosedClaw` | Desktop GUI | GTK GUI + Ollama local LLM. |
| 46 | **VisionClaw** | `sseanliu/VisionClaw` | Smart Glasses | Meta Ray-Ban + Gemini Live. ⭐796 |
| 47 | **PinchChat** | `MarlBurroW/pinchchat` | Web UI | ChatGPT-like interface for Claw. |
| 48 | **VibeClaw** | Unknown | Browser-Native | Full Claw instance running in browser. |
| 49 | **OpenClaw Studio** | `grp06/openclaw-studio` | Visual Management | Cron jobs, tool extraction. ⭐410 |
| 50 | **OpenClawGotchi** | `turmyshevd/openclawgotchi` | Hardware | AI Tamagotchi on Raspberry Pi. |
| 51 | **OpenGlass** | `DarlingtonDeveloper/OpenGlass` | Smart Glasses | Real-time AI glasses companion. |
| 52 | **Agent Sessions** | `jazzyalex/agent-sessions` | Session Management | Analytics tracker. ⭐245 |
| 53 | **Mission Control** | `abhi1693/openclaw-mission-control` | Orchestration | RBAC, Kanban, War Room. ⭐37 |
| 54 | **ClawMeter** | `vivekchand/clawmetry` | Observability | Real-time dashboard. |
| 55 | **SwarmClaw** | `swarmclawai/swarmclaw` | Orchestration | Self-hosted multi-agent orchestration. |
| 56 | **ClawDeck** | `clawdeckio/clawdeck` | Mission Control | Kanban + monitoring. |
| 57 | **ClawPort UI** | `JohnRiceML/clawport-ui` | Command Center | Org map + chat. |
| 58 | **ClawRouter** | `BlockRunAI/ClawRouter` | LLM Routing | Cost-aware model selection. |

---

## 🇨🇳 CHINESE "LOBSTER FEVER" VARIANTS & ADAPTATIONS

Driven by massive local interest, these are platform-specific integrations, commercial products, and community forks for the Chinese market.

| # | Name | Company/Repository | Type | Market Impact |
|---|------|-------------------|------|---------------|
| 59 | **MiniChou** | MiniMax | Commercial AI Agent | Caused 22% stock surge; surpassed Baidu. |
| 60 | **AutoClou** | Zhipu AI | Commercial AI Agent | 13% stock surge; 300% IPO gains. |
| 61 | **WorkBuddy** | Tencent | Commercial AI Agent | 7.3% Tencent stock rise. |
| 62 | **HiClaw** | `alibaba/hiclaw` | Multi-Agent Framework | Alibaba's manager-worker architecture. |
| 63 | **QClaw** | `tencent-connect/openclaw-qqbot` | QQ Bot | WeChat-connected PC control. |
| 64 | **Doubao-Claw** | `Heartflabrace/Doubao-Claw` | Community Plugin | ByteDance Doubao backend. |
| 65 | **BytePioneer** | `BytePioneer-AI/openclaw-china` | IM Bundle | Feishu/DingTalk/QQ/WeCom. |
| 66 | **DingTalk Connector** | `DingTalk-Real-AI/dingtalk-openclaw-connector` | DingTalk | AI Card streaming. |
| 67 | **OpenClaw WeChat** | `freestylefly/openclaw-wechat` | WeChat | Plugin. |
| 68 | **OpenClaw Feishu** | `larksuite/openclaw-lark` | Feishu | **Official** Feishu/Lark by LarkSuite. |
| 69 | **Xianyu Channel** | `laozuzhen/xianyu-openclaw-channel` | Xianyu | Auto-reply customer service. |
| 70 | **Kimi-Claw** | Community Forks | LLM Integration | Moonshot AI's Kimi integrations. |
| 71 | **Step-Claw** | Community Forks | LLM Integration | StepFun's Step model integrations. |

---

## 🔒 SECURITY & HARDENING TOOLS

Direct responses to the **ClawHavoc supply-chain attack** and **CVE-2026-25253**.

| # | Name | Repository | Purpose |
|---|------|-----------|---------|
| 72 | **ClawSec** | `prompt-security/clawsec` | Security auditing and hardening suite. |
| 73 | **ClawBands** | `SeyZ/clawbands` | Human-in-the-loop approval middleware. |
| 74 | **ClawGuard** | `newtro/ClawGuard` | Permission manifests, runtime enforcement. |
| 75 | **ClawHunter** | `backslash-security/Claw-Hunter` | Shadow agent detection (MDM-ready). |
| 76 | **Aquaman** | `tech4242/aquaman` | API key isolation proxy. |
| 77 | **ClawHatch** | `garagon/aguara` | Security scanner (128 automated checks). |
| 78 | **OpenClaw Guardian** | `LeoYeAI/openclaw-guardian` | Auto-repair watchdog. |

### Memory Systems

| # | Name | Repository | Purpose |
|---|------|-----------|---------|
| 79 | **SuperMemory** | `supermemoryai/openclaw-supermemory` | Cloud long-term memory. |
| 80 | **EverMemOS** | `EverMind-AI/EverMemOS` | 24/7 agent memory OS. |
| 81 | **MemU** | `NevaMind-AI/memU` | Intent capture, token reduction. |
| 82 | **Engram** | `RyanLisse/engram` | Local-first, Convex-synced unified memory. |
| 83 | **Nocturne Memory** | `Dataojitori/nocturne_memory` | Rollbackable graph memory. |
| 84 | **MemSearch** | `zilliztech/memsearch` | Semantic search for markdown. |
| 85 | **MoltBrain** | `nhevers/MoltBrain` | Project context learning. |
| 86 | **Graphiti** | `getzep/graphiti` | Time-aware temporal retrieval. |

---

## ⚠️ CRITICAL SECURITY CONTEXT

| CVE | Severity | Description | Fixed In |
|-----|----------|-------------|----------|
| **CVE-2026-25253** | CVSS 8.8 | One-click RCE via WebSocket hijacking | v2026.1.29 |
| **CVE-2026-24763** | High | Docker PATH command injection | v2026.1.29 |
| **CVE-2026-25593** | Critical | Unauthenticated local RCE | v2026.1.30 |
| **CVE-2026-25475** | High | Local file inclusion | v2026.1.30 |

- **ClawHavoc Attack**: ~20% of ClawHub skills contained malicious code (824+ malicious packages)
- **Exposed Instances**: 135,000+ publicly exposed across 82 countries
- **Microsoft Advisory**: Treat OpenClaw as "untrusted code execution with persistent credentials"

---

## 📈 ECOSYSTEM INFRASTRUCTURE & MARKETPLACES

| # | Name | Type | Description |
|---|------|------|-------------|
| 87 | **ClawHub** | Skill Marketplace | Official OpenClaw skill store (10,700+ skills; target of ClawHavoc). |
| 88 | **MoltBook** | Agent Social Network | Platform for agents to interact; suffered database leaks. |
| 89 | **ClawWork** | Economic Benchmark | Dataset where AI agents earn income across 44 professional sectors. |
| 90 | **ClawRouter** | LLM Router | Cost-aware model selection and failover service. |

---

## 🧪 EXPERIMENTAL & NICHE

| # | Name | Repository | Niche |
|---|------|-----------|-------|
| 91 | **LangClaw** | Community Forks | LangChain integration layer. |
| 92 | **EdgeClaw** | OpenBMB Project | Edge-cloud collaborative agent framework. |
| 93 | **MetaClaw** | OpenClaw Plugin | Self-evolving agent plugin. |
| 94 | **Antfarm** | `antfarm-ai/antfarm` | Multi-agent team orchestration. |
| 95 | **ClawMesh** | Concept | Decentralized agent communication protocol. |
| 96 | **BioClaw** | Research | Bioinformatics agent for genomic data. |
| 97 | **FinClaw** | Community | Financial/trading agent. |
| 98 | **EduClaw** | Community | Educational tutor agent. |

---

## 📚 AWESOME LISTS (Tracking Repositories)

| # | Name | Repository | Focus |
|---|------|-----------|-------|
| 99 | **awesome-claws** | `LHL3341/awesome-claws` | Products, skills, communities. |
| 100 | **awesome-claws** | `machinae/awesome-claws` | Broad cross-project tracking. |
| 101 | **awesome-claw** | `qhkm/awesome-claw` | Family tree, IoT, Rust. |
| 102 | **awesome-openclaw** | `rohitg00/awesome-openclaw` | Comprehensive resources. |
| 103 | **awesome-openclaw-skills** | `VoltAgent/awesome-openclaw-skills` | Curated skills (5k+). |
| 104 | **awesome-openclaw-agents** | `mergisi/awesome-openclaw-agents` | SOUL.md templates (103+). |
| 105 | **awesome-openclaw-usecases** | `hesamsheikh/awesome-openclaw-usecases` | Real-world use cases. |
| 106 | **awesome-nemoclaw** | `VoltAgent/awesome-nemoclaw` | NVIDIA NemoClaw presets. |
| 107 | **awesome-hermes-agent** | `0xNyk/awesome-hermes-agent` | Hermes Agent skills. |

---

## 📈 FINAL STATISTICS

| Metric | Value |
|--------|-------|
| **Total Projects** | **94+** |
| **Core Variants** | 19 |
| **Additional Variants** | 40+ |
| **Chinese Variants** | 13 |
| **Security/Memory** | 15 |
| **Experimental** | 8 |
| **Awesome Lists** | 9 |
| **Top Star Count** | ~353,000 (OpenClaw) |
| **Ecosystem Age** | ~5 months (Nov 2025 – Apr 2026) |
| **Skills Marketplace** | 10,700+ (ClawHub) |

### 🏆 TOP 10 BY GITHUB STARS

1. **OpenClaw**: ~353,000 ⭐
2. **Nanobot**: 26,800 ⭐
3. **OpenFang**: 21,500 ⭐
4. **NanoClaw**: 21,500 ⭐
5. **PicoClaw**: 11,622 ⭐
6. **Moltworker**: 9,000 ⭐
7. **ZeroClaw**: 4,618 ⭐
8. **Moltis**: ~2,000 ⭐
9. **MimiClaw**: 1,964 ⭐
10. **TinyClaw**: 1,793 ⭐

---

## 🔑 KEY INSIGHTS & NAVIGATION GUIDE

### 1. Security is the Primary Split
- **Feature-Rich (OpenClaw)**: Maximum capabilities, high risk.
- **Security-First (NanoClaw, IronClaw, ZeptoClaw)**: Mandatory isolation, smaller attack surface.
- **Minimalist (NullClaw, MimiClaw, SeaClaw)**: Tiny codebase, auditable, limited features.

### 2. Hardware Spectrum
- **Cloud/Desktop**: OpenClaw, ZeroClaw, Moltis.
- **Edge/Embedded**: PicoClaw ($10 boards), NullClaw (bare-metal), MimiClaw (ESP32).
- **Mobile**: DroidClaw, VisionClaw, ClawDroid.

### 3. Language Divide
- **TypeScript/Node.js**: OpenClaw, NanoClaw, Moltworker (legacy, largest ecosystem).
- **Rust**: ZeroClaw, IronClaw, Moltis, MicroClaw, OpenFang (performance & safety).
- **Python**: Nanobot (ML/Academic).
- **Go**: PicoClaw (embedded efficiency).
- **Zig/C**: NullClaw, MimiClaw, SeaClaw (extreme minimalism).

### 4. Chinese Market Dominance
~30% of listed projects are Chinese adaptations or commercial products, driven by local platform requirements (WeChat, Feishu, DingTalk) and domestic LLMs (Kimi, Doubao, Step).

### 5. How to Choose
- For maximum features & community → **OpenClaw** (harden aggressively)
- For security without sacrificing too much → **NanoClaw** (containers) or **IronClaw** (WASM)
- For performance & control → **ZeroClaw** or **Moltis**
- For embedded/IoT → **PicoClaw** or **NullClaw**
- For Python/ML workflows → **Nanobot**
- For Chinese platforms → **BytePioneer** or **OpenClaw Feishu**

---

## 🔥 CLAW ARCHITECTURE PATTERN

All repos converge to this unified architecture:

```
Channels (WhatsApp / Slack / Telegram / WeChat / etc)
        ↓
Agent Runtime (OpenClaw / ZeroClaw / NanoClaw / etc)
        ↓
Tools + Skills (ClawHub / MCP)
        ↓
Memory (MemU / SuperMemory / Graphiti)
        ↓
Execution (Shell / APIs / WASM)
```

**Final Note**: This ecosystem is **hyper-volatile**. Star counts, repo activity, and even project viability can change weekly. **The awesome lists are your single source of truth** for the latest state.
