#!/usr/bin/env python3
"""Harvest publicly published company emails from company websites.

Reads outreach/all.csv, visits each candidate's homepage plus common contact
pages, decodes Cloudflare-obfuscated addresses, and appends every address it
finds with the exact page it came from to email_harvest.csv. Resumable: a
company already in the output file is skipped on the next run.

Nothing here guesses an address. If a page does not publish one, no row is
written for that company.
"""

import csv
import re
import sys
import unicodedata
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urljoin, urlparse

import requests

HERE = Path(__file__).resolve().parent
OUT = HERE / "email_harvest.csv"
SCANNED = HERE / "email_harvest_scanned.txt"
FIELDS = ["company", "email", "kind", "person_guess", "source_url", "found_via"]
PATHS = [
    "",
    "/contact",
    "/contact-us",
    "/about",
    "/team",
    "/careers",
    "/jobs",
    "/press",
]
UA = {"User-Agent": "Mozilla/5.0 (research; contact: shubhj3@illinois.edu)"}
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
CF_RE = re.compile(r"data-cfemail=\"([0-9a-fA-F]+)\"|email-protection#([0-9a-fA-F]+)")
BAD = (
    "example.",
    "sentry.io",
    "wixpress",
    "yourdomain",
    "your-domain",
    "domain.com",
    "email.com",
    "sentry-next",
    "@2x",
    ".png",
    ".jpg",
    ".svg",
    ".webp",
    ".js",
    ".css",
    "u003e",
    "u003c",
    "\\u00",
    "noreply",
    "no-reply",
    "donotreply",
    "do-not-reply",
    "wordpress",
    "squarespace",
    "cloudflare",
    "schema.org",
    "w3.org",
)
ROLE = (
    "hello",
    "hi",
    "hey",
    "info",
    "contact",
    "team",
    "founders",
    "founder",
    "careers",
    "jobs",
    "hiring",
    "recruiting",
    "talent",
    "people",
    "press",
    "media",
    "sales",
    "support",
    "help",
    "admin",
    "office",
    "general",
    "inquiries",
    "business",
)


def norm(value):
    return re.sub(
        r"[^a-z0-9]",
        "",
        unicodedata.normalize("NFKD", value.lower()).encode("ascii", "ignore").decode(),
    )


def decode_cf(hexstr):
    try:
        key = int(hexstr[:2], 16)
        return "".join(
            chr(int(hexstr[i : i + 2], 16) ^ key) for i in range(2, len(hexstr), 2)
        )
    except ValueError:
        return ""


def candidates():
    rows = list(csv.DictReader(open(HERE.parent / "all.csv", encoding="utf-8")))
    rel = {
        "AI",
        "Artificial intelligence and machine learning",
        "Developer Tools",
        "Infrastructure",
        "SaaS",
        "Enterprise Software & SaaS",
        "Big Data",
        "Fintech",
        "Productivity",
        "Security",
        "Engineering, Product and Design",
        "Open Source",
        "Machine Learning",
    }
    seen, out = set(), []
    for row in rows:
        key = norm(row["name"])
        if not key or key in seen:
            continue
        if row["source"] != "yc" or not row["website"] or not row["founders"]:
            continue
        try:
            year = int(row["year"])
        except ValueError:
            continue
        if year < 2023 or row["country"] not in (
            "United States",
            "Canada",
            "United Kingdom",
        ):
            continue
        if not ({t.strip() for t in row["tags"].split(";")} & rel):
            continue
        seen.add(key)
        out.append(row)
    return out


def classify(email, company, founders):
    local, _, domain = email.partition("@")
    local_key = norm(local)
    tokens = [norm(t) for t in re.split(r"[\s;]+", founders) if len(norm(t)) > 2]
    for name in re.split(r";", founders):
        parts = [norm(p) for p in name.split() if len(p) > 2]
        if parts and all(p in local_key for p in parts[:2]):
            return "personal", name.strip()
        if parts and parts[0] in local_key and len(parts) == 1:
            return "personal", name.strip()
    if local_key in ROLE or any(local_key.startswith(r) for r in ROLE):
        return "role", ""
    return "other", ""


def scan(row):
    base = row["website"].strip()
    if not base.startswith("http"):
        base = "https://" + base
    host = urlparse(base).netloc.replace("www.", "")
    found, seen = [], set()
    for path in PATHS:
        url = urljoin(base if base.endswith("/") else base + "/", path.lstrip("/"))
        try:
            response = requests.get(url, headers=UA, timeout=8, allow_redirects=True)
        except requests.RequestException:
            continue
        if response.status_code >= 400 or "text/html" not in response.headers.get(
            "content-type", ""
        ):
            continue
        text = response.text
        hits = []
        for match in CF_RE.finditer(text):
            value = decode_cf(match.group(1) or match.group(2))
            if value:
                hits.append((value, "cloudflare"))
        for email in EMAIL_RE.findall(text):
            hits.append((email, "page"))
        for email, via in hits:
            email = email.strip(".,;:()[]<>\"'").lower()
            if email in seen or not email or any(b in email for b in BAD):
                continue
            domain = email.partition("@")[2]
            if host.split(":")[0] not in domain and domain not in host:
                continue
            seen.add(email)
            kind, person = classify(email, row["name"], row["founders"])
            found.append(
                dict(
                    company=row["name"],
                    email=email,
                    kind=kind,
                    person_guess=person,
                    source_url=response.url,
                    found_via=via,
                )
            )
        if found:
            break
    return found


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    done = set()
    if OUT.exists():
        done = {r["company"] for r in csv.DictReader(open(OUT, encoding="utf-8"))}
    if SCANNED.exists():
        done |= {line.strip() for line in SCANNED.read_text(encoding="utf-8").splitlines() if line.strip()}
    todo = [r for r in candidates() if r["name"] not in done][:limit]
    print(f"{len(todo)} companies to scan, {len(done)} already done", flush=True)
    new_file = not OUT.exists()
    with OUT.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        if new_file:
            writer.writeheader()
        with ThreadPoolExecutor(max_workers=12) as pool:
            futures = {pool.submit(scan, row): row for row in todo}
            for i, future in enumerate(as_completed(futures), 1):
                try:
                    rows = future.result()
                except Exception as error:  # noqa: BLE001 - one bad site must not stop the run
                    print("fail", futures[future]["name"], error, flush=True)
                    continue
                for row in rows:
                    writer.writerow(row)
                with SCANNED.open("a", encoding="utf-8") as log:
                    log.write(futures[future]["name"] + "\n")
                if rows:
                    handle.flush()
                print(
                    f"{i}/{len(todo)} {futures[future]['name']}: {[r['email'] for r in rows]}",
                    flush=True,
                )


if __name__ == "__main__":
    main()
