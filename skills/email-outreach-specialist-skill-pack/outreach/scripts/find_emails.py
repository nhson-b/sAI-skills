"""Find each company's published emails: its whole site (not only the contact page) and its job ad.

Usage (from the project root):
    python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/find_emails.py in.json --out emails.jsonl
    python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/find_emails.py acme.com other.co.uk

Input: domains, or a JSON array of objects with `website` and, if known, `signal_url`.
Reads the homepage, contact, about, team, careers, press, terms and privacy pages, and
the job ad. No usable email: opens the main pages again in Obscura, which runs JavaScript.
Prints one JSON line per company as it finishes, best email first:
    {"website", "site_ok", "emails": [{"email", "kind", "page", "context"}], "not_for_outreach": [...]}
kind: person, shared or hiring. site_ok false: the site didn't open, so the saved domain may
be wrong. Look up the real one before dropping the company.
Read `context` before using an email: the text around it says what the inbox is for.
Run again with the same --out to go on where a cut-short run stopped.
"""

import argparse
import html
import json
import re
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import unquote, urljoin, urlparse

sys.path.insert(0, str(Path(__file__).parent))
from plan_today import email_rank

EMAIL = re.compile(r"[a-z0-9._%+\-]{1,64}@[a-z0-9.\-]{1,100}\.[a-z]{2,}", re.I)
SPELLED = re.compile(r"\b([\w.\-]{1,40})\s{0,3}[\[(]\s?at\s?[\])]\s{0,3}([\w\-]{1,40})\s{0,3}(?:[\[(]\s?dot\s?[\])]|\.)\s{0,3}([a-z.]{2,8})\b", re.I)
SPOT = re.compile(r"[\w.\-](?:@|%40|&#64;|&#x40;)[\w\-]|email-protection#|data-cfemail=|[\[(]\s?at\s?[\])]", re.I)
CUT = re.compile(r"[\s<>\"',;:()]")
ADDRESS = re.compile(r"[\w.%+\-@]")
JUNK = re.compile(r"\.(png|jpe?g|gif|svg|webp|css|js|woff2?)$|sentry|wixpress|workablemail|@(example|domain|email|company|mysite|yourcompany|yourdomain)\.", re.I)
# Inboxes that are never for outreach (find-leads.md).
BLOCKED = re.compile(
    r"^(privacy|gdpr|dpo|dsa?r|data\.?(protection|privacy|requests?)|legal|copyright|compliance|complaints?|"
    r"support|help|helpdesk|customer\.?(care|services?|support|experience)|client\.?services?|care|press(office)?|media|"
    r"investors?(relations)?|abuse|security|fraud|accessibility|unsubscribe|no-?reply|donotreply|webmaster|postmaster)$",
    re.I,
)
# "contact our Privacy Officer: contact@..." is a privacy inbox, whatever its name.
PRIVATE_USE = re.compile(r"(privacy|data protection|complaints?|grievance) (officer|manager|team|lead)[^.]{0,40}$", re.I)
WANTED = re.compile(r"contact|touch|enquir|inquir|about|team|people|leadership|office|location|career|jobs|join|work-with|press|media|terms|legal|privacy|imprint", re.I)
FIRST = [r"contact|touch|enquir|inquir", r"about|team|people|leadership|office|location", r"career|jobs|join|work-with"]
GUESSES = ["/contact", "/contact-us", "/about", "/careers", "/privacy-policy", "/terms"]
AGENT = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/130 Safari/537.36"
MAX_PAGES = 14


def blocked(email: str) -> bool:
    local = email.split("@")[0]
    parts = re.split(r"[._\-+]", local)
    return local in {"pr", "ir"} or any(BLOCKED.match(p) for p in [local, *parts]) or bool(
        re.search(r"privacy|gdpr|complaint|dataprotection|clientservice|customer(service|care|support)|investorrel", local, re.I)
    )


def off_limits(email: str, context: str) -> bool:
    before = context.lower().split(email)[0]
    return blocked(email) or bool(PRIVATE_USE.search(before))


