#!/usr/bin/env python3
"""The LinkedIn lead list (data/linkedin/leads.csv): add leads, say what's due, record what happened.

  python li.py add leads.json          add new companies (keys: company, name, title, profile_url, ...)
  python li.py import other.csv        copy the companies from an email lead list (named or not)
  python li.py profiles                profile links: new leads' websites, then the next sheet's company LinkedIn pages
  python li.py picks                who the next sheet takes, to research first (changes nothing)
  python li.py sheet --out DIR         today's numbered list (list_per_day), link + job + ready first DM
  python li.py score "<company>" 80     how much of the job they are hiring for AI can do
  python li.py followups --out DIR     who gets a DM or follow-up today, with the message
  python li.py sent "1-20,25"          the owner sent connect requests for these numbers on the sheet
  python li.py no-profile              rows still missing a profile URL
  python li.py due                     what to do today, inside the daily limits (JSON)
  python li.py set "<company>" <status> [--date YYYY-MM-DD] [--note "..."]

Statuses: new, ready (listed to connect), invited (request sent), connected, dm1, fu1, fu2,
replied, booked, lost, do_not_contact.
"""
import argparse
import csv
import datetime as dt
import json
import re
import subprocess
import sys
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

FIELDS = ["date_found", "company", "website", "country", "name", "title", "profile_url", "company_linkedin",
          "signal", "signal_url", "role_tasks", "status", "status_date", "notes", "role", "checked", "sheet", "auto", "signal_date"]
STATUSES = ["new", "ready", "invited", "connected", "dm1", "fu1", "fu2", "replied", "booked", "lost", "do_not_contact"]


def read(path):
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as f:
        return [{k: (row.get(k) or "") for k in FIELDS} for row in csv.DictReader(f)]


