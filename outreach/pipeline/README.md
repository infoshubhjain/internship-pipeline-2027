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
| `companies.csv` | 1,733 companies with scores, tiers, UIUC links, sources |
| `contacts.csv` | 294 researched people and contact channels |
| `opportunities.csv` | 6,203 tracker and employer-posting leads; check verification status |
| `outreach_emails.csv` | 234 unique-contact drafts; filter `send_readiness` for manual outreach |
| `email_rewrites.csv` | Individually researched replacements applied during regeneration |
| `outreach_tracker.csv` | Per-contact outreach state; currently all `not_contacted` |
| `company_contacts_sheet.csv` | 25-column, priority-ranked contact view in the format of `uiuc_contacts_new.csv`; regenerate with `python3 build_company_contacts_sheet.py` after the source CSVs change |
| `research_sources.csv` | Every source with URL, date, quality, batch |
| `verified_opportunities.csv`, `verified_sources.csv` | Employer-posting research retained across seed rebuilds; check `hiring_status` before applying |
| `research_progress.md` | Coverage map, gaps, and next batches — read this first |
| `build_seed.py` | Regenerates tracker-derived CSVs |
| `gen_company_research.py` | Source of truth for hand-researched companies |
| `merge_research.py` | Merges everything into final CSVs |
| `gen_emails.py` | Source of truth for outreach emails |
| `FIRST_WAVE.md` | Small, reviewed starting sequence for manual outreach |

## Quick start

```bash
cd outreach/pipeline

# regenerate everything from source data
python3 build_seed.py
python3 gen_company_research.py
python3 merge_research.py
python3 gen_emails.py

# inspect the first three drafts
python3 -c "import csv,itertools; print(*itertools.islice(csv.DictReader(open('outreach_emails.csv')), 3), sep='\n')"
```

## How to use it

1. **Apply first where a real role exists.** Filter `opportunities.csv`
   for Summer 2027 listings, then confirm the employer's live apply page. Rows
   marked `official_posting_live_status_unconfirmed` have official posting text
   but could not be checked directly for current application availability. The repo's main trackers
   (`applications/online_apps/Summer2027_SWE_Tracker.csv`, `applications/online_apps/Summer2027_Intl_Tracker.csv`) hold the
   authoritative application state.
2. **For outreach**, filter `companies.csv` by `priority_tier` = Tier 1,
   join `contacts.csv` on `company_id`, and open `outreach_emails.csv`
   for the matching draft.
3. **Start with `FIRST_WAVE.md`.** It distinguishes a verified public address
   from a dated or unconfirmed channel. Check the live role and read the draft.
   `email_quality_status=copy_reviewed` marks the writing pass. Filter
   `send_readiness` to `ready_email` or `ready_linkedin` for a first manual
   outreach queue. Confirm the recipient's current role on the linked profile
   before sending. `apply_first` means submit through the live official role
   first; `verify_address` and `verify_profile` require another source check;
   `hold_current_role` and `do_not_send` must stay out of the queue. LinkedIn
   messages are drafts for that channel, not email addresses.
4. **Send manually.** After sending, update `outreach_tracker.csv`
   (`outreach_status`, `first_contact_date`) and `outreach_emails.csv.status`.
   Regeneration preserves these fields.
5. **Follow up ~7 days later** if no response, using the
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