def fetch(url: str) -> tuple[int, str, str]:
    p = subprocess.run(
        ["curl", "-sL", "--compressed", "-m", "10", "--connect-timeout", "5", "--max-filesize", "4000000",
         "-A", AGENT, "-w", "\n%{http_code} %{url_effective}", "--", url],
        capture_output=True,
    )
    body, _, tail = p.stdout.decode("utf-8", "replace").rpartition("\n")
    code, _, final = tail.partition(" ")
    return int(code or 0), final or url, body


def uncloak(code: str) -> str:
    """Cloudflare's email protection: XOR with the first byte."""
    try:
        key = int(code[:2], 16)
        return "".join(chr(int(code[i:i + 2], 16) ^ key) for i in range(2, len(code), 2))
    except ValueError:
        return ""


def readable(body: str) -> str:
    body = re.sub(r'<a[^>]*email-protection#([0-9a-f]+)[^>]*>|<span[^>]*data-cfemail="([0-9a-f]+)"[^>]*>',
                  lambda m: f" {uncloak(m[1] or m[2])} ", body)
    body = re.sub(r'<a[^>]*href=["\']mailto:([^"\'?]+)[^>]*>', lambda m: f" {unquote(m[1])} ", body)
    body = re.sub(r"\\u00[0-9a-f]{2}", " ", body, flags=re.I)
    body = re.sub(r"(?is)<style\b.*?</style>", " ", body)
    text = html.unescape(html.unescape(re.sub(r"<[^>]{0,2000}>", " ", body)))
    return re.sub(r"\s+", " ", text)


def emails_in(body: str) -> dict[str, str]:
    """Emails with the text around them. Only cleans the bits near an address: shop pages run to megabytes."""
    found, end = {}, -1
    for spot in SPOT.finditer(body):
        if spot.start() < end:
            continue
        # Cut only between words: half an address (pressoffice@ -> office@) is a wrong address.
        start = max(0, spot.start() - 700)
        while 0 < start < spot.start() and not CUT.match(body[start - 1]):
            start += 1
        if start == spot.start():  # one unbroken 700-character run: go back to where the address begins
            while start and ADDRESS.match(body[start - 1]):
                start -= 1
        end = spot.end() + 300
        while end < len(body) and ADDRESS.match(body[end]) and end < spot.end() + 500:
            end += 1
        text = readable(body[start:end])
        for m in EMAIL.finditer(text):
            e = m[0].strip(".-").lower()
            if not JUNK.search(e):
                found.setdefault(e, text[max(0, m.start() - 110):m.end() + 40].strip())
        for m in SPELLED.finditer(text):
            found.setdefault(f"{m[1]}@{m[2]}.{m[3]}".lower().strip("."), m[0])
    return found


def host(url: str) -> str:
    return urlparse(url).netloc.split(":")[0].removeprefix("www.").lower()


def links_in(base: str, body: str) -> list[str]:
    out = []
    for href in re.findall(r'href=["\']([^"\'#]+)', body):
        url = urljoin(base, html.unescape(href))
        here, there = host(base), host(url)
        same = there and (here == there or here.endswith("." + there) or there.endswith("." + here))
        if same and WANTED.search(urlparse(url).path) and not re.search(r"\.(css|js|png|jpe?g|svg|pdf|zip)\b", url) and url not in out:
            out.append(url)
    rank = lambda u: next((i for i, p in enumerate(FIRST) if re.search(p, urlparse(u).path, re.I)), len(FIRST))
    out.sort(key=lambda u: (rank(u), len(u)))
    # A few of each kind, so 20 contact pages can't push out careers and terms.
    picked, count = [], {}
    for u in out:
        count[rank(u)] = count.get(rank(u), 0) + 1
        if count[rank(u)] <= 4:
            picked.append(u)
    return picked[:MAX_PAGES]


def receives_mail(domain: str, cache: dict = {}) -> bool:
    if domain not in cache:
        try:
            answer = json.loads(fetch(f"https://dns.google/resolve?name={domain}&type=MX")[2])
            cache[domain] = answer.get("Status") != 3 and any(a.get("type") == 15 and a["data"] != "0 ." for a in answer.get("Answer", []))
        except (ValueError, KeyError):
            cache[domain] = True  # couldn't check: keep it
    return cache[domain]


