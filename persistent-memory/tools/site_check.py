"""Basic outside check of a website you own or may test. Read-only.

Usage: python tools/site_check.py example.com

It visits the front page over HTTP and HTTPS and looks up the public SPF and DMARC records. Nothing else.
"""
import argparse
import re
import shutil
import socket
import ssl
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

AGENT = {"User-Agent": "site-check (basic owner check)"}
WAIT = 15


def clean_host(text):
    host = re.sub(r"^https?://", "", text.strip().lower()).split("/")[0]
    if not re.fullmatch(r"(?=.{4,253}$)([a-z0-9]([a-z0-9-]*[a-z0-9])?\.)+[a-z][a-z0-9-]*[a-z0-9]", host):
        raise SystemExit("Give a domain name such as example.com, without a port or a path.")
    return host


def grade_certificate(days):
    result = "Fail" if days < 0 else "Look" if days < 21 else "Pass"
    return "Certificate", result, f"expires in {days} days" if days >= 0 else "has expired"


def grade_headers(headers, cookies=()):
    """headers: a dict with lower-case names. cookies: the Set-Cookie lines."""
    policy = headers.get("content-security-policy", "")
    rows = []
    for name, value, why in (
        ("Strict-Transport-Security", headers.get("strict-transport-security"), "keeps visitors on HTTPS"),
        ("Content-Security-Policy", policy, "limits which scripts can run"),
        ("X-Content-Type-Options", headers.get("x-content-type-options", "").lower() == "nosniff", "stops files being misread as scripts"),
        ("Protection from framing", headers.get("x-frame-options") or "frame-ancestors" in policy, "stops other sites hiding yours in a frame"),
        ("Referrer-Policy", headers.get("referrer-policy"), "limits what other sites learn from links"),
    ):
        rows.append((name, "Pass" if value else "Fail", ("set; " if value else "missing or wrong; ") + why))
    shown = [f"{n}: {headers[n]}" for n in ("server", "x-powered-by") if re.search(r"\d", headers.get(n, ""))]
    rows.append(("Version numbers hidden", "Fail" if shown else "Pass", "; ".join(shown) or "none shown"))
    for line in cookies:
        flags = [part.strip().lower() for part in line.split(";")[1:]]
        missing = [flag for flag in ("Secure", "HttpOnly") if flag.lower() not in flags]
        # Only the cookie's name is shown, never its value.
        rows.append((f"Cookie {line.split('=')[0].strip()}", "Look" if missing else "Pass", "missing " + ", ".join(missing) if missing else "protected"))
    return rows


def grade_email(spf, dmarc):
    """Each value is the text found in DNS, or None if the lookup did not work."""
    rows = []
    if spf is None:
        rows.append(("SPF", "Not checked", "the DNS lookup did not work"))
    else:
        found = re.search(r"v=spf1[^\"]*", spf, re.I)
        open_to_all = found and re.search(r"(?:^|\s)\+?all\b", found.group())
        rows.append(("SPF", "Fail" if not found or open_to_all else "Pass",
                     "allows any server to send as you" if open_to_all else "set" if found else "missing; says which servers may send your email"))
    if dmarc is None:
        rows.append(("DMARC", "Not checked", "the DNS lookup did not work"))
    else:
        policy = re.search(r"v=DMARC1.*?;\s*p\s*=\s*(\w+)", dmarc, re.I | re.S)
        kind = policy.group(1).lower() if policy else ""
        rows.append(("DMARC", "Pass" if kind in ("quarantine", "reject") else "Look" if kind else "Fail",
                     f"policy is {kind}" + ("; watches but does not block fakes" if kind == "none" else "") if kind else "missing; tells others to refuse fake email from you"))
    return rows


def txt(name):
    """The TXT records for a name, "" if there are none, or None if the lookup did not work."""
    if not shutil.which("nslookup"):
        return None
    try:
        done = subprocess.run(["nslookup", "-type=TXT", name + "."], capture_output=True, text=True, errors="replace", timeout=WAIT)
    except subprocess.TimeoutExpired:
        return None
    text = done.stdout + done.stderr
    if re.search(r"timed?[ -]?out|no servers|SERVFAIL|server failed|refused|unreachable", text, re.I):
        return None
    # A long record is split into quoted pieces, so join them.
    return re.sub(r'"\s*"', "", text)


def check(host):
    rows = []
    context = ssl.create_default_context()
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    try:
        with socket.create_connection((host, 443), timeout=WAIT) as raw:
            with context.wrap_socket(raw, server_hostname=host) as safe:
                ends = ssl.cert_time_to_seconds(safe.getpeercert()["notAfter"])
        rows.append(grade_certificate(int((ends - datetime.now(timezone.utc).timestamp()) // 86400)))
    except ssl.SSLError as error:
        rows.append(("Certificate", "Fail", getattr(error, "verify_message", "") or "a secure connection could not be made"))
    except OSError:
        rows.append(("Certificate", "Not checked", "could not connect on port 443"))

    try:
        with urllib.request.urlopen(urllib.request.Request(f"http://{host}/", headers=AGENT), timeout=WAIT) as page:
            safe = page.url.startswith("https://")
        rows.append(("HTTP moves to HTTPS", "Pass" if safe else "Fail", "yes" if safe else "the site also answers without encryption"))
    except urllib.error.HTTPError as error:
        safe = error.url.startswith("https://")
        rows.append(("HTTP moves to HTTPS", "Pass" if safe else "Look", f"the server answered {error.code}"))
    except OSError:
        rows.append(("HTTP moves to HTTPS", "Not checked", "no answer over HTTP, or the secure page did not load"))

    try:
        try:
            page = urllib.request.urlopen(urllib.request.Request(f"https://{host}/", headers=AGENT), timeout=WAIT)
        except urllib.error.HTTPError as error:
            page = error  # An error page still has headers.
        with page:
            rows.append(("Page checked", "Look" if page.status >= 400 else "Pass", f"{page.url.split('?')[0]} answered {page.status}"))
            rows += grade_headers({k.lower(): v for k, v in page.headers.items()}, page.headers.get_all("Set-Cookie") or [])
    except OSError:
        rows.append(("Security headers", "Not checked", "the HTTPS page could not be opened"))

    domain = host.removeprefix("www.")
    return rows + grade_email(txt(domain), txt("_dmarc." + domain))


def main():
    parser = argparse.ArgumentParser(description="Basic outside check of a website you own or may test.")
    parser.add_argument("domain")
    host = clean_host(parser.parse_args().domain)
    print(f"Checking {host} (front page and public email records only)\n")
    for item, result, detail in check(host):
        # Text from the site is trimmed and made printable.
        detail = "".join(c if c.isprintable() else " " for c in detail)[:160]
        print(f"{result:<12}{item[:60]}: {detail}".encode("ascii", "replace").decode())
    print("\nFor a subdomain, email records may be set on the main domain instead.")


if __name__ == "__main__":
    sys.exit(main())
