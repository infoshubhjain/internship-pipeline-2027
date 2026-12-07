#!/usr/bin/env python3
"""Re-render the batch-8 drafts with the colon opening and varied projects.

The first pass lowercased the company description, which turned "AI ..." into
"aI ..." and read badly. This rebuilds only the drafts; contacts are untouched.
"""

import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TODAY = "2026-12-06"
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
    "retrieval": ("Mnemostack code retrieval", MNE),
    "eval": ("GroundWorks agent evals", GROUND),
    "infra": ("Meter LLM gateway", METER),
    "research": ("Alpha Engine", ALPHA),
    "product": ("ScrollEat and RecallRush", SCROLL),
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


def main():
    companies = {
        r["name"]: r
        for r in csv.DictReader(open(HERE.parent / "all.csv", encoding="utf-8"))
    }
    contacts = [
        r
        for r in csv.DictReader(open(HERE / "contacts_research.csv", encoding="utf-8"))
        if int(r["contact_id"].split("-")[1]) > 310
    ]
    urls = {
        r["company"]: r["source_url"]
        for r in csv.DictReader(open(HERE / "batch8_selection.csv", encoding="utf-8"))
    }
    blocks, rows = [], []
    for i, contact in enumerate(contacts):
        company = contact["company_name"]
        desc = clean(companies.get(company, {}).get("description", ""))
        if not desc:
            continue
        name, project = pick_project(desc)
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
        greeting = (
            contact["full_name"].split()[0]
            if contact["contact_category"] == "founder"
            else f"{company} team"
        )
        body = (
            f"Hi {greeting},\n\n{OPENINGS[i % 4].format(company=company, desc=desc)} {project} {second} "
            f"{extra}\n\nI'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering "
            f"internships. Happy to share my resume and GitHub if useful. {ASKS[i % 4]}"
        )
        assert '"""' not in body and "—" not in body and "\\" not in body
        subject = f"{name} at {company.replace(chr(34), '')}"
        assert 100 <= len(re.findall(r"[A-Za-z0-9'’@._+-]+", body)) <= 170
        blocks.append(
            f'e("{contact["contact_id"]}","{company.replace(chr(34), "")}","{contact["full_name"].replace(chr(34), "")}",'
            f'"email","{contact["professional_email"]}",\n  "{subject}",\n  """{body}""",\n  "{urls.get(company, "")}")\n\n'
        )
        rows.append(
            [
                contact["contact_id"],
                company,
                contact["professional_email"],
                subject,
                body,
            ]
        )

    path = HERE / "gen_emails.py"
    source = path.read_text(encoding="utf-8")
    start = source.index("# Batch 8: harvested company emails")
    end = source.index('FIELDS = ["email_id","contact_id"')
    source = (
        source[:start]
        + "# Batch 8: harvested company emails (2026-12-06). needs_review.\n"
        + "".join(blocks)
        + source[end:]
    )
    path.write_text(source, encoding="utf-8")

    with (HERE / "batch8_drafts.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["contact_id", "company", "email", "subject", "body"])
        writer.writerows(rows)
    print(f"re-rendered {len(rows)} drafts")


if __name__ == "__main__":
    main()
