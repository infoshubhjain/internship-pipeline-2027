# Summer 2027 Outreach Engine — Research Progress

Last updated: 2026-12-02

This file exists so a future session can continue the research without
restarting. Read this first, then the CSVs.

## What exists now

| File | Rows | Contents |
|---|---|---|
| `candidate_profile.md` | — | Verified profile from the Dec 2, 2026 full CV |
| `project_industry_mapping.md` | — | Project → industry/employer mapping |
| `outreach_template.md` | — | Voice, structure, and rules for outreach |
| `companies.csv` | 1,568 | 1,445 tracker-derived (deduped) + ~123 hand-researched |
| `contacts.csv` | 108 | All contacts have a verified public LinkedIn URL or published email |
| `opportunities.csv` | 6,200 | 5,018 SWE tracker + 1,182 international tracker rows |
| `outreach_emails.csv` | 90 | 8 formal-internship + 82 speculative; all `not_sent` |
| `outreach_tracker.csv` | 108 | One row per contact, all `not_contacted` |
| `research_sources.csv` | 12 | SRC-001..012 with URLs, dates, quality |
| `companies_base.csv`, `company_research.csv`, `contacts_research.csv` | — | Intermediate inputs to `merge_research.py` |
| `build_seed.py` | — | Regenerates opportunities/companies_base from the two trackers |
| `gen_company_research.py` | — | Source of truth for hand-researched company rows → `company_research.csv` |
| `merge_research.py` | — | Merges base + research → `companies.csv`, `contacts.csv`, `outreach_tracker.csv`, `research_sources.csv` |
| `gen_emails.py` | — | Source of truth for outreach emails → `outreach_emails.csv` |

## Pipeline to regenerate everything

```bash
cd data/summer_2027_outreach
python3 build_seed.py        # opportunities.csv, companies_base.csv, research_sources_seed.csv
python3 gen_company_research.py  # company_research.csv
python3 merge_research.py    # companies.csv, contacts.csv, outreach_tracker.csv, research_sources.csv
python3 gen_emails.py        # outreach_emails.csv
```

`merge_research.py` matches researched companies to tracker rows by
normalized name (plus a small alias table). Researched fields overwrite or
fill; tracker fields (listing counts, priorities) are preserved.

## Research coverage by batch

- **SRC-001/002 (tracker-derived):** 1,460 companies / 6,200 opportunities from
  `Summer2027_SWE_Tracker.csv` and `Summer2027_Intl_Tracker.csv`. Status
  preserved: `Not Applied` → open, everything else → closed.
- **SRC-003 (SearchAnyone UIUC×YC directory):** 47 UIUC alumni across ~40 YC
  companies; produced founder names, LinkedIn URLs, batches, companies.
- **SRC-004 (Landuyt Center, UIUC):** 8 UIUC-founded YC F25 startups incl.
  funding details (Multifactor $15M seed, Nexus).
- **SRC-005 (UIUC Research Park + OTM):** tenants/startups incl. Lanward,
  Hisia Space, Archean Sciences, HexaF, Globi Social, EarthSense, IntelinAir,
  Habiterre, Epicore, SpectroClick, Quicket Solutions.
- **SRC-006 (company sites/YC/LinkedIn/news):** AI eval/observability
  (Galileo, Braintrust, Patronus, Arize, Raindrop, Confident AI, Langfuse),
  LLM infra (OpenRouter, LiteLLM/Berri, Portkey→PANW, Helicone→Mintlify),
  coding agents/devtools (Factory, Cognition, Anysphere/Cursor→SpaceX,
  Poolside, Magic, Augment, Sourcegraph, Tessl, Replit, LangChain),
  inference (Fireworks, Baseten, DeepInfra, Together AI already tracked).
- **SRC-007 (vcmaps LLMOps map):** eval niche long tail — Traceloop,
  Promptfoo, Cleanlab, Comet/Opik, Maxim, HoneyHive, Future AGI, Athina,
  LangWatch, Openlayer, Martian, Unify. Funding figures approximate.
- **SRC-008 (Big tech/growth):** brief rows for OpenAI, Anthropic, Perplexity,
  Harvey, Sierra, Glean, Replit, Lovable, Hebbia, Mercor, Handshake,
  Whatnot, Discord, Roblox — most already exist in tracker; details not
  deeply verified this batch.
