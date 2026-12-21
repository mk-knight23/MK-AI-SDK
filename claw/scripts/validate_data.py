#!/usr/bin/env python3
"""
🦞 Claw Ecosystem — Data Integrity Validator
Validates all entries in all_claws.json against schema and taxonomy.

Usage:
    python3 scripts/validate_data.py
"""
import json, os, sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DATASET = os.path.join(PROJECT_ROOT, "data", "all_claws.json")

VALID_CATEGORIES = {
    "Core Variant", "Derivatives & Variants", "Chinese Lobster Fever",
    "Security & Tools", "Infrastructure & Orchestration", "Awesome Lists",
    "Experimental & Niche", "Skills & Extensions", "Deployment & Ops",
    "Research & Academic", "Automation", "Coding & Dev Tools",
    "Channels & Integrations", "Agent Company", "Content & Creator",
    "Business & Prediction", "Agent Community",
}

REQUIRED_FIELDS = ["name", "repo", "language", "stars", "license", "category", "description"]

def validate():
    with open(DATASET) as f:
        data = json.load(f)

    issues = []
    warnings = []
    names_seen = {}
    repos_seen = {}

    for i, entry in enumerate(data):
        name = entry.get("name", f"<unnamed #{i}>")

        # Required fields
        for field in REQUIRED_FIELDS:
            if field not in entry:
                issues.append(f"❌ [{i}] '{name}': missing field '{field}'")

        # Category validation
        cat = entry.get("category", "")
        if cat and cat not in VALID_CATEGORIES:
            issues.append(f"❌ [{i}] '{name}': invalid category '{cat}'")

        # Unknown stars
        stars = entry.get("stars", "Unknown")
        if stars == "Unknown" or stars is None:
            warnings.append(f"⚠️  [{i}] '{name}': stars is Unknown (never researched)")

        # No repo
        repo = entry.get("repo", "Unknown")
        if not repo or repo == "Unknown":
            warnings.append(f"⚠️  [{i}] '{name}': no repo URL")

        # Duplicate name
        name_lower = name.lower()
        if name_lower in names_seen:
            issues.append(f"❌ [{i}] '{name}': duplicate name (first at index {names_seen[name_lower]})")
        else:
            names_seen[name_lower] = i

        # Duplicate repo
        repo_lower = (repo or "").lower()
        if repo_lower and repo_lower != "unknown" and repo_lower in repos_seen:
            issues.append(f"❌ [{i}] '{name}': duplicate repo '{repo}' (first at index {repos_seen[repo_lower]})")
        elif repo_lower and repo_lower != "unknown":
            repos_seen[repo_lower] = i

    # Report
    print(f"\n🦞 CLAW ECOSYSTEM — DATA VALIDATION")
    print(f"   {'='*50}")
    print(f"   Total entries:  {len(data)}")
    print(f"   Categories:     {len(set(e.get('category','') for e in data))}")
    print(f"   {'='*50}\n")

    if issues:
        print(f"   ❌ ERRORS ({len(issues)}):")
        for issue in issues:
            print(f"      {issue}")
        print()

    if warnings:
        print(f"   ⚠️  WARNINGS ({len(warnings)}):")
        for w in warnings[:20]:
            print(f"      {w}")
        if len(warnings) > 20:
            print(f"      ... and {len(warnings) - 20} more")
        print()

    if not issues:
        print(f"   ✅ NO ERRORS — dataset is valid")
    else:
        print(f"   ⛔ {len(issues)} error(s) must be fixed")
        sys.exit(1)

    print()

if __name__ == "__main__":
    validate()
