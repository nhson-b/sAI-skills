#!/usr/bin/env python3
"""Build the workflow map page (an HTML artifact) from map.mmd.

Usage:
  python3 map_page.py --mmd map.mmd --title "Northlane Digital: reporting is the big leak" \
      --summary "..." --items items.json --items-title "Bottlenecks" -o map.html

items.json: [{"tag": "B1", "title": "...", "detail": "...", "at": "said at 00:32"}, ...]
Then publish map.html as an artifact. The PNG (mmdc) stays for README files and GitHub.
"""
import argparse
import html
import json
import os

TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "map.html")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--mmd", required=True, help="Mermaid source file")
    p.add_argument("--title", required=True, help="the finding, not just the company name")
    p.add_argument("--summary", default="")
    p.add_argument("--note", default="", help="small line above the title, e.g. 'From the discovery call on 2026-12-21'")
    p.add_argument("--items", help="JSON file with the cards under the map")
    p.add_argument("--items-title", default="Bottlenecks")
    p.add_argument("--search", default="A workflow map drawn as a flowchart, with bottlenecks marked in red and a list of them under the map.")
    p.add_argument("-o", "--out", required=True)
    a = p.parse_args()

    page = open(TEMPLATE, encoding="utf-8").read()
    src = open(a.mmd, encoding="utf-8").read().replace("</", "<\\/")
    items = json.load(open(a.items, encoding="utf-8")) if a.items else []
    data = json.dumps(items, ensure_ascii=False).replace("</", "<\\/")
    for key, val in {
        "{{TITLE}}": html.escape(a.title),
        "{{SEARCH}}": html.escape(a.search),
        "{{SUMMARY}}": html.escape(a.summary),
        "{{NOTE}}": html.escape(a.note),
        "{{ITEMS_TITLE}}": html.escape(a.items_title),
        "{{MERMAID}}": src,
        "{{ITEMS_JSON}}": data,
    }.items():
        page = page.replace(key, val)
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"Wrote {a.out}")


if __name__ == "__main__":
    main()
