"""Small HTTP helper for the API scripts. Not run directly.

Auth: if the caller passes a header, it's sent. Otherwise no auth header goes
out, and a cloud session's network proxy adds the saved network secret for the
host. Uses HTTPS_PROXY and SSL_CERT_FILE / REQUESTS_CA_BUNDLE from the
environment when set.
"""

import json
import os
import ssl
import urllib.error
import urllib.parse
import urllib.request


class ApiError(Exception):
    def __init__(self, status: int, body: str):
        self.status = status
        self.body = body
        try:
            self.data = json.loads(body)
        except ValueError:
            self.data = {}
        super().__init__(f"HTTP {status}: {body[:500]}")


def _context():
    cafile = os.environ.get("SSL_CERT_FILE") or os.environ.get("REQUESTS_CA_BUNDLE")
    return ssl.create_default_context(cafile=cafile) if cafile and os.path.exists(cafile) else ssl.create_default_context()


def request(method: str, url: str, headers=None, form=None, timeout: int = 30):
    data = urllib.parse.urlencode(form).encode() if form is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Accept", "application/json")
    req.add_header("User-Agent", "email-outreach-specialist-skill-pack-skill/1.0")
    if data is not None:
        req.add_header("Content-Type", "application/x-www-form-urlencoded")
    for k, v in (headers or {}).items():
        req.add_header(k, v)
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=_context()) as resp:
            body = resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        raise ApiError(e.code, e.read().decode("utf-8", "replace")) from None
    return json.loads(body) if body.strip() else {}
