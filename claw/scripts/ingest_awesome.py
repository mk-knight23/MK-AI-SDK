#!/usr/bin/env python3
"""
🦞 Claw Ecosystem — Unified Ingestion Script
Merges functionality from ingest_awesome_lhl.py and update_data.py.

Usage:
    python3 scripts/ingest_awesome.py                      # Ingest from embedded entries
    python3 scripts/ingest_awesome.py --file entries.json   # Ingest from JSON file
    python3 scripts/ingest_awesome.py --validate            # Validate only, no ingest
"""
import json, csv, sys, os, argparse

# Paths relative to project root
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
DATASET = os.path.join(PROJECT_ROOT, "data", "all_claws.json")
OUTPUT_CSV = os.path.join(PROJECT_ROOT, "data", "all_claws.csv")

# Official 17-category taxonomy
VALID_CATEGORIES = {
    "Core Variant",
    "Derivatives & Variants",
    "Chinese Lobster Fever",
    "Security & Tools",
    "Infrastructure & Orchestration",
    "Awesome Lists",
    "Experimental & Niche",
    "Skills & Extensions",
    "Deployment & Ops",
    "Research & Academic",
    "Automation",
    "Coding & Dev Tools",
    "Channels & Integrations",
    "Agent Company",
    "Content & Creator",
    "Business & Prediction",
    "Agent Community",
}

REQUIRED_FIELDS = ["name", "repo", "language", "stars", "license", "category", "description"]

def load_dataset():
    """Load the primary dataset."""
    with open(DATASET) as f:
        return json.load(f)

def save_dataset(data):
    """Save primary dataset as JSON and CSV."""
    # JSON
    with open(DATASET, "w") as f:
        json.dump(data, f, indent=2)

    # CSV with proper headers
    csv_fields = REQUIRED_FIELDS
    with open(OUTPUT_CSV, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=csv_fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(data)

def validate_entry(entry, idx=0):
    """Validate a single entry against the schema."""
    issues = []
    for field in REQUIRED_FIELDS:
        if field not in entry:
            issues.append(f"  [{idx}] Missing field: {field}")

    cat = entry.get("category", "")
    if cat and cat not in VALID_CATEGORIES:
        issues.append(f"  [{idx}] Invalid category: '{cat}' — must be one of {len(VALID_CATEGORIES)} valid categories")

    return issues

def deduplicate(existing, new_entries):
    """Deduplicate by name AND repo URL."""
    existing_names = {item["name"].lower() for item in existing}
    existing_repos = {item.get("repo", "").lower() for item in existing}
    added = []
    skipped = []

    for entry in new_entries:
        name_lower = entry["name"].lower()
        repo_lower = entry.get("repo", "").lower()

        if name_lower in existing_names:
            skipped.append(f"  ⏭️  {entry['name']} — name already exists")
        elif repo_lower and repo_lower != "unknown" and repo_lower in existing_repos:
            skipped.append(f"  ⏭️  {entry['name']} — repo already exists ({entry['repo']})")
        else:
            added.append(entry)

    return added, skipped

def ingest(new_entries, dry_run=False):
    """Main ingestion pipeline."""
    print(f"\n🦞 CLAW ECOSYSTEM — UNIFIED INGESTION")
    print(f"   {'='*50}\n")

    # Validate
    all_issues = []
    for i, entry in enumerate(new_entries):
        issues = validate_entry(entry, i)
        all_issues.extend(issues)

    if all_issues:
        print(f"   ⚠️  Validation issues found:")
        for issue in all_issues:
            print(issue)
        print()

    # Load existing
    data = load_dataset()
    print(f"   Existing entries: {len(data)}")
    print(f"   New candidates:   {len(new_entries)}")

    # Deduplicate
    to_add, skipped = deduplicate(data, new_entries)

    if skipped:
        print(f"\n   Skipped (duplicates):")
        for s in skipped:
            print(s)

    print(f"\n   Entries to add: {len(to_add)}")

    if dry_run:
        print(f"\n   🔍 DRY RUN — no changes made")
        return

    if len(to_add) == 0:
        print(f"\n   ℹ️  Nothing new to add")
        return

    # Add and save
    data.extend(to_add)
    save_dataset(data)

    # Report
    cats = {}
    for d in data:
        cats[d["category"]] = cats.get(d["category"], 0) + 1

    print(f"\n   ✅ INGESTION COMPLETE: {len(data)} total entries ({len(to_add)} new)")
    print(f"   {'='*50}")
    for k, v in sorted(cats.items(), key=lambda x: -x[1]):
        print(f"     {v:3d}  {k}")
    print()

def main():
    parser = argparse.ArgumentParser(description="Claw Ecosystem Unified Ingestion")
    parser.add_argument("--file", help="JSON file with entries to ingest")
    parser.add_argument("--validate", action="store_true", help="Validate existing dataset only")
    parser.add_argument("--dry-run", action="store_true", help="Preview without writing")
    args = parser.parse_args()

    if args.validate:
        data = load_dataset()
        print(f"\n🦞 VALIDATING {len(data)} entries...")
        all_issues = []
        for i, entry in enumerate(data):
            issues = validate_entry(entry, i)
            all_issues.extend(issues)

        if all_issues:
            print(f"\n   ⚠️  {len(all_issues)} issues found:")
            for issue in all_issues:
                print(issue)
        else:
            print(f"\n   ✅ All entries valid")

        # Stats
        cats = {}
        for d in data:
            cats[d["category"]] = cats.get(d["category"], 0) + 1
        print(f"\n   Categories: {len(cats)}")
        for k, v in sorted(cats.items(), key=lambda x: -x[1]):
            print(f"     {v:3d}  {k}")
        return

    if args.file:
        with open(args.file) as f:
            entries = json.load(f)
        ingest(entries, dry_run=args.dry_run)
    else:
        print("Usage: python3 scripts/ingest_awesome.py --file entries.json")
        print("       python3 scripts/ingest_awesome.py --validate")

if __name__ == "__main__":
    main()
