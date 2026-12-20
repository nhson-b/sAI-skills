"""Start onboarding a client: create clients/<client>/ from the pack templates and mark the lead won.

Usage (from the project root):
    python .claude/skills/client-onboarding/scripts/new_client.py "Acme Dental" --service "SEO" --email jo@acme.com

Copies assets/client/*.md into clients/<slug>/ (never overwrites), fills the client name,
service and today's date, and sets status won + client_folder on the matching row in
clients/inbound.csv (matched by --email, else by company or name).
"""

import argparse
import csv
import re
import shutil
import sys
from datetime import date
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets" / "client"


def slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") or "client"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("client")
    parser.add_argument("--service", default="")
    parser.add_argument("--email", default="")
    parser.add_argument("--dir", default="clients")
    args = parser.parse_args()

    root = Path(args.dir)
    folder = root / slug(args.client)
    if folder.exists():
        print(f"{folder} already exists. Not overwriting.")
        return 1
    folder.mkdir(parents=True)
    today = date.today().isoformat()
    for src in sorted(ASSETS.glob("*.md")):
        text = src.read_text(encoding="utf-8").replace("{{client}}", args.client)
        if args.service:
            text = text.replace("{{service}}", args.service)
        text = text.replace("Signed: {{date}}", f"Signed: {today}").replace("- {{date}}: started onboarding.", f"- {today}: started onboarding.")
        (folder / src.name).write_text(text, encoding="utf-8")
    print(f"Created {folder}/ with {', '.join(p.name for p in sorted(folder.iterdir()))}")

    csv_path = root / "inbound.csv"
    if csv_path.exists():
        with csv_path.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            fields, rows = reader.fieldnames, list(reader)
        def match(r):
            if args.email:
                return r["email"].lower() == args.email.lower()
            return args.client.lower() in (r.get("company", "").lower(), r.get("name", "").lower())
        hits = [r for r in rows if match(r)]
        for r in hits:
            r.update(status="won", client_folder=folder.name)
        if hits:
            with csv_path.open("w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
                w.writeheader()
                w.writerows(rows)
            print(f"Marked {len(hits)} lead row(s) won in {csv_path}")
        else:
            print(f"No matching lead in {csv_path}; add one or pass --email.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
