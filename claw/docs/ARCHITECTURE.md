# 🏗️ CLAW INTELLIGENCE — ARCHITECTURE

## System Overview

```
                    ┌──────────────────┐
                    │  6 Awesome Lists │
                    │  (GitHub)        │
                    └────────┬─────────┘
                             │ Monitor
                             ▼
                    ┌──────────────────┐         ┌──────────────────┐
                    │ ingest_awesome.py│────────▶ │ data/            │
                    │ (bulk ingestion) │         │ all_claws.json   │
                    └──────────────────┘         │ all_claws.csv    │
                                                 │ research_log.json│
                                                 └────────┬─────────┘
                                                          │
                    ┌──────────────────┐                  │
                    │ research_github  │◀─────────────────┘
                    │ .py (API engine) │──────── enriches ──▶ data/
                    └──────────────────┘
                                                          │
                    ┌──────────────────┐                  │
                    │ generate_docs.py │◀─────────────────┘
                    │ (auto-doc gen)   │──────── writes ───▶ docs/
                    └──────────────────┘
                                                          │
                    ┌──────────────────┐                  │
                    │   index.html     │◀── fetch() ──────┘
                    │   + src/js/*     │
                    │   + src/css/*    │
                    └────────┬─────────┘
                             │
                             ▼
                    ┌──────────────────┐
                    │  Web Browser     │
                    │  (User)          │
                    └──────────────────┘
```

## Frontend Module Map

| Module | Responsibility |
|--------|---------------|
| `src/js/app.js` | Main orchestrator — imports all modules, initializes app |
| `src/js/renderer.js` | Virtual scroll card rendering via IntersectionObserver |
| `src/js/filters.js` | Search, category filter, language filter, sort logic |
| `src/js/metrics.js` | Dashboard metric computation |
| `src/js/theme.js` | Dark/light mode toggle + localStorage |
| `src/js/charts.js` | SVG donut chart for category distribution |
| `src/js/modal.js` | Card detail modal with full metadata |
| `src/js/keyboard.js` | Keyboard shortcuts + help overlay |
| `src/js/url-state.js` | URL query param persistence for shareable views |
| `src/js/export.js` | CSV/JSON export of filtered data |

## CSS Architecture

| File | Scope |
|------|-------|
| `tokens.css` | All CSS custom properties (colors, spacing, fonts) |
| `base.css` | Reset, body, ambient blobs, glass utilities |
| `components.css` | Cards, badges, modals, charts, buttons |
| `layout.css` | Navbar, hero, metrics, controls, grid, footer |
| `responsive.css` | Breakpoints (1024/768/480) + reduced motion |

## Data Schema

```json
{
    "name": "string (required)",
    "repo": "string — github.com/owner/repo or 'Unknown'",
    "language": "string — primary language or 'Unknown'",
    "stars": "string — '354.0k', '80', 'Unknown'",
    "license": "string — SPDX ID or 'Unknown'",
    "category": "string — one of 17 valid categories",
    "description": "string",
    "forks": "number (from research, optional)",
    "open_issues": "number (from research, optional)",
    "last_updated": "ISO 8601 date (from research, optional)",
    "archived": "boolean (from research, optional)"
}
```

## CI/CD Pipeline

```
Push to main → deploy-pages.yml → GitHub Pages (live site)
Daily cron   → daily-research.yml → research → validate → commit
PR to data/  → validate-data.yml → schema check
```
