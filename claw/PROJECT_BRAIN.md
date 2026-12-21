# 🧠 CLAW ECOSYSTEM: PROJECT BRAIN

**Version:** 3.0.0
**Dataset:** 228+ Projects | 17 Categories | Automated GitHub Research
**Ecosystem Integration:** AI-VIBE & RALPH Autonomous Organization
**Author:** Kazi (mk-knight23) / AI Agents
**Core Paradigm:** *Build systems that improve themselves.*

---

## 🛑 MANDATORY STOP
**If you are an AI agent or human contributor, YOU MUST READ THIS BEFORE PROCEEDING with any code, architecture, or data modification on this project.**

---

## 1. Project Purpose
This repository serves as the **definitive, continuously-updated intelligence hub** for the **Claw AI Agent Ecosystem**. The Claw ecosystem has fragmented rapidly ("Lobster Fever"), spawning 228+ autonomous agent frameworks, tools, and integrations across 17 categories.

**This project achieves five key goals:**
1. **Consolidation**: Extract raw research from GitHub awesome lists and repos into structured formats (JSON, CSV, MD).
2. **Continuous Research**: Automatically pull live metadata from GitHub API via daily automated pipeline — stars, language, license, forks, issues, archive status.
3. **Presentation**: Premium glassmorphic frontend with virtual scroll, category/language filters, SVG charts, keyboard navigation, card modals, URL state persistence, and CSV/JSON export.
4. **Automation**: GitHub Actions for daily research, PR validation, and GitHub Pages deployment.
5. **Autonomous Integration**: Data architecture allows programmatic consumption by `RALPH` and multi-agent orchestration tools.

---

## 2. Core Operating Principles (for AI Agents)

When working on this repository, strictly abide by Kazi's Global Directives:
- **ZEUS (Orchestration):** Never advance phases or blind-merge without verification.
- **ATLAS (Engineering):** Use strong typings, handle all edge cases, and build for scale.
- **PIXEL (Design):** Strive for visual mastery. UIs must use glassmorphism, dynamic animations, modern typography, and rich aesthetics.
- **SENTINEL (Security):** Avoid leaking any secrets, always sanitize inputs, and ensure robust client-side boundaries.

---

## 3. Project Structure

```
ALL-CLAW-Till-DATE/
├── index.html                          # Entry point
├── README.md                           # Project README with live stats
├── PROJECT_BRAIN.md                    # This governance document
├── .gitignore                          # Standard ignores
│
├── src/                                # 🌐 FRONTEND
│   ├── css/
│   │   ├── tokens.css                  # Design tokens (all CSS variables)
│   │   ├── base.css                    # Reset, body, ambient bg, glass utils
│   │   ├── components.css              # Cards, modals, charts, buttons
│   │   ├── layout.css                  # Navbar, hero, grid, footer
│   │   └── responsive.css              # Breakpoints + reduced motion
│   ├── js/
│   │   ├── app.js                      # Main orchestrator
│   │   ├── renderer.js                 # Virtual scroll card rendering
│   │   ├── filters.js                  # Search, category, language, sort
│   │   ├── metrics.js                  # Dashboard metrics
│   │   ├── theme.js                    # Dark/light toggle
│   │   ├── charts.js                   # SVG donut chart
│   │   ├── modal.js                    # Card detail modal
│   │   ├── keyboard.js                 # Keyboard navigation
│   │   ├── url-state.js                # URL query param persistence
│   │   └── export.js                   # CSV/JSON export
│   └── assets/
│       └── favicon.svg                 # Lobster favicon
│
├── data/                               # 📊 DATA
│   ├── all_claws.json                  # Primary dataset (228+ entries)
│   ├── all_claws.csv                   # Spreadsheet export
│   └── research_log.json              # Last research run log
│
├── scripts/                            # 🔧 AUTOMATION
│   ├── research_github.py              # Live GitHub API research engine
│   ├── ingest_awesome.py               # Unified ingestion + validation
│   ├── generate_docs.py                # Auto-doc generator
│   ├── validate_data.py                # Data integrity validator
│   └── _legacy/                        # Archived deprecated scripts
│
├── .github/workflows/                  # 🤖 CI/CD
│   ├── daily-research.yml              # Daily cron: research + docs + commit
│   ├── validate-data.yml               # PR validation
│   └── deploy-pages.yml                # GitHub Pages deployment
│
└── docs/                               # 📚 DOCUMENTATION
    ├── claw_research_documentation.md  # Intelligence report
    ├── ARCHITECTURE.md                 # Technical architecture
    ├── SECURITY.md                     # CVE dashboard (auto-generated)
    └── CONTRIBUTING.md                 # How to add projects
```

