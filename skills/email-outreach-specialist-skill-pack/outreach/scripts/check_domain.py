"""Check a sending domain's email records: MX, SPF, DKIM, DMARC.

Usage:
    python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/check_domain.py example.com
    python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/check_domain.py example.com --selector s1

Uses public DNS over HTTPS (dns.google), so it needs web access but no tools.
DKIM selector defaults to google (Google Workspace); Microsoft 365 uses selector1 and selector2.
Exit code 0 when everything needed to send passes, 1 otherwise.
"""

import argparse
import json
import re
import sys
import urllib.parse
import urllib.request

DOH = "https://dns.google/resolve?"


def lookup(name: str, rtype: str) -> list[str]:
    url = DOH + urllib.parse.urlencode({"name": name, "type": rtype})
    with urllib.request.urlopen(url, timeout=15) as resp:
        data = json.load(resp)
    return [a["data"].strip('"').replace('" "', "") for a in data.get("Answer", []) if a.get("type") in (15, 16, 5)]


def spf_allows_senders(rec: str) -> bool:
    return any(t.split(":")[0].lstrip("+~?") in ("include", "ip4", "ip6", "a", "mx", "redirect=") or t.startswith("redirect=")
               for t in rec.lower().split()[1:])


def spf_detail(spf: list[str]) -> str:
    if not spf:
        return "none"
    if len(spf) > 1:
        return "more than one SPF record: merge them into one"
    if not spf_allows_senders(spf[0]):
        return spf[0] + " (allows no senders: add your mail provider's include)"
    return spf[0]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("domain")
    parser.add_argument("--selector", action="append", help="DKIM selector(s); default: google, selector1, selector2")
    args = parser.parse_args()
    domain = args.domain.strip().lower().removeprefix("https://").removeprefix("http://").split("/")[0].removeprefix("www.")
    selectors = args.selector or ["google", "selector1", "selector2"]

    try:
        mx = [r for r in lookup(domain, "MX") if r.split()[-1] != "."]  # "0 ." = null MX, takes no mail
        spf = [r for r in lookup(domain, "TXT") if r.lower().startswith("v=spf1")]
        dmarc = [r for r in lookup(f"_dmarc.{domain}", "TXT") if r.lower().startswith("v=dmarc1")]
        dkim = {}
        for sel in selectors:
            recs = lookup(f"{sel}._domainkey.{domain}", "TXT") or lookup(f"{sel}._domainkey.{domain}", "CNAME")
            if recs and not re.search(r"p=\s*(;|$)", recs[0]):  # empty p= means the key is revoked
                dkim[sel] = recs[0][:60] + ("..." if len(recs[0]) > 60 else "")
    except OSError as e:
        print(f"DNS lookup failed ({e}). Needs web access to dns.google.", file=sys.stderr)
        return 2

    provider = "unknown"
    joined = " ".join(mx).lower()
    if "google" in joined:
        provider = "Google Workspace"
    elif "outlook" in joined or "protection.outlook" in joined:
        provider = "Microsoft 365"

    checks = [
        ("MX", bool(mx), ", ".join(mx) or "none: this domain can't receive mail (replies and bounces get lost)"),
        ("SPF", len(spf) == 1 and spf_allows_senders(spf[0]), spf_detail(spf)),
        ("DKIM", bool(dkim), ", ".join(f"{k}: {v}" for k, v in dkim.items()) or f"none found for selectors {', '.join(selectors)}"),
        ("DMARC", bool(dmarc), dmarc[0] if dmarc else "none"),
    ]
    print(f"Domain: {domain} | mail provider: {provider}")
    for name, ok, detail in checks:
        print(f"  {'OK  ' if ok else 'MISSING'} {name}: {detail}")
    passed = all(ok for _, ok, _ in checks)
    print("Ready to send." if passed else "Not ready: fix the MISSING records first (see references/domain-setup.md).")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
