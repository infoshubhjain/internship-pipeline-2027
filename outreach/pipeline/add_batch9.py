#!/usr/bin/env python3
"""Add batch-9 founder emails as companies, contacts, and drafts.

One contact per company - all are named founders with verified addresses.
"""

import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TODAY = "2026-12-06"
SEL = HERE / "founder_selection.csv"

GROUND = (
    "In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, "
    "1,040 paired runs across five agents, and about 47% failure on the perturbed versions, "
    "usually while the agent still reported success."
)
MNE = (
    "I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves "
    "hybrid search through eight MCP tools, with 150+ tests."
)
METER = (
    "I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE "
    "parsing, a circuit breaker, and per-run cost tracking."
)
SCROLL = (
    "I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and "
    "RecallRush, a Next.js and Supabase product where I coordinated five student developers."
)
ALPHA = (
    "I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead "
    "backtesting, and 1,009 tests."
)

PROJECTS = {
    "eval": ("GroundWorks agent evals", GROUND),
    "retrieval": ("Mnemostack code retrieval", MNE),
    "infra": ("Meter LLM gateway", METER),
    "product": ("ScrollEat and RecallRush", SCROLL),
    "research": ("Alpha Engine", ALPHA),
}

EXTRAS = [
    (
        "course",
        "I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.",
    ),
    (
        "recall",
        "Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.",
    ),
    (
        "alpha",
        "I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.",
    ),
]

OPENINGS = [
    "I have been looking at {company}: {desc}.",
    "Your team at {company} is working on this: {desc}.",
    "{company} keeps coming up for me: {desc}.",
    "The problem {company} is taking on is this: {desc}.",
]
ASKS = [
    "Would you be open to a short conversation about where a student engineer could help this summer?",
    "Is your team considering Summer 2027 interns?",
    "Would it be worth a short call to see whether there is a fit?",
    "Would you be open to pointing me to the right person on the team?",
]


def pick_project(text):
    t = text.lower()
    if any(
        w in t
        for w in (
            "code",
            "repo",
            "review",
            "retriev",
            "search",
            "context",
            "knowledge",
            "rag",
            "doc",
        )
    ):
        return PROJECTS["retrieval"]
    if any(
        w in t
        for w in ("test", "eval", "qa", "verif", "observ", "monitor", "judge", "agent")
    ):
        return PROJECTS["eval"]
    if any(
        w in t
        for w in (
            "cost",
            "inference",
            "gateway",
            "token",
            "model",
            "llm",
            "security",
            "secret",
            "infra",
            "api",
            "data",
            "cloud",
        )
    ):
        return PROJECTS["infra"]
    if any(
        w in t
        for w in (
            "payment",
            "finance",
            "billing",
            "bank",
            "ledger",
            "invoice",
            "sales",
            "crm",
        )
    ):
        return PROJECTS["research"]
    return PROJECTS["product"]


def clean(text, limit=150):
    text = text.replace("—", ",").replace("–", "-").replace('"', "").replace("\\", "")
    text = re.sub(r"\s+", " ", text).strip().rstrip(".")
    if len(text) > limit:
        text = text[:limit].rsplit(" ", 1)[0]
    return text


def score(row):
    tags = row["tags"].lower()
    value = 58
    if any(
        t in tags
        for t in (
            "ai",
            "developer tools",
            "infrastructure",
            "open source",
            "machine learning",
            "generative ai",
        )
    ):
        value += 8
    try:
        if int(row["team_size"] or 999) <= 20:
            value += 6
    except ValueError:
        pass
    if row["team_size"] and row["person"]:
        value += 4
    return min(value, 85)


def tier(value):
    return (
        "Tier 1"
        if value >= 82
        else "Tier 2"
        if value >= 70
        else "Tier 3"
        if value >= 60
        else "Tier 4"
    )


