#!/usr/bin/env python3
"""
🦞 Claw Ecosystem — Auto Documentation Generator v2.0
Reads all_claws.json and generates up-to-date documentation.
Now also auto-updates README.md live stats table.

Usage:
    python3 scripts/generate_docs.py
"""
import json, os, re, time

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DATASET = os.path.join(PROJECT_ROOT, "data", "all_claws.json")
DOCS_DIR = os.path.join(PROJECT_ROOT, "docs")
SECURITY_DOC = os.path.join(DOCS_DIR, "SECURITY.md")
README = os.path.join(PROJECT_ROOT, "README.md")

def parse_stars(s):
    if not s or s == "Unknown":
        return 0
    s = str(s).replace(",", "").strip()
    if s.endswith("k"):
        return float(s[:-1]) * 1000
    return float(s) if s.replace(".", "").isdigit() else 0

def format_stars_compact(v):
    """Format star count for display."""
    if v >= 1000:
        return f"{v/1000:.0f}K"
    return str(int(v))

def generate():
    with open(DATASET) as f:
        data = json.load(f)

    # Category stats
    cats = {}
    for d in data:
        cat = d.get("category", "Unknown")
        cats[cat] = cats.get(cat, 0) + 1

    # Language stats
    langs = {}
    for d in data:
        lang = d.get("language", "Unknown")
        if lang and lang != "Various":
            langs[lang] = langs.get(lang, 0) + 1

    # Top by stars
    by_stars = sorted(data, key=lambda d: parse_stars(d.get("stars", 0)), reverse=True)
    top10 = by_stars[:10]

    # Verified count
    verified = sum(1 for d in data if d.get("forks") is not None)

    # Total stars
    total_stars = sum(parse_stars(d.get("stars", 0)) for d in data)

    # Top project
    top_project = top10[0] if top10 else None
    top_name = top_project["name"] if top_project else "Unknown"
    top_stars_val = parse_stars(top_project.get("stars", 0)) if top_project else 0

    # Generate security doc
    security_md = f"""# 🔒 CLAW ECOSYSTEM — SECURITY DASHBOARD

**Auto-generated:** {time.strftime("%B %d, %Y")}
**Dataset:** {len(data)} projects tracked

---

## Known Critical CVEs

| CVE | Severity | Description | Fixed In |
|-----|----------|-------------|----------|
| CVE-2026-25253 | CVSS 8.8 | One-click RCE via WebSocket hijacking | v2026.1.29 |
| CVE-2026-24763 | High | Docker PATH command injection | v2026.1.29 |
| CVE-2026-25593 | Critical | Unauthenticated local RCE | v2026.1.30 |
| CVE-2026-25475 | High | Local file inclusion | v2026.1.30 |

## Supply Chain: ClawHavoc Attack

- **~20% of ClawHub skills** contained malicious code (824+ packages)
- **135,000+** publicly exposed instances across 82 countries
- **Microsoft Advisory**: Treat OpenClaw as "untrusted code execution with persistent credentials"

## Security-Focused Projects

| Name | Description |
|------|-------------|
"""
    security_projects = [d for d in data if d.get("category") == "Security & Tools"]
    for p in security_projects:
        security_md += f"| {p['name']} | {p.get('description', '—')} |\n"

    security_md += """
## Recommendations

1. **Always run with `GITHUB_TOKEN`** — authenticated research provides more complete data
2. **Use NanoClaw or IronClaw** for security-critical deployments
3. **Audit all skills** before installation — ClawHavoc proved the marketplace is vulnerable
4. **Keep OpenClaw updated** — critical CVEs are patched within days
5. **Container isolation** — mandatory for production deployments
"""

    with open(SECURITY_DOC, "w") as f:
        f.write(security_md)

    # Auto-update README.md live stats
    if os.path.exists(README):
        with open(README) as f:
            readme_content = f.read()

        # Replace Live Stats table
        new_stats_table = f"""## 🌟 Live Stats

| Metric | Value |
|--------|-------|
| Total Projects | {len(data)}+ |
| Categories | {len(cats)} |
| GitHub Verified | {verified} |
| Top Project | {top_name} ({format_stars_compact(top_stars_val)} ⭐) |
| Languages | {len(langs)}+ |
| Data Freshness | Daily automated via GitHub Actions |"""

        # Pattern: match from "## 🌟 Live Stats" to the next "##" section
        pattern = r"## 🌟 Live Stats\n.*?(?=\n## )"
        if re.search(pattern, readme_content, re.DOTALL):
            readme_content = re.sub(pattern, new_stats_table, readme_content, flags=re.DOTALL)
            with open(README, "w") as f:
                f.write(readme_content)
            print(f"   ✅ Updated: README.md live stats")
        else:
            print(f"   ⚠️  Could not find Live Stats section in README.md — skipped")
    else:
        print(f"   ⚠️  README.md not found — skipped")

    print(f"\n🦞 CLAW ECOSYSTEM — DOCS GENERATED")
    print(f"   {'='*50}")
    print(f"   Total entries:  {len(data)}")
    print(f"   Verified:       {verified}")
    print(f"   Categories:     {len(cats)}")
    print(f"   Languages:      {len(langs)}")
    print(f"   Total stars:    {total_stars:,.0f}")
    print(f"   {'='*50}")
    print(f"   ✅ Generated: docs/SECURITY.md")
    print()

    # Top 10
    print(f"   🏆 TOP 10 BY STARS:")
    for i, d in enumerate(top10):
        stars = parse_stars(d.get("stars", 0))
        print(f"      {i+1:2d}. {d['name']:25s} ⭐ {stars:>10,.0f}")
    print()

if __name__ == "__main__":
    generate()
