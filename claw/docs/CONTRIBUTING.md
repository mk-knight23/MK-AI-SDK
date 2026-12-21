# 🤝 CONTRIBUTING — How to Add Projects

## Quick Steps

1. **Check** if the project already exists in `data/all_claws.json`
2. **Create** a JSON file with new entries
3. **Run** the ingestion and research scripts
4. **Test** the web UI
5. **Submit** a PR

## Entry Schema

```json
{
    "name": "ProjectName",
    "repo": "github.com/owner/repo",
    "language": "TypeScript",
    "stars": "Unknown",
    "license": "Unknown",
    "category": "Core Variant",
    "description": "Brief description of what the project does."
}
```

## Valid Categories (17)

| Category | Category |
|----------|----------|
| Core Variant | Infrastructure & Orchestration |
| Derivatives & Variants | Awesome Lists |
| Chinese Lobster Fever | Experimental & Niche |
| Security & Tools | Skills & Extensions |
| Deployment & Ops | Research & Academic |
| Automation | Coding & Dev Tools |
| Channels & Integrations | Agent Company |
| Content & Creator | Business & Prediction |
| Agent Community | |

## Ingestion Workflow

```bash
# 1. Create entries file
cat > new_entries.json << 'EOF'
[
    {
        "name": "AwesomeAgent",
        "repo": "github.com/user/awesome-agent",
        "language": "Rust",
        "stars": "Unknown",
        "license": "MIT",
        "category": "Core Variant",
        "description": "Description here."
    }
]
EOF

# 2. Ingest (dry run first)
python3 scripts/ingest_awesome.py --file new_entries.json --dry-run

# 3. Ingest for real
python3 scripts/ingest_awesome.py --file new_entries.json

# 4. Run research to get live data
GITHUB_TOKEN=ghp_xxx python3 scripts/research_github.py

# 5. Validate
python3 scripts/validate_data.py

# 6. Test locally
python3 -m http.server 8000
# Open http://localhost:8000

# 7. Commit
git add data/
git commit -m "feat: add AwesomeAgent to intelligence dataset"
```

## PR Checklist

- [ ] Entry has all required fields
- [ ] Category is one of the 17 valid categories
- [ ] No duplicate by name or repo URL
- [ ] `python3 scripts/validate_data.py` passes
- [ ] Web UI renders correctly

## Data Sources

We track these awesome lists for new projects:

| Repository | Priority |
|-----------|----------|
| `LHL3341/awesome-claws` | HIGH |
| `machinae/awesome-claws` | HIGH |
| `qhkm/awesome-claw` | HIGH |
| `rohitg00/awesome-openclaw` | HIGH |
| `VoltAgent/awesome-openclaw-skills` | MEDIUM |
| `mergisi/awesome-openclaw-agents` | MEDIUM |