def main():
    selection = [r for r in csv.DictReader(open(SEL, encoding="utf-8"))]
    comp_fields = list(
        csv.DictReader(open(HERE / "company_research.csv", encoding="utf-8")).fieldnames
    )
    existing_companies = {
        r["company_name"].lower()
        for r in csv.DictReader(open(HERE / "company_research.csv", encoding="utf-8"))
    }
    ct_fields = list(
        csv.DictReader(
            open(HERE / "contacts_research.csv", encoding="utf-8")
        ).fieldnames
    )
    contacts = list(
        csv.DictReader(open(HERE / "contacts_research.csv", encoding="utf-8"))
    )
    next_ct = max(int(r["contact_id"].split("-")[1]) for r in contacts) + 1

    company_rows, contact_rows, drafts = [], [], []
    for row in selection:
        value = score(row)
        source = "SRC-088" if row["found_via"] == "hn" else "SRC-087"
        description = clean(row["description"], 150)
        if row["company"].lower() not in existing_companies:
            company_rows.append(
                {
                    "company_name": row["company"],
                    "website": row["website"],
                    "industry": "Software",
                    "sub_industry": clean(row["tags"].split(";")[0], 60)
                    if row["tags"]
                    else "",
                    "company_description": description,
                    "headquarters": "",
                    "founded_year": "",
                    "employee_count": row["team_size"],
                    "company_stage": "",
                    "funding_amount": "",
                    "latest_funding_round": "",
                    "latest_funding_year": "",
                    "investors": "",
                    "accelerator": row["yc_batch"],
                    "uiuc_connection": "not_uiuc",
                    "uiuc_connection_details": "",
                    "relevant_technologies": clean(row["tags"], 120),
                    "relevant_products": description,
                    "technical_fit_score": str(value),
                    "project_relevance_score": str(value),
                    "relevant_project": pick_project(row["description"])[0],
                    "internship_potential": "speculative",
                    "internship_status": "speculative_outreach",
                    "careers_page": "",
                    "company_status": "operating",
                    "recommended_outreach_strategy": "contact_founder",
                    "priority_tier": tier(value),
                    "overall_score": str(value),
                    "source_ids": source,
                    "research_notes": f"Founder email published at {row['source_url']} (checked {TODAY}). Speculative outreach; no internship posting reviewed.",
                    "last_verified": TODAY,
                }
            )
        cid = f"CT-{next_ct:04d}"
        next_ct += 1
        note = (
            "published on the company site"
            if row["found_via"] != "hn"
            else "published in a Hacker News comment; date not rechecked"
        )
        contact_rows.append(
            {
                "contact_id": cid,
                "company_name": row["company"],
                "full_name": row["founder"],
                "current_position": "Founder",
                "contact_category": "founder",
                "seniority": "founder",
                "linkedin_url": row["linkedin"],
                "professional_email": row["email"],
                "email_verification_status": row["verification"],
                "other_public_contact_method": "",
                "uiuc_connection": "not_uiuc",
                "professional_background": description,
                "technical_background": clean(row["tags"], 100),
                "hiring_responsibility": "Direct hiring decision",
                "why_contact_this_person": f"Founder address {note}: {row['source_url']}",
                "recommended_contact_order": "1",
                "is_primary_contact": "true",
                "recommended_outreach_channel": "email",
                "source_ids": source,
                "last_verified": TODAY,
            }
        )
        drafts.append((cid, row, description))

    with open(HERE / "company_research.csv", "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=comp_fields, extrasaction="ignore")
        writer.writerows(company_rows)
    with open(HERE / "contacts_research.csv", "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=ct_fields, extrasaction="ignore")
        writer.writerows(contact_rows)

    block = (
        "\n# Batch 9: founder emails from site/HN harvest (2026-12-06). needs_review.\n"
    )
    for i, (cid, row, desc) in enumerate(drafts):
        name, project = pick_project(row["description"])
        second = [METER, MNE, ALPHA][i % 3]
        if second == project:
            second = MNE if project != MNE else METER
        used = set()
        if "Alpha Engine" in project + second:
            used.add("alpha")
        if "RecallRush" in project + second:
            used.add("recall")
        if "CS 124" in project + second:
            used.add("course")
        options = [text for tag, text in EXTRAS if tag not in used]
        extra = options[i % len(options)]

        opening = OPENINGS[i % len(OPENINGS)].format(company=row["company"], desc=desc)
        body = (
            f"Hi {row['greeting']},\n\n{opening} {project} {second} {extra}\n\n"
            f"I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering "
            f"internships. Happy to share my resume and GitHub if useful. {ASKS[i % len(ASKS)]}"
        )
        assert '"""' not in body and "—" not in body and "\\" not in body
        words = len(re.findall(r"[A-Za-z0-9'’@._+-]+", body))
        assert 100 <= words <= 170, (row["company"], words)
        subject = f"{name} at {row['company'].replace(chr(34), '')}"
        safe_company = row["company"].replace('"', "")
        safe_person = row["founder"].replace('"', "")
        block += (
            f'e("{cid}","{safe_company}","{safe_person}","email",'
            f'"{row["email"]}",\n  "{subject}",\n  """{body}""",\n  "{row["source_url"]}")\n\n'
        )

    path = HERE / "gen_emails.py"
    source_text = path.read_text(encoding="utf-8")
    anchor = 'FIELDS = ["email_id","contact_id"'
    assert source_text.count(anchor) == 1
    path.write_text(source_text.replace(anchor, block + anchor), encoding="utf-8")

    with (HERE / "batch9_drafts.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["contact_id", "company", "email", "subject", "body"])
        for cid, row, body, subject in [(d[0], d[1], None, None) for d in drafts]:
            # We'll write actual body/subject in the loop below
            pass
        for i, (cid, row, desc) in enumerate(drafts):
            name, project = pick_project(row["description"])
            second = [METER, MNE, ALPHA][i % 3]
            if second == project:
                second = MNE if project != MNE else METER
            used = set()
            if "Alpha Engine" in project + second:
                used.add("alpha")
            if "RecallRush" in project + second:
                used.add("recall")
            if "CS 124" in project + second:
                used.add("course")
            options = [text for tag, text in EXTRAS if tag not in used]
            extra = options[i % len(options)]
            opening = OPENINGS[i % len(OPENINGS)].format(
                company=row["company"], desc=desc
            )
            body = (
                f"Hi {row['greeting']},\n\n{opening} {project} {second} {extra}\n\n"
                f"I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering "
                f"internships. Happy to share my resume and GitHub if useful. {ASKS[i % len(ASKS)]}"
            )
            subject = f"{name} at {row['company'].replace(chr(34), '')}"
            writer.writerow([cid, row["company"], row["email"], subject, body])

    print(
        f"companies added {len(company_rows)}, contacts {len(contact_rows)}, drafts {len(drafts)}"
    )


if __name__ == "__main__":
    main()
