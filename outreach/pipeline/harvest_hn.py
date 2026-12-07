#!/usr/bin/env python3
"""Find company-domain emails that founders published in Hacker News comments.

Complements harvest_emails.py: many founders post a personal address in their
Launch HN thread but keep it off the marketing site. Only addresses on the
company's own domain are kept, so a customer's address in the same thread is
never attributed to the company. Resumable via email_harvest_hn_scanned.txt.
"""

import csv
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urlparse

import requests

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from harvest_emails import FIELDS, candidates, classify  # noqa: E402

OUT = HERE / "email_harvest_hn.csv"

SCANNED = HERE / "email_harvest_hn_scanned.txt"
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
STRONG = {"personal", "role"}


def domain_of(url):
    host = urlparse(url if url.startswith("http") else "https://" + url).netloc.lower()
    return host[4:] if host.startswith("www.") else host


def search_hn(domain):
    params = {"query": domain, "tags": "comment", "hitsPerPage": 40}
    for attempt in range(3):
        try:
            response = requests.get(
                "https://hn.algolia.com/api/v1/search", params=params, timeout=15
            )
            if response.status_code == 200:
                return response.json().get("hits", [])
        except requests.RequestException:
            pass
        time.sleep(1 + attempt)
    return []


def scan(row):
    domain = domain_of(row["website"])
    if not domain:
        return []
    found, seen = [], set()
    for hit in search_hn(domain):
        text = hit.get("comment_text") or ""
        if domain not in text:
            continue
        for email in EMAIL_RE.findall(text):
            email = email.strip(".,;:()[]<>\"'").lower()
            email_domain = email.partition("@")[2]
            site_root = domain.split(".")[0]
            email_root = email_domain.split(".")[0]
            related = (email_domain in domain or domain in email_domain or
                       (len(site_root) >= 5 and site_root in email_domain) or
                       (len(email_root) >= 5 and email_root in domain))
            if email in seen or not related:
                continue
            seen.add(email)
            kind, person = classify(email, row["name"], row["founders"])
            found.append(
                dict(
                    company=row["name"],
                    email=email,
                    kind=kind,
                    person_guess=person,
                    source_url=f"https://news.ycombinator.com/item?id={hit['objectID']}",
                    found_via="hn",
                )
            )
    return found


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    redo = "--redo" in sys.argv
    done, have = set(), set()
    if SCANNED.exists() and not redo:
        done = {
            line.strip()
            for line in SCANNED.read_text(encoding="utf-8").splitlines()
            if line.strip()
        }
    if OUT.exists():
        for row in csv.DictReader(open(OUT, encoding="utf-8")):
            if row["kind"] in STRONG:
                have.add(row["company"])
    todo = [r for r in candidates() if r["name"] not in done and r["name"] not in have][
        :limit
    ]
    print(
        f"{len(todo)} companies to query, {len(done)} done, {len(have)} already have an email",
        flush=True,
    )
    new_file = not OUT.exists()
    with OUT.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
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
                    handle.flush()
                    print(
                        f"{i}/{len(todo)} {futures[future]['name']}: {[r['email'] for r in rows]}",
                        flush=True,
                    )


if __name__ == "__main__":
    main()
