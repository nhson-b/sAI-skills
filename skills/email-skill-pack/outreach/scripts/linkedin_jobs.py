#!/usr/bin/env python3
"""LinkedIn public job search through Obscura: companies hiring now, as JSON.

The first lead source for hiring signals. Logged out only, never with an account.
Obscura (https://github.com/h4ckf0r0day/obscura, default build, never stealth)
renders LinkedIn's public job search page; each page holds about 60 jobs.

Rules:
  - At most --max-pages loads a run (default 15), --pause seconds apart (default 6).
  - A sign-in wall or block page means LinkedIn said no: stop for this run. Never
    log in, never a stealth build, never a proxy.
  - Job cards carry no company website: find it from the company name.

Usage:
  python linkedin_jobs.py --query "digital marketing manager" --location "United Kingdom"
  python linkedin_jobs.py --query "data analyst" --query "CRM" --location Australia --location "New Zealand" --days 14

Output: one JSON object per company, its roles newest first:
  {"company", "company_linkedin", "location", "open_roles", "latest_post",
   "roles": [{"title", "posted", "location", "url", "query"}]}
Exit codes: 0 ok, 3 Obscura missing, 4 nothing found (every page empty or blocked).
"""
import argparse
import datetime as dt
import html as html_mod
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from web_search import find_obscura, log  # noqa: E402


def render(obscura, url, timeout=40):
    with tempfile.NamedTemporaryFile(suffix=".html") as out:
        try:
            subprocess.run([obscura, "fetch", url, "--wait-until", "networkidle0", "--timeout", str(timeout),
                            "--dump", "html", "--output", out.name],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=timeout + 30, check=False)
            with open(out.name, encoding="utf-8", errors="replace") as f:
                return f.read() or None
        except (subprocess.TimeoutExpired, OSError):
            return None


def clean(s):
    return html_mod.unescape(re.sub(r"<[^>]+>|\s+", " ", s or "")).strip()


def parse(page):
    """Returns (jobs, problem)."""
    if not page:
        return [], "no page"
    m = re.search(r"<title>([^<]*)", page, re.I)
    title = m.group(1) if m else ""
    if ("authwall" in page[:20000] or "Sign Up | LinkedIn" in title or "Log In or Sign Up" in title
            or any(t in title for t in ("Just a moment", "Attention Required", "Security Check", "Access Denied"))):
        return [], "blocked (sign-in wall or bot check)"
    jobs = []
    for blk in re.split(r'<div[^>]+class="[^"]*base-search-card[ "]', page)[1:]:
        t = re.search(r"base-search-card__title[^>]*>(.*?)</h3>", blk, re.S)
        c = re.search(r"base-search-card__subtitle[^>]*>(.*?)</h4>", blk, re.S)
        d = re.search(r'<time[^>]+datetime="([^"]+)"', blk)
        u = re.search(r'href="(https://[a-z.]*linkedin\.com/jobs/view/[^"?]+)', blk)
        cl = re.search(r'href="(https://[a-z.]*linkedin\.com/company/[^"?]+)', blk)
        loc = re.search(r"job-search-card__location[^>]*>(.*?)</span>", blk, re.S)
        if t and c and d:
            jobs.append({"title": clean(t.group(1)), "company": clean(c.group(1)), "posted": d.group(1)[:10],
                         "url": u.group(1) if u else "", "company_linkedin": cl.group(1) if cl else "",
                         "location": clean(loc.group(1)) if loc else ""})
    return jobs, (None if jobs else "no job data on page")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--query", action="append", required=True, help="role or keywords; repeatable")
    ap.add_argument("--location", action="append", required=True, help="country or city as LinkedIn names it; repeatable")
    ap.add_argument("--days", type=int, default=30, help="posted in the last N days (default 30)")
    ap.add_argument("--max-pages", type=int, default=15)
    ap.add_argument("--pause", type=float, default=6.0)
    args = ap.parse_args()

    obscura = find_obscura()
    if not obscura:
        sys.exit(3)
    cutoff = (dt.date.today() - dt.timedelta(days=args.days)).isoformat()
    companies, loads = {}, 0
    # Query by query across locations, so every location gets the first queries within the cap.
    for q in args.query:
        for where in args.location:
            if loads >= args.max_pages:
                log(f"{loads} pages, the cap for this run.")
                break
            url = "https://www.linkedin.com/jobs/search?" + urllib.parse.urlencode(
                {"keywords": q, "location": where, "f_TPR": f"r{args.days * 86400}"})
            loads += 1
            jobs, problem = parse(render(obscura, url))
            if problem == "no job data on page":  # LinkedIn sometimes serves an empty shell: one retry
                time.sleep(args.pause)
                jobs, problem = parse(render(obscura, url))
            log(f"  {where} / {q}: {problem or f'{len(jobs)} jobs'}")
            if problem and problem.startswith("blocked"):
                log("LinkedIn is refusing automated visits: stopping for this run (never push through a block).")
                loads = args.max_pages
                break
            for j in jobs:
                if j["posted"] < cutoff or not j["company"]:
                    continue
                c = companies.setdefault(j["company"].lower(), {
                    "company": j["company"], "company_linkedin": j["company_linkedin"], "location": where, "roles": {}})
                c["roles"][j["url"] or j["title"]] = {"title": j["title"], "posted": j["posted"],
                                                      "location": j["location"], "url": j["url"], "query": q}
            time.sleep(args.pause)
        else:
            continue
        break

    out = []
    for c in companies.values():
        roles = sorted(c.pop("roles").values(), key=lambda r: r["posted"], reverse=True)
        out.append({**c, "open_roles": len(roles), "latest_post": roles[0]["posted"], "roles": roles})
    out.sort(key=lambda c: (c["open_roles"], c["latest_post"]), reverse=True)
    log(f"{loads} pages, {len(out)} companies.")
    json.dump(out, sys.stdout, indent=2, ensure_ascii=False)
    print()
    if not out:
        sys.exit(4)


if __name__ == "__main__":
    main()