def write(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def key(company):
    return " ".join(company.lower().split())


def setting(folder, name, default):
    p = folder / "profile.md"
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.startswith(f"- {name}:"):
                value = line.split(":", 1)[1].split("(")[0].strip()
                if value.isdigit():
                    return int(value)
    return default


def words(folder, name):
    """A comma list setting, such as first_roles."""
    p = folder / "profile.md"
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.startswith(f"- {name}:"):
                return [w.strip().lower() for w in line.split(":", 1)[1].split("(")[0].split(",") if w.strip()]
    return []


def add(rows, new, today):
    seen = {key(r["company"]): r for r in rows}
    added = 0
    for lead in new:
        company = str(lead.get("company", "")).strip()
        if not company:
            continue
        if key(company) in seen:
            # Fill what was missing, never overwrite.
            old = seen[key(company)]
            for k in ("website", "name", "title", "role", "role_tasks", "company_linkedin"):
                old[k] = old[k] or str(lead.get(k, "") or "").strip()
            if not old["profile_url"] and "linkedin.com/in/" in str(lead.get("profile_url", "")):
                old["profile_url"] = lead["profile_url"].strip()
            continue
        row = {k: str(lead.get(k, "") or "").strip() for k in FIELDS}
        row.update(date_found=today, status="new", status_date=today)
        if "linkedin.com/in/" not in row["profile_url"]:
            row["profile_url"] = ""
        rows.append(row)
        seen[key(company)] = row
        added += 1
    return added


# Email statuses that keep a company off LinkedIn (closed, or already talking by email).
STOP = ("lost", "do_not_contact", "not_a_fit", "interested", "time_asked", "replied", "call_booked", "hold", "spam", "nurture")


def sync_email_list(rows, path, today):
    """What happened by email after the import: opt-outs and replies stop LinkedIn too."""
    with open(path, newline="", encoding="utf-8") as f:
        emails = {key(r.get("company") or ""): r for r in csv.DictReader(f)}
    stopped = 0
    for row in rows:
        r = emails.get(key(row["company"]))
        if not r:
            continue
        status = r.get("status")
        new = ("do_not_contact" if status in ("do_not_contact", "spam")
               else "lost" if status in STOP and row["status"] not in ("replied", "booked") else "")
        if new and row["status"] not in (new, "do_not_contact"):
            row.update(status=new, status_date=today, notes=f"{row['notes']}; email: {status}".strip("; "))
            stopped += 1
        row["signal_date"] = row["signal_date"] or r.get("signal_date") or ""
        if r.get("last_contacted") and "emailed" not in row["notes"]:
            row["notes"] = f"{row['notes']}; emailed".strip("; ")
    return stopped


def from_email_list(path):
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            name = (r.get("contact_name") or "").split(";")[0].strip()
            if r.get("status") in STOP:
                continue
            yield {**{k: r.get(k, "") for k in ("company", "website", "country", "signal", "signal_url", "signal_date", "role_tasks", "role")},
                   "name": name, "title": r.get("contact_title", ""), "profile_url": r.get("contact_linkedin", ""),
                   "notes": "emailed" if r.get("last_contacted") else ""}


def link(row):
    """The profile; else the company's people page; else a people search. Never a guessed profile."""
    if row["profile_url"]:
        return row["profile_url"]
    if row["company_linkedin"]:
        who = row["name"] or "founder"
        return f"{row['company_linkedin'].rstrip('/')}/people/?keywords={urllib.parse.quote(who)}"
    return ("https://www.linkedin.com/search/results/people/?keywords="
            + urllib.parse.quote(f"{row['name'] or 'founder'} {row['company']}"))


def plain(text):
    return re.sub(r"[^a-z]", "", text.lower())


def fetch(url):
    p = subprocess.run(["curl", "-sL", "--compressed", "-m", "10", "--connect-timeout", "5", "--max-filesize", "4000000",
                        "-A", "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/130 Safari/537.36", "--", url],
                       capture_output=True)
    return p.stdout.decode("utf-8", "replace")


def links_on_site(row):
    """LinkedIn links the company itself publishes on its website. LinkedIn is not opened."""
    site = row["website"] if "://" in row["website"] else "https://" + row["website"]
    base = site.rstrip("/")
    found_in, found_co = set(), set()
    for path in ("", "/about", "/about-us", "/team", "/our-team", "/contact"):
        body = fetch(base + path)
        found_in |= set(re.findall(r"https?://(?:[a-z]{2,3}\.)?linkedin\.com/in/[A-Za-z0-9_%\-]+", body))
        found_co |= set(re.findall(r"https?://(?:[a-z]{2,3}\.)?linkedin\.com/company/[A-Za-z0-9_%\-.]+", body))
        if not body and not path:
            break
    return found_in, found_co


def same_person(url, name):
    """Surname and first name (or its initial) both in the profile's address."""
    parts = [plain(x) for x in name.split() if plain(x)]
    if len(parts) < 2:
        return False
    slug = plain(urllib.parse.unquote(url.rsplit("/", 1)[-1]))
    first, last = parts[0], parts[-1]
    return last in slug and (first[:3] in slug or slug.startswith(first[0] + last))


def profiles(rows, today):
    todo = [r for r in rows if r["status"] == "new" and not r["checked"] and r["website"] and not r["profile_url"]]
    with ThreadPoolExecutor(24) as pool:
        for row, (people, companies) in zip(todo, pool.map(links_on_site, todo)):
            row["checked"] = today
            hits = sorted({u.rstrip("/") for u in people if row["name"] and same_person(u, row["name"])})
            if hits:
                row["profile_url"] = hits[0]
            # One company page is theirs. Several are usually clients or partners, unless one carries the name.
            pages = sorted({u.rstrip("/.") for u in companies})
            named = [u for u in pages if plain(row["company"])[:8] in plain(u.rsplit("/", 1)[-1])]
            if not row["company_linkedin"] and (named or len(pages) == 1):
                row["company_linkedin"] = (named or pages)[0]
    return len(todo)


def page_profile(obscura, company_url, name):
    """The one /in/ link on a public company page that matches the name, else empty."""
    try:
        out = subprocess.run([obscura, "fetch", company_url, "--wait-until", "networkidle0",
                              "--timeout", "40", "--dump", "links"], capture_output=True, timeout=90).stdout
    except subprocess.TimeoutExpired:
        return ""
    hits = sorted({u for u in re.findall(r"https?://(?:[a-z]{2,3}\.)?linkedin\.com/in/[A-Za-z0-9_%\-]+",
                                         out.decode("utf-8", "replace")) if same_person(u, name)})
    return hits[0] if len(hits) == 1 else ""


def company_pages(rows, folder, today, pause=5):
    """The founder's profile link from the company's public LinkedIn page, logged out, for the next sheet only."""
    todo = [r for r in choose(rows, folder, today, need_profile=False)
            if r["name"] and r["company_linkedin"] and not r["profile_url"]]
    if not todo:
        return 0
    from web_search import find_obscura
    obscura = find_obscura()
    if not obscura:
        print("No Obscura: company pages skipped.", file=sys.stderr)
        return 0
    found = 0
    for i, row in enumerate(todo):
        if i:
            time.sleep(pause)
        row["profile_url"] = page_profile(obscura, row["company_linkedin"], row["name"])
        found += bool(row["profile_url"])
    return found


def mend(text):
    """UTF-8 once read as Windows text ("â€”") back to what it was."""
    try:
        return text.encode("cp1252").decode("utf-8") if "â€" in text or "Ã" in text else text
    except UnicodeError:
        return text


def role_of(row):
    # From the signal sentence: "Hiring a Creative Ops Manager in London" is "Creative Ops Manager".
    role = mend(row["role"] or re.sub(r"\s+in [A-Z].*", "", re.sub(r"^Hiring:?\s*(?:an?\s+)?", "", row["signal"])))
    role = re.sub(r"\s*\(.*?\)", "", role)
    parts = re.split(r"\s*(?:\||:|,| - | – | — )", role)
    # "ACME - Senior Designer" at Acme Ltd: the first part is the company, not the job.
    if len(parts) > 1 and plain(parts[0]) and plain(parts[0]) in [plain(w) for w in row["company"].split()]:
        parts = parts[1:]
    role = parts[0].strip()
    return role if 0 < len(role) <= 60 else "digital"


def first_name(row):
    return row["name"].split()[0] if row["name"] else ""


def a_role(row):
    """"a Customer Service Advisor", "an SEO Lead", "Full Stack Engineers", "for a digital role"."""
    role = role_of(row)
    if role == "digital":
        return "for a digital role"
    if re.search(r"[^s]s$", role):
        return role
    return f"{'an' if re.match(r'(?i)[aeio]|(SEO|HR|IT|ML)\b', role) else 'a'} {role}"


def first_dm(row):
    hello = f"Thanks for connecting, {first_name(row)}." if row["name"] else "Thanks for connecting."
    also = " I also emailed about it." if "emailed" in row["notes"] else ""
    return (f"{hello} Saw you're hiring {a_role(row)}.{also} Before that person starts, I can show you which parts of "
            "the job could run automatically, so they spend their time on the rest. Want it on one page, free?")


def followup(row, step):
    hello = f"Hi {first_name(row)}" if row["name"] else "Hi"
    if step == 2:
        return f"{hello}, should I leave this with you?"
    return (f"{hello}, on the {role_of(row)} role: the repeat work can often be set up before the new person starts. "
            "Want to see which parts?")


def person(row):
    label = row["name"] or f"{row['company']}: pick the founder"
    return f"[{label.replace('[', '(').replace(']', ')')}]({link(row)})"


def sheet(rows, folder, today):
    """Pick today's list once, mark it ready and number it."""
    done = [r for r in rows if r["sheet"].startswith(f"{today.isoformat()}#")]
    if done:
        return sorted(done, key=lambda r: int(r["sheet"].split("#")[1])), False
    picked = choose(rows, folder, today)
    for n, r in enumerate(picked, 1):
        r.update(status="ready", status_date=today.isoformat(), sheet=f"{today.isoformat()}#{n}")
    return picked, True


def stale(row, today):
    """A job ad over 30 days old is probably filled. No ad date: the day it was found."""
    try:
        seen = dt.date.fromisoformat((row["signal_date"] or row["date_found"])[:10])
    except ValueError:
        return False
    return (today - seen).days > 30


def flag(folder, name):
    return words(folder, name)[:1] == ["yes"]


def choose(rows, folder, today, need_profile=None):
    """Who the next sheet takes. Changes nothing, so the picks can be researched first."""
    fresh = [r for r in rows if r["status"] == "new"]
    fresh.sort(key=lambda r: r["date_found"], reverse=True)
    fresh.sort(key=lambda r: (not r["profile_url"], not r["name"], not r["company_linkedin"], not r["role_tasks"]))
    # The strongest signal goes first, whatever else is known about it.
    top = words(folder, "first_roles")
    fresh.sort(key=lambda r: not any(w in f"{r['role']} {r['signal']}".lower() for w in top))
    # At least automatable_min of the list are jobs AI can do 70% or more (scored with `li.py score`).
    best = [r for r in fresh if int(r["auto"] or 0) >= 70][:setting(folder, "automatable_min", 0)]
    fresh = best + [r for r in fresh if r not in best]
    # Listed a week ago and never sent: back in the queue, after the new ones.
    waiting = [r for r in rows if r["status"] == "ready" and r["status_date"] <= (today - dt.timedelta(7)).isoformat()]
    if need_profile is None:
        need_profile = flag(folder, "require_profile")
    return [r for r in fresh + waiting if not stale(r, today) and (r["profile_url"] or not need_profile)
            ][:setting(folder, "list_per_day", 20)]


def chunks(head, blocks, size=4500):
    out, now = [], head
    for b in blocks:
        if len(now) + len(b) + 2 > size:
            out.append(now)
            now = b
        else:
            now = f"{now}\n\n{b}" if now else b
    return out + [now]


def save_messages(folder_out, prefix, messages):
    folder_out.mkdir(parents=True, exist_ok=True)
    for old in folder_out.glob(f"{prefix}-*.md"):
        old.unlink()
    for i, m in enumerate(messages, 1):
        (folder_out / f"{prefix}-{i:02d}.md").write_text(m + "\n", encoding="utf-8")


def sheet_messages(picked, today):
    direct = sum(bool(r["profile_url"]) for r in picked)
    page = sum(not r["profile_url"] and bool(r["company_linkedin"]) for r in picked)
    head = (f"**LinkedIn leads, {today:%a %d %b}**: {len(picked)} leads. {direct} open on the profile, {page} on the company's "
            f"people page, {len(picked) - direct - page} on a search.\nConnect with no note. Paste the DM after they accept. "
            "Tell me in this channel: `sent 1-20` (connects), `dm Name` (first DM sent), `fu Name` (follow-up sent), `replied Name`.")
    ad = lambda r: f"[{role_of(r)}]({r['signal_url']})" if r.get("signal_url") else role_of(r)
    blocks = [f"**{r['sheet'].split('#')[1]}.** {person(r)} · {r['company']} · hiring: {ad(r)}\n```\n{first_dm(r)}\n```"
              for r in picked]
    return chunks(head, blocks)


def followup_messages(rows, folder, today):
    d = due(rows, folder, today)
    blocks = []
    for bucket, label, text in (("open_replies", "Replied, answer them", None), ("dm1", "First DM", first_dm),
                                ("followup1", "Follow-up 1", lambda r: followup(r, 1)),
                                ("followup2", "Follow-up 2", lambda r: followup(r, 2))):
        for r in d[bucket]:
            body = f"\n```\n{text(r)}\n```" if text else ""
            blocks.append(f"**{label}:** {person(r)} · {r['company']}{body}")
    head = f"**LinkedIn follow-ups, {today:%a %d %b}**: " + (f"{len(blocks)} to do." if blocks else "nobody due today.")
    return chunks(head, blocks)


def numbers(text):
    if text.strip().lower() == "all":
        return set(range(1, 1000))
    out = set()
    for part in text.replace(" ", "").split(","):
        a, _, b = part.partition("-")
        out |= set(range(int(a), int(b or a) + 1))
    return out


def due(rows, folder, today):
    def age(r):
        try:
            return (today - dt.date.fromisoformat(r["status_date"])).days
        except ValueError:
            return 0

    def pick(status, days=0, cap=None):
        out = [{**r, "link": link(r)} for r in rows if r["status"] == status and age(r) >= days]
        return out[:cap] if cap is not None else out

    return {
        "dm1": pick("connected"),
        "followup1": pick("dm1", setting(folder, "followup1_days", 4)),
        "followup2": pick("fu1", setting(folder, "followup2_days", 7)),
        "close": pick("fu2", setting(folder, "close_days", 14)),
        "open_replies": pick("replied"),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["add", "import", "due", "set", "no-profile", "profiles", "picks", "sheet", "followups", "sent", "score"])
    ap.add_argument("args", nargs="*")
    ap.add_argument("--dir", default="data/linkedin")
    ap.add_argument("--date", help="today, YYYY-MM-DD, in the owner's time zone")
    ap.add_argument("--note")
    ap.add_argument("--out", help="folder for the Slack messages (sheet, followups)")
    ap.add_argument("--sheet", help="date of the sheet the numbers are from (default: the newest)")
    a = ap.parse_args()
    folder = Path(a.dir)
    path = folder / "leads.csv"
    rows = read(path)
    today = dt.date.fromisoformat(a.date) if a.date else dt.date.today()
    if a.cmd in ("add", "import"):
        new = (json.loads(Path(a.args[0]).read_text(encoding="utf-8")) if a.cmd == "add"
               else from_email_list(a.args[0]))
        n = add(rows, new, today.isoformat())
        stopped = sync_email_list(rows, a.args[0], today.isoformat()) if a.cmd == "import" else 0
        write(path, rows)
        print(f"Added {n}, {len(rows)} on the list, {stopped} stopped by email.")
    elif a.cmd == "profiles":
        n = profiles(rows, today.isoformat())
        found = company_pages(rows, folder, today)
        write(path, rows)
        print(f"Profiles from company LinkedIn pages: {found}.")
        print(f"Checked {n} websites. New leads with a profile: {sum(r['status'] == 'new' and bool(r['profile_url']) for r in rows)}, "
              f"with a company page: {sum(r['status'] == 'new' and bool(r['company_linkedin']) for r in rows)}.")
    elif a.cmd == "picks":
        keys = ("company", "website", "country", "name", "title", "profile_url", "company_linkedin", "role", "signal_url", "role_tasks")
        print(json.dumps([{k: r[k] for k in keys} for r in choose(rows, folder, today)], indent=1, ensure_ascii=False))
    elif a.cmd == "sheet":
        picked, new = sheet(rows, folder, today)
        messages = sheet_messages(picked, today)
        if a.out:
            save_messages(Path(a.out), "sheet", messages)
        write(path, rows)
        (folder / "today.md").write_text("\n\n".join(followup_messages(rows, folder, today) + messages) + "\n", encoding="utf-8")
        print(f"{'New' if new else 'Already made today:'} {len(picked)} leads, {len(messages)} messages.")
    elif a.cmd == "followups":
        messages = followup_messages(rows, folder, today)
        if a.out:
            save_messages(Path(a.out), "followups", messages)
        print("\n\n".join(messages))
    elif a.cmd == "sent":
        dates = [r["sheet"].split("#")[0] for r in rows if r["sheet"]]
        day = a.sheet or (max(dates) if dates else "")
        wanted = {f"{day}#{n}" for n in numbers(a.args[0])}
        hits = [r for r in rows if r["sheet"] in wanted and r["status"] in ("new", "ready")]
        for r in hits:
            r.update(status="invited", status_date=today.isoformat())
        write(path, rows)
        print(f"Marked invited: {len(hits)} (sheet {day})")
    elif a.cmd == "due":
        json.dump(due(rows, folder, today), sys.stdout, indent=1, ensure_ascii=False)
        print()
    elif a.cmd == "no-profile":
        print(json.dumps([{"company": r["company"], "name": r["name"]} for r in rows
                          if r["name"] and not r["profile_url"] and r["status"] in ("new", "ready")], ensure_ascii=False))
    elif a.cmd == "score":
        company, percent = a.args
        hits = [r for r in rows if key(r["company"]) == key(company)]
        if not hits:
            sys.exit(f"Not on the list: {company}")
        for r in hits:
            r["auto"] = str(int(percent))
        write(path, rows)
        print(f"{company}: AI can do {int(percent)}%")
    else:
        company, status = a.args
        if status not in STATUSES:
            sys.exit(f"Status must be one of: {', '.join(STATUSES)}")
        hits = ([r for r in rows if key(r["company"]) == key(company)]
                or [r for r in rows if r["name"] and key(r["name"]) == key(company)])
        if not hits:
            # "dm Sam": a first name, among the people already listed or in touch.
            hits = [r for r in rows if r["name"] and r["status"] != "new" and key(first_name(r)) == key(company)]
            if len(hits) > 1:
                sys.exit("Which one? " + "; ".join(f"{r['name']} ({r['company']})" for r in hits))
        if not hits:
            sys.exit(f"Not on the list: {company}")
        for r in hits:
            r["status"], r["status_date"] = status, today.isoformat()
            if a.note:
                r["notes"] = f"{r['notes']}; {a.note}".strip("; ")
        write(path, rows)
        print(f"{company}: {status}")


if __name__ == "__main__":
    main()