- **SRC-009 (YC company pages):** FullSeam W26 (Thomas Dowling, UIUC BA +
  Oxford Rhodes), GovGuard P26.
- **SRC-010 (existing outreach/):** 9 drafts migrated into contacts +
  emails (Quadrillion ×4 routes, Wajo, Corello, Circleback, CTGT, Pure).
- **SRC-011 (batch-2 LinkedIn/YC/news verification, Dec 2):** founder
  contacts for Multifactor (Vivek Nair), Nori (Harish Agarwal), Sava
  (Nimit Maru), Helonic (Milind Sagaram + founders@helonic.com), LangChain
  (Harrison Chase), Poolside (Jason Warner), Magic (Eric Steinberger),
  Augment (Matt McClernan), Tessl (Guy Podjarny), Fireworks (Lin Qiao),
  Baseten (Tuhin Srivastava), DeepInfra (Nikola Borisov), Comet (Gideon
  Mendels + published email), Maxim/Bifrost (Vaibhavi Gangwar), HoneyHive
  (Mohak Sharma), Future AGI (Nikhil Pareek), LangWatch (Manouk Draisma),
  Openlayer (Gabriel Bayomi), Martian (Etan Ginsberg), Unify (Daniel
  Lenton), OpenAI (Ian Webster via Promptfoo acquisition).
  **Status corrections found:** Augment→Harness, Traceloop→ServiceNow,
  Promptfoo→OpenAI, HoneyHive→Elastic, Articulate→Helonic, Maxim→Bifrost;
  Athina founders departed to Gooseworks (new company row added);
  Beyang Liu→Amp; Igor Ostrovsky→Harness. LangChain $300M@$3B (Nov 2026);
  DeepInfra $153.6M total.
- **SRC-012 (batch-3 niche verification, Dec 2):** devtools/agent-infra/
  data/product/security sweep. New contacts: Daksh Gupta (Greptile),
  Itamar Friedman (Qodo), Nathan Sobo (Zed), Samar Abbas + Maxim Fateev
  (Temporal), Tony Holdstock-Brown (Inngest), Russ d'Sa (LiveKit),
  Paul Copplestone (Supabase), Jamie Turner + James Cowling (Convex),
  Enes Akar (Upstash), Sam Lambert (PlanetScale), Adam Markowitz (Drata),
  Feross Aboukhadijeh (Socket), Tim Zheng (Apollo), Nicolas Sharp (Attio),
  Amit Bendov (Gong), Saoud Rizwan (Cline), Rayan Krishnan (Vals AI),
  Nikunj Bajaj (TrueFoundry), Stephan Ewen (Restate), George Fraser
  (Fivetran), Kashish Gupta (Hightouch, publishes email).
  **More status corrections:** Graphite→Cursor→SpaceXAI, Turso→Supabase,
  Neon→Databricks (~$1B), Wiz→Google ($32B), dbt Labs→Fivetran (Jun 2026),
  Airtable→Bending Spoons (Sep 2026); Freeplay closed Apr 2026; Apollo CEO
  →Matt Curl (Tim Zheng chairman); Snyk interim CEO. Tier-1 adds: Greptile,
  LiveKit, Cline, Vals AI, TrueFoundry, Restate.

## Known gaps / next batches

1. **Contacts missing for:** Flick (Ray Wang), Quicket Solutions
   (Burner/Singh), Parallel Bio (Robert DiFazio), V-Flow (paul sobotka),
   ReSchedule (Taylor Fairbank), Gooseworks (Shiv Sakhuja — LinkedIn known:
   linkedin.com/in/shivsakhuja, contact row not yet added), Nori co-founder
   Dave Zohrob, Sava co-founder Rush Sadiwala, Openlayer co-founders
   Vikas Nair/Rishab Ramanathan, Martian co-CEO Shriyash Upadhyay,
   Unify founding engineers. Second founders at GovGuard, Mod AI, Kastle,
   Origin, Kaigo, Vena Vitals, Glimmer, Revery have contact rows but no
   emails yet — write differentiated follow-ups only if primary goes
   unanswered ~1 week.