---

## 4. Automated Research Pipeline

### Architecture
```
GitHub API → scripts/research_github.py → data/all_claws.json → Web UI
                                        → data/all_claws.csv
                                        → data/research_log.json
```

### Scripts

| Script | Purpose | Run Frequency |
|--------|---------|---------------|
| `scripts/research_github.py` | Pull live metadata for all repos | **Daily (automated via GitHub Actions)** |
| `scripts/ingest_awesome.py` | Unified ingestion from awesome lists | When awesome lists update |
| `scripts/validate_data.py` | Data integrity checker | On every PR (automated) |
| `scripts/generate_docs.py` | Auto-generate SECURITY.md | Daily (automated) |

### Running Research

```bash
# Unauthenticated (60 API calls/hr)
python3 scripts/research_github.py

# With GitHub token (5000 API calls/hr — recommended)
GITHUB_TOKEN=ghp_xxx python3 scripts/research_github.py
```

### Adding New Projects

```bash
# 1. Create entries JSON
# 2. Dry run first
python3 scripts/ingest_awesome.py --file entries.json --dry-run
# 3. Ingest
python3 scripts/ingest_awesome.py --file entries.json
# 4. Research
python3 scripts/research_github.py
# 5. Validate
python3 scripts/validate_data.py
# 6. Commit
git commit -m "feat: add {project_name} to intelligence dataset"
```

---

## 5. Data Architecture

### Data Dictionary
Every Claw agent entry captures:
- **name**: Project name (required)
- **repo**: GitHub repository path `github.com/owner/repo` (required)
- **language**: Primary programming language (required)
- **stars**: Star count — live from GitHub API (required)
- **license**: SPDX license identifier (required)
- **category**: One of 17 ecosystem categories (required)
- **description**: What the project does (required)
- **forks**: Fork count (from research, optional)
- **open_issues**: Open issues count (from research, optional)
- **last_updated**: Last push date (from research, optional)
- **archived**: Whether the repo is archived (from research, optional)

### 17 Ecosystem Categories

| Category | Count | Category | Count |
|----------|-------|----------|-------|
| Core Variant | 20 | Automation | 9 |
| Derivatives & Variants | 45 | Research & Academic | 9 |
| Chinese Lobster Fever | 13 | Experimental & Niche | 8 |
| Security & Tools | 15 | Agent Company | 6 |
| Infrastructure & Orchestration | 10 | Coding & Dev Tools | 6 |
| Awesome Lists | 17 | Content & Creator | 5 |
| Skills & Extensions | 27 | Business & Prediction | 3 |
| Deployment & Ops | 20 | Agent Community | 2 |
| Channels & Integrations | 13 | | |

---

## 6. Frontend Features

- **Virtual scroll** — IntersectionObserver renders cards in batches of 36
- **17 color-coded categories** with SVG donut chart
- **Language + Category filters** with dynamic counts
- **Full-text search** across name, language, description, category, repo
- **Card detail modal** with full metadata
- **Keyboard shortcuts** — `/` search, `?` help, `t` theme, `Esc` clear
- **URL state persistence** — `?cat=Security&lang=Rust&sort=stars&q=nano`
- **CSV + JSON export** of currently filtered view
- **Dark/Light theme** with localStorage persistence
- **Responsive** — 480px to 2K+ screens
- **WCAG 2.1 AA** accessible
- **Zero dependencies** — vanilla HTML/CSS/JS

---

## 7. CI/CD Pipelines

| Workflow | Trigger | Purpose |
|----------|---------|---------|
| `daily-research.yml` | Cron 6 AM UTC | Pull GitHub data → generate docs → validate → auto-commit |
| `validate-data.yml` | PR to `data/` | Schema + taxonomy validation |
| `deploy-pages.yml` | Push to main | Deploy to GitHub Pages |

---

## 8. Live Research Results (Latest)

**Last Research**: April 10, 2026
**Top Star Counts**:
- OpenClaw: 354,000 ⭐
- Cherry Studio: 43,300 ⭐
- Nanobot: 38,900 ⭐
- AstrBot: 29,600 ⭐
- PicoClaw: 28,000 ⭐
- NanoClaw: 27,000 ⭐
- NemoClaw: 18,900 ⭐
- OpenFang: 16,500 ⭐
- IronClaw: 11,600 ⭐
- Moltworker: 9,800 ⭐

---
*Continuous research engine active. Automated pipeline running daily. System ready.*
