"""Fetch new form submissions from Typeform or Tally and print them as JSON.

Usage (from the project root):
    python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/fetch_forms.py --provider typeform --forms abc123,def456 --since 2027-01-12T08:00Z
    python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/fetch_forms.py --provider tally --forms wM9xYz --since 2027-01-12T08:00Z
    python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/fetch_forms.py --provider typeform --forms abc123 --since 2027-01-01 --raw saved_response.json

Prints a JSON array: provider, form_id, response_id, submitted_at (ISO UTC),
fields ({question title: answer}). Only submissions at or after --since.

Auth: env FORMS_TOKEN if set (sent as a Bearer token). Otherwise none is sent,
and a cloud session's network proxy adds the network secret saved for
api.typeform.com or api.tally.so.
--raw: read one saved API response from a file instead of calling the API (for testing).
"""

import argparse
import json
import os
import sys
from pathlib import Path

import _http
import _table as t


def headers():
    token = os.environ.get("FORMS_TOKEN", "").strip()
    return {"Authorization": f"Bearer {token}"} if token else {}


def answer_value(a: dict):
    kind = a.get("type", "")
    v = a.get(kind)
    if kind == "choice" and isinstance(v, dict):
        return v.get("label") or v.get("other", "")
    if kind == "choices" and isinstance(v, dict):
        return ", ".join((v.get("labels") or []) + ([v["other"]] if v.get("other") else []))
    if isinstance(v, (dict, list)):
        return json.dumps(v, ensure_ascii=False)
    return v if v is not None else ""


def typeform_titles(form_id: str) -> dict:
    """Field id -> title, including fields nested in groups."""
    try:
        form = _http.request("GET", f"https://api.typeform.com/forms/{form_id}", headers())
    except _http.ApiError:
        return {}
    titles = {}

    def walk(fields):
        for f in fields or []:
            titles[f.get("id")] = f.get("title") or f.get("ref") or f.get("id")
            walk((f.get("properties") or {}).get("fields"))

    walk(form.get("fields"))
    return titles


def typeform(form_id: str, since, raw):
    if raw is not None:
        pages, titles = [raw], {}
    else:
        titles = typeform_titles(form_id)
        pages, before = [], None
        while True:
            q = f"page_size=200&since={t.iso(since).replace('Z', ':00Z')}"
            if before:
                q += f"&before={before}"
            page = _http.request("GET", f"https://api.typeform.com/forms/{form_id}/responses?{q}", headers())
            pages.append(page)
            items = page.get("items") or []
            if len(items) < 200:
                break
            before = items[-1].get("token") or items[-1].get("response_id")
    out = []
    for page in pages:
        for it in page.get("items") or []:
            when = t.parse_time(it.get("submitted_at", ""))
            if not when or when < since:
                continue
            fields = {}
            for a in it.get("answers") or []:
                f = a.get("field") or {}
                label = titles.get(f.get("id")) or f.get("ref") or f.get("id") or "field"
                fields[label] = answer_value(a)
            for k, v in (it.get("hidden") or {}).items():
                fields[f"hidden:{k}"] = v
            out.append({
                "provider": "typeform",
                "form_id": form_id,
                "response_id": it.get("response_id") or it.get("token"),
                "submitted_at": t.iso(when),
                "fields": fields,
            })
    return out


def tally_answer(v):
    if isinstance(v, list):
        return ", ".join(tally_answer(x) for x in v)
    if isinstance(v, dict):
        return v.get("name") or v.get("url") or v.get("label") or json.dumps(v, ensure_ascii=False)
    return "" if v is None else str(v)


def tally(form_id: str, since, raw):
    pages = [raw] if raw is not None else []
    if raw is None:
        page_no = 1
        while True:
            page = _http.request("GET", f"https://api.tally.so/forms/{form_id}/submissions?page={page_no}", headers())
            pages.append(page)
            subs = page.get("submissions") or []
            oldest = min((t.parse_time(s.get("submittedAt", "")) for s in subs if s.get("submittedAt")), default=None)
            if not page.get("hasMore") or not subs or (oldest and oldest < since) or page_no >= 20:
                break
            page_no += 1
    out = []
    for page in pages:
        if "submissions" not in page:
            print(f"! Tally form {form_id}: unexpected response shape (keys: {', '.join(sorted(page)) or 'none'}). "
                  "The Tally parsing is not yet checked against a live account: compare with the Tally dashboard.", file=sys.stderr)
        titles = {q.get("id"): q.get("title") or q.get("id") for q in page.get("questions") or []}
        for s in page.get("submissions") or []:
            when = t.parse_time(s.get("submittedAt", ""))
            if not when or when < since or s.get("isCompleted") is False:
                continue
            fields = {}
            for resp in s.get("responses") or []:
                qid = resp.get("questionId")
                fields[titles.get(qid) or qid or "field"] = tally_answer(resp.get("answer", resp.get("value")))
            out.append({
                "provider": "tally",
                "form_id": form_id,
                "response_id": s.get("id"),
                "submitted_at": t.iso(when),
                "fields": fields,
            })
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--provider", required=True, choices=["typeform", "tally"])
    parser.add_argument("--forms", required=True, help="comma-separated form ids")
    parser.add_argument("--since", required=True, help="ISO time")
    parser.add_argument("--raw", help="saved API response to parse instead of calling the API")
    args = parser.parse_args()

    since = t.parse_time(args.since)
    if not since:
        print(f"--since is not an ISO time: {args.since}", file=sys.stderr)
        return 1
    raw = json.loads(Path(args.raw).read_text(encoding="utf-8")) if args.raw else None
    fetch = typeform if args.provider == "typeform" else tally

    results, failed = [], False
    for form_id in [f.strip() for f in args.forms.split(",") if f.strip()]:
        try:
            results.extend(fetch(form_id, since, raw))
        except _http.ApiError as e:
            failed = True
            hint = " (token missing or wrong)" if e.status in (401, 403) else ""
            print(f"! {args.provider} form {form_id}: HTTP {e.status}{hint}: {e.body[:300]}", file=sys.stderr)
        except OSError as e:
            failed = True
            print(f"! {args.provider} form {form_id}: {e}", file=sys.stderr)
    results.sort(key=lambda x: x["submitted_at"])
    print(json.dumps(results, ensure_ascii=False, indent=2))
    return 2 if failed and not results else 0


if __name__ == "__main__":
    sys.exit(main())
