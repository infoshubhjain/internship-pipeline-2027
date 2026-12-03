# Summer 2027 Recruiting & Outreach Engine

A verified, expandable database of companies, contacts, internship
opportunities, and personalized outreach emails for Summer 2027 software
engineering recruiting.

**Nothing in this directory sends email or submits an application.** Every
record is a draft for the candidate to review and act on.

## Files

| File | What it is |
|---|---|
| `candidate_profile.md` | Verified candidate profile (Dec 2026 full CV) |
| `project_industry_mapping.md` | Which projects map to which industries/employers |
| `outreach_template.md` | Voice, structure, and rules for outreach |
| `companies.csv` | 1,555 companies with scores, tiers, UIUC links, sources |
| `contacts.csv` | 64 verified people (real LinkedIn URLs or published emails only) |
| `opportunities.csv` | 6,200 internship listings from the repo's two trackers |
| `outreach_emails.csv` | 48 personalized drafts (`not_sent`) + follow-up template |
| `outreach_tracker.csv` | Per-contact outreach state; all `not_contacted` |
| `research_sources.csv` | Every source with URL, date, quality, batch |
| `research_progress.md` | Coverage map, gaps, and next batches — read this first |
| `build_seed.py` | Regenerates tracker-derived CSVs |
| `gen_company_research.py` | Source of truth for hand-researched companies |
| `merge_research.py` | Merges everything into final CSVs |
| `gen_emails.py` | Source of truth for outreach emails |

## Quick start

```bash
cd data/summer_2027_outreach

# regenerate everything from source data
python3 build_seed.py
python3 gen_company_research.py
python3 merge_research.py
python3 gen_emails.py

# inspect
python3 -c "import csv; [print(r) for r in csv.DictReader(open('outreach_emails.csv'))][:3]"
```

## How to use it

1. **Apply first where a real role exists.** Filter `opportunities.csv`
   for open Summer 2027 listings; the repo's main trackers
   (`Summer2027_SWE_Tracker.csv`, `Summer2027_Intl_Tracker.csv`) hold the
   authoritative application state.
2. **For outreach**, filter `companies.csv` by `priority_tier` = Tier 1,
   join `contacts.csv` on `company_id`, and open `outreach_emails.csv`
   for the matching draft.
3. **Send manually.** `outreach_emails.csv.status` stays `not_sent` until
   you send; then update `outreach_tracker.csv` (`outreach_status`,
   `first_contact_date`) and the email row's `status`.
4. **Follow up ~7 days later** if no response, using the
   `follow_up_template` column — keep it short, don't repeat the pitch.

## Data-quality guarantees

- No fabricated people, emails, funding, or company facts.
- Every contact has a public LinkedIn profile URL or a published email
  with a verification status (`verified_public`,
  `publicly_listed_unconfirmed`, `linkedin_only`).
- `speculative` outreach is never presented as a confirmed opening.
- Acquired companies (OpenRouter→Stripe, Anysphere→SpaceX, Galileo→Cisco,
  Langfuse→ClickHouse, Portkey→PANW, Nestybox→Docker, FutureAdvisor→
  BlackRock, TaxProper→Opendoor) are marked and angled accordingly.
- Every row carries `source_ids` traceable to `research_sources.csv`.

## Continuing research

See `research_progress.md` — it lists exact gaps (contacts to find,
niches to sweep, verifications pending) so the next session extends
this database instead of restarting it.
