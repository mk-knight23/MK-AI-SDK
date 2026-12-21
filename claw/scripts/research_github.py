#!/usr/bin/env python3
"""
🦞 Claw Ecosystem — Continuous GitHub Research Engine v2.0
Pulls live metadata from GitHub API for every repo in the dataset.
Updates: stars, language, license, description, last_updated, forks, open_issues.
Rate limit: 60/hr unauthenticated, 5000/hr with GITHUB_TOKEN.

v2.0 Improvements:
- Exponential backoff retry (3 attempts, 1s→2s→4s)
- Star history tracking (appends to data/star_history.json)
- Better error reporting with categories
"""
import json, csv, os, sys, time
from urllib.request import urlopen, Request
from urllib.error import HTTPError, URLError

DATASET = "data/all_claws.json"
OUTPUT_JSON = "data/all_claws.json"
OUTPUT_CSV = "data/all_claws.csv"
RESEARCH_LOG = "data/research_log.json"
STAR_HISTORY = "data/star_history.json"

GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "")
HEADERS = {"Accept": "application/vnd.github.v3+json", "User-Agent": "ClawResearchBot/2.0"}
if GITHUB_TOKEN:
    HEADERS["Authorization"] = f"token {GITHUB_TOKEN}"

MAX_RETRIES = 3
RETRY_DELAYS = [1, 2, 4]  # seconds


def github_api(owner, repo):
    """Fetch repo metadata from GitHub API with exponential backoff retry."""
    url = f"https://api.github.com/repos/{owner}/{repo}"
    req = Request(url, headers=HEADERS)

    for attempt in range(MAX_RETRIES):
        try:
            with urlopen(req, timeout=15) as resp:
                return json.loads(resp.read().decode())
        except HTTPError as e:
            if e.code == 404:
                return {"error": "not_found"}
            elif e.code == 403:
                return {"error": "rate_limited"}
            elif e.code in (500, 502, 503) and attempt < MAX_RETRIES - 1:
                delay = RETRY_DELAYS[attempt]
                print(f"      ↻ Server error {e.code}, retrying in {delay}s (attempt {attempt + 1}/{MAX_RETRIES})")
                time.sleep(delay)
                continue
            return {"error": f"http_{e.code}"}
        except (URLError, TimeoutError) as e:
            if attempt < MAX_RETRIES - 1:
                delay = RETRY_DELAYS[attempt]
                print(f"      ↻ Network error, retrying in {delay}s (attempt {attempt + 1}/{MAX_RETRIES})")
                time.sleep(delay)
                continue
            return {"error": str(e)}
        except Exception as e:
            return {"error": str(e)}

    return {"error": "max_retries_exceeded"}


def check_rate_limit():
    """Check remaining API calls."""
    req = Request("https://api.github.com/rate_limit", headers=HEADERS)
    try:
        with urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode())
            core = data["resources"]["core"]
            return core["remaining"], core["limit"], core["reset"]
    except:
        return 0, 0, 0


def parse_repo_url(repo_str):
    """Extract owner/repo from repo field."""
    if not repo_str or repo_str == "Unknown":
        return None, None
    # Strip github.com/ prefix
    cleaned = repo_str.replace("https://", "").replace("http://", "").replace("github.com/", "")
    # Remove trailing slashes
    cleaned = cleaned.strip("/")
    parts = cleaned.split("/")
    if len(parts) >= 2:
        return parts[0], parts[1]
    return None, None


def load_star_history():
    """Load existing star history or initialize."""
    if os.path.exists(STAR_HISTORY):
        with open(STAR_HISTORY) as f:
            return json.load(f)
    return {}


def save_star_history(history):
    """Save star history."""
    with open(STAR_HISTORY, "w") as f:
        json.dump(history, f, indent=2)


