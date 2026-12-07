#!/usr/bin/env python3
"""Find founder email addresses that are actually published, not guessed.

Targets come from outreach/all.csv rows that carry founder names and have no
contact yet. For each company the script reads Hacker News comments that
mention the company domain and the company's own about/team/press pages, then
keeps only addresses whose local part matches one of the listed founders and
whose domain belongs to that company. Resumable via founder_harvest_scanned.txt.

Output: founder_harvest.csv, one row per matched address.
"""

import csv
import html
import re
import sys
import time
import unicodedata
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urlparse

import requests

HERE = Path(__file__).resolve().parent
ALL = HERE.parent / "all.csv"
OUT = HERE / "founder_harvest.csv"
SCANNED = HERE / "founder_harvest_scanned.txt"
FIELDS = [
    "company",
    "founder",
    "email",
    "source_url",
    "found_via",
    "program",
    "team_size",
    "description",
    "tags",
    "website",
    "linkedin",
]
PAGES = ["", "/about", "/team", "/founders", "/leadership", "/people", "/company",
         "/press", "/news", "/blog", "/contact"]
UA = {"User-Agent": "Mozilla/5.0 (research; contact: shubhj3@illinois.edu)"}
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
CF_RE = re.compile(r'data-cfemail="([0-9a-fA-F]+)"|email-protection#([0-9a-fA-F]+)')
BAD = (
    "example.",
    "sentry",
    "wixpress",
    "yourdomain",
    "domain.com",
    "email.com",
    "noreply",
    "no-reply",
    "wordpress",
    "squarespace",
    "cloudflare",
    "w3.org",
    "schema.org",
    "u003e",
    "u003c",
    "\\u00",
    ".png",
    ".jpg",
    ".svg",
    ".webp",
    ".js",
    ".css",
    "@2x",
    "godaddy",
    "namecheap",
)


def norm(value):
    return re.sub(
        r"[^a-z0-9]",
        "",
        unicodedata.normalize("NFKD", value.lower()).encode("ascii", "ignore").decode(),
    )


def host(url):
    netloc = urlparse(
        url if url.startswith("http") else "https://" + url
    ).netloc.lower()
    return (
        netloc.split(":")[0][4:] if netloc.startswith("www.") else netloc.split(":")[0]
    )


def variants(name):
    parts = [p for p in re.split(r"[\s.]+", name.strip()) if p]
    if not parts:
        return set()
    first, last = norm(parts[0]), norm(parts[-1])
    out = {
        first,
        first + last,
        first + "." + last,
        first + "_" + last,
        first + "-" + last,
    }
    if len(first) > 1:
        out.add(first[0] + last)
    if len(last) > 1:
        out.add(first + last[0])
        if len(last) >= 4:
            out.add(last)
    return {v for v in out if len(v) >= 3}


def decode_cf(hex_value):
    try:
        data = bytes.fromhex(hex_value)
        key = data[0]
        return "".join(chr(b ^ key) for b in data[1:])
    except (ValueError, IndexError):
        return ""


def page_emails(url):
    try:
        response = requests.get(url, headers=UA, timeout=12)
        if response.status_code != 200:
            return []
    except requests.RequestException:
        return []
    text = html.unescape(response.text)
    found = set(EMAIL_RE.findall(text))
    for match in CF_RE.finditer(text):
        decoded = decode_cf(match.group(1) or match.group(2))
        if "@" in decoded:
            found.add(decoded)
    return [
        (e.lower(), url)
        for e in found
        if e.lower().endswith(("@",)) is False and not any(b in e.lower() for b in BAD)
    ]


def search_hn(domain):
    hits = []
    for page in range(2):
        params = {"query": domain, "tags": "comment", "hitsPerPage": 50, "page": page}
        for attempt in range(2):
            try:
                response = requests.get(
                    "https://hn.algolia.com/api/v1/search", params=params, timeout=15
                )
                if response.status_code == 200:
                    batch = response.json().get("hits", [])
                    hits += batch
                    if len(batch) < 50:
                        return hits
                    break
            except requests.RequestException:
                pass
            time.sleep(1 + attempt)
    return hits


def scan(row):
    domain = host(row["website"])
    if not domain:
        return []
    founders = [f.strip() for f in row["founders"].split(";") if f.strip()]
    if not founders:
        return []
    by_variant = {}
    for founder in founders:
        for variant in variants(founder):
            by_variant[variant] = founder
    matches, seen = [], set()

    def keep(email, source, via):
        local, _, email_domain = email.partition("@")
        if email in seen:
            return
        related = (
            email_domain == domain
            or email_domain.endswith("." + domain)
            or domain.endswith("." + email_domain)
        )
        if not related:
            return
        founder = by_variant.get(norm(local))
        if not founder:
            return
        seen.add(email)
        matches.append(
            dict(
                company=row["name"],
                founder=founder,
                email=email,
                source_url=source,
                found_via=via,
                program=row["program"],
                team_size=row["team_size"],
                description=row["description"],
                tags=row["tags"],
                website=row["website"],
                linkedin="",
            )
        )

    for hit in search_hn(domain):
        text = html.unescape(hit.get("comment_text") or "")
        if domain not in text:
            continue
        for email in EMAIL_RE.findall(text):
            keep(
                email.strip(".,;:()[]<>\"'").lower(),
                f"https://news.ycombinator.com/item?id={hit['objectID']}",
                "hn",
            )

    for path in PAGES:
        for email, url in page_emails("https://" + domain + path):
            keep(email, url, "site")
    return matches


def candidates(limit):
    contacted = {
        norm(r["company_name"])
        for r in csv.DictReader(open(HERE / "contacts.csv", encoding="utf-8"))
    }
    done = set()
    if SCANNED.exists():
        done = {
            norm(line)
            for line in SCANNED.read_text(encoding="utf-8").splitlines()
            if line.strip()
        }
    recent = (
        "YC Fall 2026",
        "YC Winter 2026",
        "YC Summer 2025",
        "YC Fall 2025",
        "YC Winter 2025",
        "YC Summer 2026",
        "YC Spring 2026",
    )
    rank = {name: i for i, name in enumerate(recent)}
    rows, seen = [], set()
    for row in csv.DictReader(open(ALL, encoding="utf-8")):
        name = norm(row["name"])
        if (
            name in seen
            or name in contacted
            or name in done
            or not row.get("founders", "").strip()
            or not row.get("website", "").strip()
        ):
            continue
        seen.add(name)
        rows.append(row)
    rows.sort(
        key=lambda r: (
            rank.get(r["program"], 99),
            r["program"].startswith("YC") is False,
        )
    )
    return rows[:limit]


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    todo = candidates(limit)
    print(f"{len(todo)} companies to scan", flush=True)
    new_file = not OUT.exists()
    with OUT.open("a", newline="", encoding="utf-8") as out:
        writer = csv.DictWriter(out, fieldnames=FIELDS, extrasaction="ignore")
        if new_file:
            writer.writeheader()
        with ThreadPoolExecutor(max_workers=4) as pool:
            futures = {pool.submit(scan, row): row for row in todo}
            for i, future in enumerate(as_completed(futures), 1):
                rows = future.result()
                for row in rows:
                    writer.writerow(row)
                with SCANNED.open("a", encoding="utf-8") as log:
                    log.write(futures[future]["name"] + "\n")
                if rows:
                    out.flush()
                    print(
                        f"{i}/{len(todo)} {futures[future]['name']}: {[r['email'] for r in rows]}",
                        flush=True,
                    )


if __name__ == "__main__":
    main()
