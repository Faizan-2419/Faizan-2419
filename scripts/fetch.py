"""Collect real public GitHub data for the profile. No secrets required.

Sources
  * contribution calendar: https://github.com/users/<user>/contributions (public HTML)
  * repositories: REST API (uses GITHUB_TOKEN / GH_TOKEN when present, which lifts the rate limit),
    falling back to the public repositories page.
If a source fails, the previous snapshot for that part is kept, never invented data.
"""
import datetime as dt, html as htmllib, json, os, re, sys, urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "data", "github.json")
USER = os.environ.get("PROFILE_USER") or os.environ.get("GITHUB_REPOSITORY_OWNER") or "Faizan-2419"
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
COLORS = {"Python": "#3572A5", "HTML": "#e34c26", "Jupyter Notebook": "#DA5B0B", "CSS": "#563d7c", "JavaScript": "#f1e05a",
          "C++": "#f34b7d", "C": "#555555", "TypeScript": "#3178c6", "PLpgSQL": "#336790", "SQL": "#e38c00", "Shell": "#89e051"}


def http(url, api=False):
    h = {"User-Agent": "profile-intelligence/1.0"}
    if api:
        h["Accept"] = "application/vnd.github+json"
        if TOKEN:
            h["Authorization"] = f"Bearer {TOKEN}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def parse_calendar(page):
    """Return list of {date, level, count, week, weekday} from the public contributions HTML."""
    tips = {}
    for m in re.finditer(r'<tool-tip[^>]*\bfor="([^"]+)"[^>]*>([^<]*)</tool-tip>', page):
        t = htmllib.unescape(m.group(2))
        n = re.match(r"(\d[\d,]*)\s+contribution", t)
        tips[m.group(1)] = int(n.group(1).replace(",", "")) if n else 0
    days = []
    for m in re.finditer(r"<td\b[^>]*ContributionCalendar-day[^>]*>", page):
        tag = m.group(0)
        d = re.search(r'data-date="([\d-]+)"', tag)
        i = re.search(r'\bid="(contribution-day-component-(\d+)-(\d+))"', tag)
        lv = re.search(r'data-level="(\d)"', tag)
        if not (d and i and lv):
            continue
        days.append({"date": d.group(1), "level": int(lv.group(1)), "count": tips.get(i.group(1), 0),
                     "weekday": int(i.group(2)), "week": int(i.group(3))})
    days.sort(key=lambda x: x["date"])
    return days


def calendar_stats(days):
    counts = [d["count"] for d in days]
    total = sum(counts)
    longest = run = 0
    for c in counts:
        run = run + 1 if c > 0 else 0
        longest = max(longest, run)
    cur, i = 0, len(counts) - 1
    if i >= 0 and counts[i] == 0:  # today may still be empty
        i -= 1
    while i >= 0 and counts[i] > 0:
        cur += 1
        i -= 1
    best = max(days, key=lambda d: d["count"]) if days else None
    months = {}
    for d in days:
        months[d["date"][:7]] = months.get(d["date"][:7], 0) + d["count"]
    return {"total": total, "active_days": sum(1 for c in counts if c > 0), "longest_streak": longest,
            "current_streak": cur, "best_day": {"date": best["date"], "count": best["count"]} if best and best["count"] else None,
            "months": months}


def fetch_calendar():
    page = http(f"https://github.com/users/{USER}/contributions")
    days = parse_calendar(page)
    if len(days) < 300:
        raise RuntimeError(f"calendar looked incomplete ({len(days)} days)")
    return {"from": days[0]["date"], "to": days[-1]["date"], "days": days, "stats": calendar_stats(days)}


def repos_api():
    out = []
    for r in json.loads(http(f"https://api.github.com/users/{USER}/repos?per_page=100&sort=updated", True)):
        out.append({"name": r["name"], "description": r.get("description") or "", "language": r.get("language"),
                    "stars": r["stargazers_count"], "forks": r["forks_count"], "fork": r["fork"], "url": r["html_url"],
                    "updated": r["updated_at"], "topics": r.get("topics", [])})
    return out


def repos_scrape():
    page, out = http(f"https://github.com/{USER}?tab=repositories"), []
    for blk in re.split(r'<li class="[^"]*" itemprop="owns"', page)[1:]:
        n = re.search(r'itemprop="name codeRepository"\s*>\s*([^<\s]+)', blk)
        if not n:
            continue
        desc = re.search(r'itemprop="description">\s*([^<]*?)\s*</p>', blk)
        lang = re.search(r'itemprop="programmingLanguage">([^<]+)<', blk)
        upd = re.search(r'<relative-time datetime="([^"]+)"', blk)
        out.append({"name": n.group(1), "description": htmllib.unescape(desc.group(1)) if desc else "",
                    "language": lang.group(1) if lang else None, "stars": 0, "forks": 0, "fork": "Forked from" in blk,
                    "url": f"https://github.com/{USER}/{n.group(1)}", "updated": upd.group(1) if upd else "", "topics": []})
    if not out:
        raise RuntimeError("no repositories parsed")
    return out


def language_mix(repos):
    """Bytes via API when every call works, otherwise number of repositories per primary language."""
    totals, ok = {}, True
    for r in repos:
        if r["fork"]:
            continue
        try:
            for k, v in json.loads(http(f"https://api.github.com/repos/{USER}/{r['name']}/languages", True)).items():
                totals[k] = totals.get(k, 0) + v
        except Exception:
            ok = False
            break
    basis = "bytes"
    if not ok or not totals:
        basis, totals = "repositories", {}
        for r in repos:
            if r["language"] and not r["fork"]:
                totals[r["language"]] = totals.get(r["language"], 0) + 1
    s = sum(totals.values()) or 1
    return basis, [{"name": k, "value": v, "share": round(100 * v / s, 1), "color": COLORS.get(k, "#8b8bb0")}
                   for k, v in sorted(totals.items(), key=lambda kv: -kv[1])]


def main():
    prev = {}
    if os.path.exists(OUT):
        prev = json.load(open(OUT, encoding="utf-8"))
    data = {"generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "user": prev.get("user", {"login": USER})}
    try:
        u = json.loads(http(f"https://api.github.com/users/{USER}", True))
        data["user"] = {k: u.get(k) for k in ("login", "name", "bio", "public_repos", "followers", "following", "created_at", "html_url")}
    except Exception as e:
        print("user API failed:", e, file=sys.stderr)
    try:
        try:
            repos = repos_api()
        except Exception as e:
            print("repos API failed, scraping:", e, file=sys.stderr)
            repos = repos_scrape()
        data["repos"] = repos
        data["languages_basis"], data["languages"] = language_mix(repos)
        data["user"].setdefault("public_repos", len(repos))
        if not data["user"].get("public_repos"):
            data["user"]["public_repos"] = len(repos)
    except Exception as e:
        print("repositories failed, keeping previous:", e, file=sys.stderr)
        for k in ("repos", "languages", "languages_basis"):
            if k in prev:
                data[k] = prev[k]
    try:
        data["contributions"] = fetch_calendar()
    except Exception as e:
        print("calendar failed, keeping previous:", e, file=sys.stderr)
        if "contributions" in prev:
            data["contributions"] = prev["contributions"]
    json.dump(data, open(OUT, "w", encoding="utf-8"), indent=1)
    c = data.get("contributions", {}).get("stats", {})
    print("saved:", len(data.get("repos", [])), "repos,", c.get("total"), "contributions")


if __name__ == "__main__":
    main()
