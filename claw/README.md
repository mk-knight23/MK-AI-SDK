![ALL-CLAW-Till-DATE — project banner](assets/banner.svg)

# 🦞 Claw Intelligence — The Definitive AI Agent Ecosystem Hub

[![Daily Research](https://github.com/mk-knight23/MK-AI-SDK/tree/main/claw/actions/workflows/daily-research.yml/badge.svg)](https://github.com/mk-knight23/MK-AI-SDK/tree/main/claw/actions/workflows/daily-research.yml)
[![Data Validation](https://github.com/mk-knight23/MK-AI-SDK/tree/main/claw/actions/workflows/validate-data.yml/badge.svg)](https://github.com/mk-knight23/MK-AI-SDK/tree/main/claw/actions/workflows/validate-data.yml)

> Tracking **228+ projects** across **17 categories** in the fastest-growing open-source AI agent ecosystem — "Lobster Fever" 🦞

## 🌟 Live Stats

| Metric | Value |
|--------|-------|
| Total Projects | 228+ |
| Categories | 17 |
| GitHub Verified | 196 |
| Top Project | OpenClaw (354K ⭐) |
| Languages | 15+ |
| Data Freshness | Daily automated via GitHub Actions |

## 🚀 Quick Start

```bash
# Clone
git clone https://github.com/mk-knight23/MK-AI-SDK.git
cd MK-AI-SDK/claw

# Serve locally
python3 -m http.server 8000

# Open in browser
open http://localhost:8000
```

## 🏗️ Architecture

```
ALL-CLAW-Till-DATE/
├── index.html                  # Entry point
├── src/                        # Frontend source
│   ├── css/                    # Modular CSS (tokens, base, components, layout, responsive)
│   ├── js/                     # JS modules (app, renderer, filters, metrics, charts, modal, keyboard, url-state, export)
│   └── assets/                 # Static assets
├── data/                       # Dataset (JSON, CSV, research log)
├── scripts/                    # Automation (research, ingestion, validation, doc gen)
├── .github/workflows/          # CI/CD (daily research, PR validation, Pages deploy)
└── docs/                       # Documentation
```

## 📊 Research Pipeline

```
GitHub API → scripts/research_github.py → data/all_claws.json → Web UI
                                        → data/all_claws.csv
                                        → data/research_log.json
```

### Run Research Manually

```bash
# Unauthenticated (60 API calls/hr)
python3 scripts/research_github.py

# Authenticated (5000 API calls/hr — recommended)
GITHUB_TOKEN=ghp_xxx python3 scripts/research_github.py
```

## 🤖 Automated Pipelines

| Workflow | Trigger | Purpose |
|----------|---------|---------|
| Daily Research | Cron (6 AM UTC) | Pull live GitHub data for all repos |
| Validate Data | PR to `data/` | Check schema + taxonomy compliance |
| Deploy Pages | Push to main | Deploy web UI to GitHub Pages |

## 🔑 Features

- **Virtual scroll** — renders cards in batches for 228+ entries
- **17 color-coded categories** with donut chart visualization
- **Language + Category filters** with result counts
- **Full-text search** across name, language, description, category, repo
- **Card detail modal** with forks, issues, last updated, archive status
- **Keyboard shortcuts** — `/` search, `?` help, `t` theme, `Esc` clear
- **URL state persistence** — shareable filtered views
- **CSV + JSON export** of filtered data
- **Dark/Light theme** with localStorage persistence
- **Responsive** from 480px to 2K+ screens
- **WCAG 2.1 AA** accessible

## 📚 Docs

- [Research Documentation](docs/claw_research_documentation.md) — Full intelligence report
- [Security Dashboard](docs/SECURITY.md) — CVEs + advisories
- [Architecture](docs/ARCHITECTURE.md) — Technical deep-dive
- [Contributing](docs/CONTRIBUTING.md) — How to add projects
- [Project Brain](PROJECT_BRAIN.md) — Governance for AI agents

## 📄 License

MIT © [Kazi](https://github.com/mk-knight23)