2. **Cleanlab** still lacks a verified founder contact (MIT spinout;
   find current CEO via cleanlab.ai/about).
3. **Devtools/infra/product/security niches** not yet swept: Greptile,
   Graphite, Qodo, Tabnine, Supermaven, Cline, Aider, Zed, Temporal,
   Inngest, Restate, LiveKit, Supabase, Neon, Turso, Convex, Upstash,
   Intercom, Gong, Apollo, Clay, Attio, Mercury, Ramp, Brex, Navan, Wiz,
   Snyk, Vanta, Drata — many likely already in tracker; check
   `companies.csv` before adding.
4. **Mid-size/emerging companies** beyond the eval niche: devtools
   (Greptile, Graphite, Qodo, Tabnine, Supermaven, Cline, Aider, Zed),
   infra (Temporal, Inngest, Restate, LiveKit, Supabase, Neon, Turso,
   Convex, Upstash), product (Intercom, Gong, Apollo, Clay, Attio,
   Mercury, Ramp, Brex, Navan), security (Wiz, Snyk, Vanta, Drata).
   Many likely already in tracker — check before adding.
6. **VC portfolio sweeps:** a16z, Sequoia, Benchmark, YC, Amplify, SPC,
   Conviction, Lux portfolio pages → new-company discovery at scale.
7. **UIUC deeper:** CS department industry partners, SIG groups, prior
   internship employers on the CV (MegaSVS, HDF Group, QuantHQ,
   Llama Naturals, OnCARE, ConvAI collaborators' companies), campus
   recruiting contacts at UIUC career center.
8. **Verify before sending:** every `not_sent` email; Circleback email is
   `publicly_listed_unconfirmed`; LiteLLM email `krrish@berri.ai` is
   published on the YC page; Anand Kannappan's personal site publishes a
   gmail — decide whether to use it or LinkedIn only.
9. **Re-verify statuses:** OpenRouter (Stripe merger), Anysphere
   (SpaceX), Galileo (Cisco), Langfuse (ClickHouse), Portkey (PANW),
   Helicone (Mintlify), Nestybox (Docker), FutureAdvisor (BlackRock),
   TaxProper (Opendoor) — all marked acquired; outreach angles adjusted.
10. **opportunities.csv** has no rows for researched companies yet —
    check their careers pages (Greenhouse/Lever/Ashby) for Summer 2027
    listings; promote any real listings to `A_verified_summer2027`.

## Rules that must not be broken

- Never fabricate contacts, emails, funding, or personalization.
- `opportunity_type=speculative` means no confirmed opening — say so.
- Nothing sends without explicit user authorization.
- Tracker writes go through `tracker_io.write_csv` where applicable.
- Preserve `companies_base.csv` provenance; edit `company_research.csv`
  (via `gen_company_research.py`) for researched fields.

## Batch 4 (2026-12-02): YC startups / small tech
- 72 new companies (207 total), 92 new contacts (200 total, CT-0109..CT-0200)
- Focus: agent infra, vertical AI agents, devtools, robotics, fintech infra, voice AI, security
- 12 new verified-email contacts; 73 new drafts (166 total); 26 email-channel files in `emails ready to send/`
- Notable UIUC-affiliated: Uttkarsh Singh (fAlpha), Eric Mills (Permute), Yash Yardi (Jvala), Surya Sridharan (Operator), Aarush Bhardwaj (Plyxl), Pranav (MochaCare, prior batch)
- Direct adjacency: LatentForce (LatentGraph MCP code-context), Agnost AI, Experiential Labs, Xulux (agent evals)

## Batch 5 (2026-12-02): small consulting / dev studios / AI agencies
- 94 new companies (301 research rows), 94 new contacts (294 total, CT-0201..CT-0294)
- Focus: boutique AI consultancies, n8n/automation agencies, product studios, fractional CTOs
- Email-first: 47 new verified/published email contacts; 71 new drafts (237 total); 73 email-channel files
- Notable published-email contacts: Frederic Bauerfeind, Aviz Maeir, Mika Weissenberger, Kevin Gilbert, Steve Messina, Mihai Tugui, Kedar Gaikwad, Don Fournier, Akhil Chandna