def company(lead: dict, pages: ThreadPoolExecutor, browser: list, slots: threading.Semaphore) -> dict:
    site = lead["website"] if "://" in lead["website"] else "https://" + lead["website"]
    code, home, body = fetch(site)
    if not body and "://www." not in site:
        code, home, body = fetch(site.replace("://", "://www."))
    found: dict[str, tuple[str, str]] = {}

    def keep(url: str, text: str) -> None:
        for e, ctx in emails_in(text).items():
            found.setdefault(e, (url, ctx))

    keep(home, body)
    urls = []
    if code:
        urls = links_in(home, body)
        urls += [u for u in (urljoin(home, g) for g in GUESSES) if u not in urls]
    if lead.get("signal_url"):
        urls.append(lead["signal_url"])
    for url, job in [(u, pages.submit(fetch, u)) for u in urls]:
        status, _, text = job.result()
        if 200 <= status < 300:
            keep(url, text)

    own = {host(site), host(home)}
    names = {re.sub(r"^(jobs|careers|gb|uk|au|nz)\.", "", h).split(".")[0] for h in own}

    def usable() -> list[dict]:
        out = []
        for e, (url, ctx) in found.items():
            theirs = any(n and (n in e.split("@")[1] or e.split("@")[1].split(".")[0] in n) for n in names)
            if (theirs or url == lead.get("signal_url")) and not off_limits(e, ctx) and receives_mail(e.split("@")[1]):
                out.append({"email": e, "kind": ("person", "shared", "hiring")[email_rank(e)], "page": url, "context": ctx})
        return sorted(out, key=lambda x: ("person", "shared", "hiring").index(x["kind"]))

    if not usable() and code and browser:
        with slots:
            for url in [next((u for u in urls if re.search("contact", u)), urljoin(home, "/contact")), home]:
                p = subprocess.run(["timeout", "20", browser[0], "fetch", url, "--wait-until", "domcontentloaded", "--timeout", "15", "--dump", "html"], capture_output=True)
                keep(url, p.stdout.decode("utf-8", "replace"))
                if usable():
                    break
    good = usable()
    return {
        "company": lead.get("company", ""), "website": lead["website"], "site_ok": 200 <= code < 300,
        "emails": good[:8], "not_for_outreach": sorted(e for e, (_, ctx) in found.items() if off_limits(e, ctx))[:8],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("input", nargs="+", help="a JSON file, or domains")
    parser.add_argument("--out", help="JSONL file to add results to; companies already in it are skipped")
    parser.add_argument("--no-browser", action="store_true", help="skip the Obscura pass")
    args = parser.parse_args()

    if args.input[0].endswith(".json"):
        leads = json.loads(Path(args.input[0]).read_text(encoding="utf-8"))
    else:
        leads = [{"website": d} for d in args.input]
    out = Path(args.out) if args.out else None
    done = {json.loads(line)["website"] for line in out.read_text().splitlines()} if out and out.exists() else set()
    leads = [x for x in leads if x.get("website") and x["website"] not in done]

    browser = []
    if not args.no_browser:
        from web_search import find_obscura
        path = find_obscura()
        browser = [str(path)] if path else []
    slots, got = threading.Semaphore(4), 0
    with ThreadPoolExecutor(32) as pages, ThreadPoolExecutor(12) as pool:
        for job in as_completed([pool.submit(company, x, pages, browser, slots) for x in leads]):
            try:
                row = job.result()
            except Exception as err:  # one odd site must not stop the run
                print(f"skipped one company: {err}", file=sys.stderr)
                continue
            got += bool(row["emails"])
            line = json.dumps(row, ensure_ascii=False)
            print(line, flush=True)
            if out:
                with out.open("a", encoding="utf-8") as f:
                    f.write(line + "\n")
    print(f"{got} of {len(leads)} companies have a usable email", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
