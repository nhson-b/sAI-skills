#!/usr/bin/env python3
"""Web search through Obscura: render a search results page and return the results as JSON.

Use this instead of the WebSearch tool. Obscura (https://github.com/h4ckf0r0day/obscura,
default build, never stealth) is a headless browser: it opens the search engine's own
results page, like a person would. Engines: Brave Search first, Bing as the fallback.
DuckDuckGo and Google answer with a bot check, so they're not used. A bot check means
move on: never use a stealth build or a proxy to get past one.

Usage:
  python web_search.py "hiring \\"digital marketing manager\\" Manchester"
  python web_search.py "query one" "query two" --max 10
  python web_search.py --engine bing "seek digital marketing Sydney"
  python web_search.py --print-obscura      # path to the binary (downloads it on first use)

Output: one JSON object per query:
  {"query": ..., "engine": "brave", "results": [{"title", "url", "snippet"}], "problem": null}

Exit codes: 0 ok, 3 Obscura missing and could not be installed, 4 every query failed.
"""
import argparse
import base64
import html
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.parse
import urllib.request

OBSCURA_URL = "https://github.com/h4ckf0r0day/obscura/releases/latest/download/obscura-{arch}-linux.tar.gz"
ENGINES = {
    "brave": "https://search.brave.com/search?q={q}&source=web",
    "bing": "https://www.bing.com/search?q={q}",
}
BOT_CHECK = re.compile(r"captcha|are you a robot|unusual traffic|confirm this search was made by a human|verify you are human", re.I)


def log(msg):
    print(msg, file=sys.stderr, flush=True)


def find_obscura():
    """Return a path to the obscura binary, downloading the default build if needed."""
    for cand in (os.environ.get("OBSCURA_BIN"), shutil.which("obscura"),
                 os.path.expanduser("~/.cache/obscura/obscura")):
        if cand and os.path.isfile(cand) and os.access(cand, os.X_OK):
            return cand
    if platform.system() != "Linux":
        log("Obscura not found. Install it (brew install obscura, or a release from GitHub) or set OBSCURA_BIN.")
        return None
    arch = {"x86_64": "x86_64", "amd64": "x86_64", "aarch64": "aarch64", "arm64": "aarch64"}.get(platform.machine().lower())
    if not arch:
        log(f"No Obscura build for {platform.machine()}.")
        return None
    dest = os.path.expanduser("~/.cache/obscura")
    os.makedirs(dest, exist_ok=True)
    log("Downloading Obscura (default build, no stealth)...")
    try:
        with tempfile.NamedTemporaryFile(suffix=".tar.gz") as tmp:
            with urllib.request.urlopen(OBSCURA_URL.format(arch=arch), timeout=120) as r:
                shutil.copyfileobj(r, tmp)
            tmp.flush()
            with tarfile.open(tmp.name) as tar:
                for m in tar.getmembers():
                    if os.path.basename(m.name) in ("obscura", "obscura-worker") and m.isfile():
                        m.name = os.path.basename(m.name)
                        tar.extract(m, dest)
    except Exception as e:  # noqa: BLE001
        log(f"Obscura download failed: {e}")
        return None
    path = os.path.join(dest, "obscura")
    return path if os.path.isfile(path) else None


def render(obscura, url, timeout=40):
    try:
        out = subprocess.run([obscura, "fetch", url, "--dump", "html", "--timeout", str(timeout)],
                             capture_output=True, text=True, timeout=timeout + 20)
        return out.stdout or None
    except (subprocess.TimeoutExpired, OSError) as e:
        log(f"Render failed for {url}: {e}")
        return None


def text(fragment):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", fragment or ""))).strip()


def parse_brave(page):
    results = []
    for block in re.split(r'<div class="snippet ', page)[1:]:
        if 'data-type="web"' not in block[:300]:
            continue
        link = re.search(r'<a href="(https?://[^"]+)"', block)
        if not link or "brave.com" in urllib.parse.urlparse(link.group(1)).netloc:
            continue
        title = re.search(r'class="title[^"]*"[^>]*title="([^"]*)"', block) or re.search(r'class="title[^"]*"[^>]*>(.*?)</div>', block, re.S)
        snippet = re.search(r'<div class="content[^"]*"[^>]*>(.*?)</div>', block, re.S)
        results.append({"title": text(title.group(1)) if title else "", "url": html.unescape(link.group(1)),
                        "snippet": text(snippet.group(1)) if snippet else ""})
    return results


def bing_target(href):
    """Bing wraps links as bing.com/ck/a?...&u=a1<base64>. Unwrap to the real URL."""
    href = html.unescape(href)
    if "bing.com/ck/" not in href:
        return href
    u = urllib.parse.parse_qs(urllib.parse.urlparse(href).query).get("u", [""])[0]
    if u.startswith("a1"):
        b = u[2:]
        try:
            return base64.urlsafe_b64decode(b + "=" * (-len(b) % 4)).decode("utf-8", "replace")
        except ValueError:
            pass
    return href


def parse_bing(page):
    results = []
    for block in re.split(r'<li class="b_algo', page)[1:]:
        link = re.search(r'<h2[^>]*>\s*<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', block, re.S)
        if not link:
            continue
        snippet = re.search(r'<p[^>]*>(.*?)</p>', block, re.S)
        results.append({"title": text(link.group(2)), "url": bing_target(link.group(1)),
                        "snippet": text(snippet.group(1)) if snippet else ""})
    return results


PARSERS = {"brave": parse_brave, "bing": parse_bing}


def search(obscura, query, engines, limit):
    problem = None
    for engine in engines:
        page = render(obscura, ENGINES[engine].format(q=urllib.parse.quote_plus(query)))
        if not page:
            problem = f"{engine}: no page"
            continue
        results = PARSERS[engine](page)
        if results:
            return {"query": query, "engine": engine, "results": results[:limit], "problem": None}
        problem = f"{engine}: bot check" if BOT_CHECK.search(page) else f"{engine}: no results"
        log(f"{query!r}: {problem}, trying the next engine")
    return {"query": query, "engine": None, "results": [], "problem": problem}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("queries", nargs="*")
    ap.add_argument("--engine", choices=list(ENGINES), help="use only this engine (default: brave, then bing)")
    ap.add_argument("--max", type=int, default=10, help="results per query (default 10)")
    ap.add_argument("--print-obscura", action="store_true", help="print the Obscura binary path (installing it if needed) and exit")
    args = ap.parse_args()

    obscura = find_obscura()
    if not obscura:
        sys.exit(3)
    if args.print_obscura:
        print(obscura)
        return
    if not args.queries:
        ap.error("give at least one query")
    engines = [args.engine] if args.engine else ["brave", "bing"]
    ok = 0
    for q in args.queries:
        res = search(obscura, q, engines, args.max)
        ok += bool(res["results"])
        print(json.dumps(res, ensure_ascii=False), flush=True)
    sys.exit(0 if ok else 4)


if __name__ == "__main__":
    main()