def run_research():
    """Main research loop."""
    with open(DATASET) as f:
        data = json.load(f)

    remaining, limit, reset_time = check_rate_limit()
    auth_status = "AUTHENTICATED" if GITHUB_TOKEN else "UNAUTHENTICATED"
    print(f"\n🦞 CLAW ECOSYSTEM RESEARCH ENGINE v2.0")
    print(f"   Status: {auth_status} ({remaining}/{limit} API calls remaining)")
    print(f"   Dataset: {len(data)} entries")
    print(f"   Retry: {MAX_RETRIES} attempts with backoff {RETRY_DELAYS}s")
    print(f"   {'='*55}\n")

    # Track repos that need API calls
    researchable = []
    skipped = 0
    for entry in data:
        owner, repo = parse_repo_url(entry.get("repo", ""))
        if owner and repo:
            researchable.append((entry, owner, repo))
        else:
            skipped += 1

    print(f"   Researchable repos: {len(researchable)}")
    print(f"   Skipped (no valid repo): {skipped}")
    print(f"   {'='*55}\n")

    if remaining < len(researchable):
        print(f"   ⚠️  Only {remaining} API calls left. Will research {remaining} repos.")
        researchable = researchable[:remaining]

    log = {"timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ"), "results": {}}
    updated = 0
    not_found = 0
    errors = 0
    retried = 0

    # Load star history for trend tracking
    star_history = load_star_history()
    today = time.strftime("%Y-%m-%d")

    for i, (entry, owner, repo) in enumerate(researchable):
        api_data = github_api(owner, repo)
        name = entry["name"]

        if "error" in api_data:
            status = api_data["error"]
            if status == "rate_limited":
                print(f"   ⛔ RATE LIMITED at entry {i+1}. Stopping.")
                break
            elif status == "not_found":
                not_found += 1
                log["results"][name] = {"status": "not_found", "repo": f"{owner}/{repo}"}
                print(f"   [{i+1:3d}/{len(researchable)}] ❌ {name} — repo not found")
            elif status == "max_retries_exceeded":
                errors += 1
                retried += 1
                log["results"][name] = {"status": "error", "detail": "max_retries_exceeded"}
                print(f"   [{i+1:3d}/{len(researchable)}] ⚠️  {name} — max retries exceeded")
            else:
                errors += 1
                log["results"][name] = {"status": "error", "detail": status}
                print(f"   [{i+1:3d}/{len(researchable)}] ⚠️  {name} — {status}")
            continue

        # Update entry with live data
        live_stars = api_data.get("stargazers_count", 0)
        live_lang = api_data.get("language") or entry.get("language", "Unknown")
        live_license = "Unknown"
        if api_data.get("license") and api_data["license"].get("spdx_id"):
            live_license = api_data["license"]["spdx_id"]
        live_desc = api_data.get("description") or entry.get("description", "")
        live_forks = api_data.get("forks_count", 0)
        live_issues = api_data.get("open_issues_count", 0)
        live_updated = api_data.get("pushed_at", "Unknown")
        live_archived = api_data.get("archived", False)

        # Format stars nicely
        if live_stars >= 1000:
            stars_str = f"{live_stars/1000:.1f}k"
        else:
            stars_str = str(live_stars)

        old_stars = entry.get("stars", "Unknown")
        entry["stars"] = stars_str
        entry["language"] = live_lang
        if live_license != "NOASSERTION" and live_license != "Unknown":
            entry["license"] = live_license
        entry["description"] = live_desc if live_desc else entry.get("description", "")
        entry["forks"] = live_forks
        entry["open_issues"] = live_issues
        entry["last_updated"] = live_updated
        entry["archived"] = live_archived

        # Track star history
        if name not in star_history:
            star_history[name] = []
        # Avoid duplicate entries for same day
        if not star_history[name] or star_history[name][-1].get("date") != today:
            star_history[name].append({"date": today, "stars": live_stars})
        # Keep last 90 days only
        star_history[name] = star_history[name][-90:]

        updated += 1
        log["results"][name] = {
            "status": "updated",
            "stars": live_stars,
            "language": live_lang,
            "license": live_license,
            "forks": live_forks,
            "archived": live_archived
        }

        marker = "📦" if live_archived else "✅"
        print(f"   [{i+1:3d}/{len(researchable)}] {marker} {name:30s} ⭐{stars_str:>8s}  {live_lang:>12s}  {live_license}")

        # Tiny delay to be polite
        time.sleep(0.1)

    # Write updated dataset
    with open(OUTPUT_JSON, "w") as f:
        json.dump(data, f, indent=2)

    # Write CSV (all fields)
    csv_fields = ["name", "repo", "language", "stars", "forks", "open_issues", "license", "category", "last_updated", "archived", "description"]
    with open(OUTPUT_CSV, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=csv_fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(data)

    # Write research log
    log["summary"] = {
        "total": len(data),
        "researched": len(researchable),
        "updated": updated,
        "not_found": not_found,
        "errors": errors,
        "retried": retried,
        "skipped": skipped
    }
    with open(RESEARCH_LOG, "w") as f:
        json.dump(log, f, indent=2)

    # Write star history
    save_star_history(star_history)

    print(f"\n   {'='*55}")
    print(f"   ✅ RESEARCH COMPLETE")
    print(f"      Updated:   {updated}")
    print(f"      Not Found: {not_found}")
    print(f"      Errors:    {errors}")
    print(f"      Retried:   {retried}")
    print(f"      Skipped:   {skipped}")
    print(f"      Total:     {len(data)} entries")
    print(f"      Star History: {len(star_history)} projects tracked")
    print(f"   {'='*55}\n")

if __name__ == "__main__":
    run_research()
