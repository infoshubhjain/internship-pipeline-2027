#!/usr/bin/env python3
"""Turn the raw email harvest into one reviewable contact candidate per company.

Reads email_harvest.csv and email_harvest_hn.csv, drops role inboxes that are
not an outreach route (support, sales, security, legal, press, billing), drops
placeholder addresses, resolves a founder name/LinkedIn where the local part
matches, and writes batch8_selection.csv. Writes nothing else.
"""

import csv
import re
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALL = HERE.parent / "all.csv"
OUT = HERE / "batch8_selection.csv"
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
}
PLACE = {
    "myhnusername",
    "random",
    "test",
    "demo",
    "example",
    "yourname",
    "name",
    "email",
    "user",
    "admin",
    "root",
    "null",
    "none",
    "nobody",
}
STRONG = {
    "hello",
    "hi",
    "hey",
    "team",
    "contact",
    "info",
    "inquiries",
    "general",
    "office",
    "people",
    "founders",
    "founder",
    "careers",
    "hiring",
    "jobs",
    "talent",
    "recruiting",
}
FIELDS = [
    "company",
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
        for r in csv.DictReader(open(HERE / "contacts.csv", encoding="utf-8"))
        if r["professional_email"]
    }
    rows = []
    for name in ("email_harvest.csv", "email_harvest_hn.csv"):
        path = HERE / name
        if path.exists():
            rows += list(csv.DictReader(open(path, encoding="utf-8")))

    best = {}
    for row in rows:
        email = row["email"].lower()
        local = email.split("@")[0]
        if email in existing or local in BAD or local in PLACE:
            continue
        if local.startswith(("random", "test", "trial", "noreply", "no-reply")):
            continue
        if re.fullmatch(r"\d+", local) or len(local) < 2:
            continue
        company = companies.get(norm(row["company"]), {})
        founder_names = [
            n.strip() for n in company.get("founders", "").split(";") if n.strip()
        ]
        linkedins = [u.strip() for u in company.get("founder_linkedins", "").split(";")]
        local_key = norm(local.replace(".", "").replace("_", "").replace("-", ""))
        person, linkedin = "", ""
        for i, founder in enumerate(founder_names):
            parts = [norm(p) for p in founder.split() if len(p) > 2]
            if parts and parts[0] in local_key:
                person = founder
                linkedin = linkedins[i] if i < len(linkedins) else ""
                break
        if row["kind"] == "personal" and not person:
            person = row["person_guess"]
        if row["kind"] == "personal":
            rank = 0 if person else 1
        elif person:
            rank = 1
        elif local in (
            "founders",
            "founder",
            "careers",
            "hiring",
            "jobs",
            "talent",
            "recruiting",
        ):
            rank = 2
        elif local in STRONG:
            rank = 3
        else:
            # An unclassified local part is only kept when it looks like a person,
            # otherwise it is an address we cannot attribute and do not use.
            if not re.fullmatch(r"[a-z]+([._-][a-z]+)?", local):
                continue
            rank = 4
        if row["company"] not in best or rank < best[row["company"]][0]:
            best[row["company"]] = (rank, row, person, linkedin)

    out = []
    for company_name, (rank, row, person, linkedin) in best.items():
        company = companies.get(norm(company_name), {})
        greeting = person.split()[0] if person else f"{company_name} team"
        out.append(
            {
                "company": company_name,
                "email": row["email"],
                "verification": "verified_public"
                if row["found_via"] == "page"
                else "publicly_listed_unconfirmed",
                "person": person,
                "linkedin": linkedin,
                "greeting": greeting,
                "source_url": row["source_url"],
                "found_via": row["found_via"],
                "yc_batch": company.get("program", ""),
                "team_size": company.get("team_size", ""),
                "description": company.get("description", ""),
                "tags": company.get("tags", ""),
                "website": company.get("website", ""),
            }
        )
    out.sort(key=lambda r: (r["found_via"] != "page", r["company"].lower()))
    with OUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(out)
    print(
        f"{len(out)} companies; {sum(1 for r in out if r['person'])} named people; "
        f"{sum(1 for r in out if r['verification'] == 'verified_public')} site-published"
    )


if __name__ == "__main__":
    main()
