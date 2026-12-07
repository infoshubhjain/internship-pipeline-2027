#!/usr/bin/env python3
"""Select founder emails from harvest for integration, preferring the first founder per company."""

import csv
import re
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
HARVEST = HERE / "founder_harvest.csv"
OUT = HERE / "founder_selection.csv"
ALL = HERE.parent / "all.csv"
CONTACTS = HERE / "contacts.csv"

FIELDS = [
    "company",
    "founder",
    "email",
    "verification",
    "person",
    "linkedin",
    "greeting",
    "source_url",
    "found_via",
    "yc_batch",
    "team_size",
    "description",
    "tags",
    "website",
]

BAD = {
    "support",
    "sales",
    "press",
    "security",
    "legal",
    "billing",
    "events",
    "trial",
    "marketing",
    "enterprise",
    "help",
    "report",
    "abuse",
    "privacy",
    "spam",
    "mail",
    "news",
    "bounces",
    "bounce",
    "notifications",
    "alerts",
    "status",
    "noreply",
    "no-reply",
    "donotreply",
    "do-not-reply",
    "webmaster",
    "postmaster",
    "hostmaster",
    "admin",
    "root",
}


def norm(value):
    return re.sub(
        r"[^a-z0-9]",
        "",
        unicodedata.normalize("NFKD", value.lower()).encode("ascii", "ignore").decode(),
    )


def main():
    companies = {
        norm(r["name"]): r for r in csv.DictReader(open(ALL, encoding="utf-8"))
    }
    existing = {
        r["professional_email"].lower()
        for r in csv.DictReader(open(CONTACTS, encoding="utf-8"))
        if r["professional_email"]
    }
    rows = list(csv.DictReader(open(HARVEST, encoding="utf-8")))
    rows = [r for r in rows if r["email"].lower() not in existing]

    best = {}
    for row in rows:
        local = row["email"].split("@")[0]
        if local in BAD:
            continue
        if row["company"] not in best:
            best[row["company"]] = row
        else:
            # Prefer site over HN
            if row["found_via"] == "site" and best[row["company"]]["found_via"] == "hn":
                best[row["company"]] = row

    out = []
    for company_name, row in best.items():
        company = companies.get(norm(company_name), {})
        linkedin = ""
        founders = [
            f.strip() for f in company.get("founders", "").split(";") if f.strip()
        ]
        linkedins = [u.strip() for u in company.get("founder_linkedins", "").split(";")]
        for i, f in enumerate(founders):
            if f == row["founder"] and i < len(linkedins):
                linkedin = linkedins[i]
                break
        if not linkedin and company.get("linkedin", "").strip():
            linkedin = company["linkedin"]

        greeting = row["founder"].split()[0]
        out.append(
            {
                "company": company_name,
                "founder": row["founder"],
                "email": row["email"],
                "verification": "verified_public"
                if row["found_via"] == "site"
                else "publicly_listed_unconfirmed",
                "person": row["founder"],
                "linkedin": linkedin,
                "greeting": greeting,
                "source_url": row["source_url"],
                "found_via": row["found_via"],
                "yc_batch": company.get("program", row["program"]),
                "team_size": company.get("team_size", row["team_size"]),
                "description": company.get("description", row["description"]),
                "tags": company.get("tags", row["tags"]),
                "website": company.get("website", row["website"]),
            }
        )

    out.sort(key=lambda r: (r["found_via"] != "site", r["company"].lower()))
    with OUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(out)
    print(
        f"{len(out)} companies selected (site: {sum(1 for r in out if r['found_via'] == 'site')}, hn: {sum(1 for r in out if r['found_via'] == 'hn')})"
    )


if __name__ == "__main__":
    main()
