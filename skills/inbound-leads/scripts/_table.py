"""Shared helpers for the inbound leads table (inbound/leads.csv). Not run directly."""

import csv
import re
from datetime import date, datetime, timezone
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
HEADER = (ASSETS / "leads.csv").read_text(encoding="utf-8").strip().split(",")
LOG_HEADER = (ASSETS / "sent-log.csv").read_text(encoding="utf-8").strip().split(",")

CHANNELS = {"gmail", "form", "whatsapp"}
OPEN = {"new", "replied", "time_asked", "link_sent", "escalated"}
DONE = {"call_booked", "won"}
CLOSED = {"not_a_fit", "lost", "spam", "do_not_contact", "skip"}
STATUSES = OPEN | DONE | CLOSED
SCORES = {"", "hot", "warm", "cold", "spam"}
INTENTS = {"", "buy_now", "wants_call", "question", "unclear"}
PATHS = {"", "call", "buy"}


def load(csv_path: Path):
    """Return (fields, rows). A missing table starts empty with the skill's header."""
    if not csv_path.exists():
        return list(HEADER), []
    with csv_path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader.fieldnames or HEADER), list(reader)


def save(csv_path: Path, fields, rows) -> None:
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = csv_path.with_suffix(".tmp")
    with tmp.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: safe_cell(k, r.get(k, "")) for k in fields})
    tmp.replace(csv_path)


def norm_email(s: str) -> str:
    return (s or "").strip().lower()


def norm_phone(s: str) -> str:
    """Digits only, without a whatsapp: prefix or a leading 00."""
    s = (s or "").strip().lower().removeprefix("whatsapp:")
    digits = re.sub(r"\D", "", s)
    return digits[2:] if digits.startswith("00") else digits


def has_country_code(s: str) -> bool:
    s = (s or "").strip().lower().removeprefix("whatsapp:").strip()
    return s.startswith("+") or s.startswith("00")


def same_phone(a: str, b: str) -> bool:
    """Same number. Both with a country code: exact match only. One written
    locally (07700 900123): match on the last 9 digits."""
    da, db = norm_phone(a), norm_phone(b)
    if not da or not db:
        return False
    if da == db:
        return True
    if has_country_code(a) and has_country_code(b):
        return False
    return len(da) >= 9 and len(db) >= 9 and da[-9:] == db[-9:]


# Free-text fields a lead controls. A cell starting with = + - @ runs as a
# formula when the CSV is opened in Sheets or Excel: store it with a leading '.
TEXT_FIELDS = {"name", "company", "website", "country", "message", "fit_reason", "package", "notes", "draft", "lead", "summary", "to"}
FORMULA_START = ("=", "+", "-", "@", "\t", "\r")


def safe_cell(field: str, value) -> str:
    v = "" if value is None else str(value)
    if field in TEXT_FIELDS and v.startswith(FORMULA_START) and not (field == "to" and v.startswith("+") and v[1:].replace(" ", "").isdigit()):
        return "'" + v
    return v


def find(rows, email: str = "", phone: str = ""):
    """Rows matching the email or the phone."""
    e = norm_email(email)
    out = []
    for r in rows:
        if e and norm_email(r.get("email", "")) == e:
            out.append(r)
        elif phone and same_phone(r.get("phone", ""), phone):
            out.append(r)
    return out


def who(r) -> str:
    name = r.get("name") or "?"
    contact = r.get("email") or r.get("phone") or "?"
    company = f", {r['company']}" if r.get("company") else ""
    return f"{name} ({contact}{company}, {r.get('channel') or '?'})"


def now_utc() -> datetime:
    return datetime.now(timezone.utc).replace(second=0, microsecond=0)


def iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")


def parse_time(s: str):
    """ISO date or datetime (Z, offset, or naive = UTC) -> aware datetime, or None."""
    s = (s or "").strip()
    if not s:
        return None
    try:
        if len(s) == 10:
            d = date.fromisoformat(s)
            return datetime(d.year, d.month, d.day, tzinfo=timezone.utc)
        dt = datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
