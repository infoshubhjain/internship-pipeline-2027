#!/usr/bin/env python3
"""Merge researched batch data into the final outreach CSVs.

Inputs:
  companies_base.csv      - tracker-derived companies (CO-0001..)
  company_research.csv    - hand-researched companies (matched by name)
  contacts_research.csv   - hand-researched contacts (CT-####)
  research_sources_seed.csv - tracker sources

Outputs:
  companies.csv      - merged company database
  contacts.csv       - contact database with resolved company_id
  research_sources.csv - all sources
  outreach_tracker.csv - one row per contact, initialized not_contacted
"""
import csv, os, re, unicodedata
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
TODAY = date.today().isoformat()

def norm(name):
    n = re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", name.lower()).encode("ascii", "ignore").decode())
    return n

def load(name):
    with open(os.path.join(ROOT, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def write(name, rows, fields):
    with open(os.path.join(ROOT, name), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print(f"wrote {name}: {len(rows)} rows")

def main():
    base = load("companies_base.csv")
    research = load("company_research.csv")
    contacts = load("contacts_research.csv")
    src_seed = load("research_sources_seed.csv")

    base_by_norm = {norm(r["company_name"]): r for r in base}
    # alias fixes for known name variants
    aliases = {
        "litellmberriai": "litellm",
        "berriai": "litellm",
        "anyspherecursor": "cursor",
        "cometopik": "comet",
        "openrouter": "openrouter",
    }

    merged = list(base)
    next_id = max(int(r["company_id"].split("-")[1]) for r in merged) + 1
    matched = 0
    for r in research:
        key = norm(r["company_name"])
        target = None
        if key in base_by_norm:
            target = base_by_norm[key]
        else:
            for alias, canon in aliases.items():
                if key == alias and canon in base_by_norm:
                    target = base_by_norm[canon]
                    break
        if target is not None:
            # fill empty fields with researched data; research wins on key fields
            matched += 1
            for k, v in r.items():
                if k in ("company_name", "company_id"):
                    continue
                if v and (not target.get(k) or k in (
                    "industry","sub_industry","company_description","website",
                    "uiuc_connection","uiuc_connection_details","company_stage",
                    "funding_amount","latest_funding_round","latest_funding_year",
                    "investors","accelerator","relevant_project","research_notes",
                    "recommended_outreach_strategy","careers_page","company_status",
                    "priority_tier","overall_score")):
                    target[k] = v
            # append research notes
            note = f"[research {TODAY}] {r.get('research_notes','')}"
            target["research_notes"] = ((target.get("research_notes","") + " ") + note).strip()
            target["source_ids"] = ",".join(sorted(set(filter(None, (target.get("source_ids","") + "," + r.get("source_ids","")).split(",")))))
            target["last_verified"] = TODAY
        else:
            r["company_id"] = f"CO-{next_id:04d}"
            next_id += 1
            merged.append(r)
    print(f"research rows: {len(research)}, merged into existing: {matched}, new: {len(research)-matched}")

    # dedupe tracker-internal variants (e.g. "Sierra Space" vs "Sierraspace")
    by_key = {}
    order = []
    for c in merged:
        k = norm(c["company_name"])
        if k not in by_key:
            by_key[k] = c
            order.append(k)
        else:
            keep, drop = by_key[k], c
            # keep the row with more populated fields; tie -> higher score
            def richness(r):
                return sum(1 for v in r.values() if v)
            def score(r):
                try:
                    return int(r.get("overall_score") or 0)
                except ValueError:
                    return 0
            if (richness(drop), score(drop)) > (richness(keep), score(keep)):
                by_key[k], drop = drop, keep
                # swap in order list not needed; by_key holds keeper
            # fill empties on keeper from drop; union source_ids
            for f, v in drop.items():
                if f in ("company_id","company_name","source_ids","research_notes"):
                    continue
                if v and not by_key[k].get(f):
                    by_key[k][f] = v
            keep = by_key[k]
            keep["source_ids"] = ",".join(sorted(set(filter(None, (keep.get("source_ids","")+","+drop.get("source_ids","")).split(",")))))
            keep["research_notes"] = ((keep.get("research_notes","")+" ")+f"[dedupe {TODAY}] merged variant '{drop['company_name']}' ({drop['company_id']})").strip()
            keep["last_verified"] = TODAY
    deduped = [by_key[k] for k in order]
    print(f"dedupe: {len(merged)} -> {len(deduped)}")
    merged = deduped

    # resolve contacts to company ids
    comp_lookup = {}
    for c in merged:
        comp_lookup[norm(c["company_name"])] = c["company_id"]
    # extra aliases for contact->company matching
    comp_alias = {"litellmberriai": "litellm", "anyspherecursor": "cursor", "cometopik": "comet",
                  "harpreetsingh": "harpreetsinghautomation"}
    out_contacts = []
    for ct in contacts:
        key = norm(ct["company_name"])
        cid = comp_lookup.get(key)
        if cid is None and key in comp_alias:
            cid = comp_lookup.get(comp_alias[key])
        ct["company_id"] = cid or ""
        ct["last_verified"] = TODAY
        out_contacts.append(ct)

    # outreach tracker from contacts
    previous_tracker = {r["contact_id"]: r for r in load("outreach_tracker.csv")}
    tracker_rows = []
    for ct in out_contacts:
        tracker_rows.append({
            "contact_id": ct["contact_id"], "company_id": ct["company_id"],
            "company_name": ct["company_name"], "person_name": ct["full_name"],
            "contact_method": ct["recommended_outreach_channel"],
            "outreach_priority": "high" if ct["is_primary_contact"] == "true" else "medium",
            "outreach_status": "not_contacted",
            "first_contact_date": "", "follow_up_date": "", "follow_up_count": "0",
            "response_received": "", "response_summary": "", "next_action": "",
            "referral_status": "", "interview_status": "", "notes": "",
        })
        if ct["contact_id"] in previous_tracker:
            tracker_rows[-1].update({k: v for k, v in previous_tracker[ct["contact_id"]].items()
                                     if k not in ("company_id", "company_name", "person_name", "contact_method")})

    comp_fields = ["company_id","company_name","website","industry","sub_industry",
        "company_description","headquarters","other_locations","founded_year",
        "employee_count","company_stage","funding_amount","latest_funding_round",
        "latest_funding_year","investors","accelerator","uiuc_connection",
        "uiuc_connection_details","relevant_technologies","relevant_products",
        "technical_fit_score","project_relevance_score","relevant_project",
        "internship_potential","internship_status","careers_page","company_status",
        "recommended_outreach_strategy","priority_tier","overall_score","source_ids",
        "research_notes","last_verified"]
    contact_fields = ["contact_id","company_id","company_name","full_name","current_position",
        "contact_category","seniority","linkedin_url","professional_email",
        "email_verification_status","other_public_contact_method","uiuc_connection",
        "professional_background","technical_background","hiring_responsibility",
        "why_contact_this_person","recommended_contact_order","is_primary_contact",
        "recommended_outreach_channel","source_ids","last_verified"]
    tracker_fields = ["contact_id","company_id","company_name","person_name","contact_method",
        "outreach_priority","outreach_status","first_contact_date","follow_up_date",
        "follow_up_count","response_received","response_summary","next_action",
        "referral_status","interview_status","notes"]
    src_fields = ["source_id","source_name","source_url","source_category","source_type",
        "relevant_company_or_person","relevant_year","relevant_yc_batch",
        "information_supported","source_quality","date_accessed","research_notes"]

    # new sources discovered this batch
    new_sources = [
        ("SRC-003","SearchAnyone UIUC founders directory","https://searchanyone.ai/founders/school/uiuc","directory","web","47 UIUC alumni YC founders across 40 companies","2010-2026","all","Founder names, companies, YC batches, LinkedIn URLs, UIUC education","high",TODAY,"Primary source for UIUC-YC founder contacts"),
        ("SRC-004","Landuyt Center UIUC startups in YC F25","https://landuyt.illinois.edu/news/80223","university","web","8 UIUC-founded YC Fall 2025 startups","2025","F25","UIUC founder names, companies, funding (Multifactor $15M)","high",TODAY,"Official UIUC entrepreneurship center"),
        ("SRC-005","UIUC Research Park + OTM startup directories","https://researchpark.illinois.edu/tenant-directory/ ; https://www.otm.illinois.edu/browse-technologies-startups/startups","university","web","Research Park tenants; OTM startups","current","","UIUC-affiliated companies and contacts","high",TODAY,">120 RP companies; 60+ OTM startups"),
        ("SRC-006","Company sites, YC pages, LinkedIn, Reuters, Contrary Research","multiple","company","web","eval/infra/devtools companies batch","2024-2026","","Company details, founders, funding, LinkedIn URLs","high",TODAY,"Galileo, Braintrust, Patronus, Arize, Raindrop, Confident AI, Langfuse, OpenRouter, LiteLLM, Factory, Cognition, Anysphere, Poolside, Magic, Augment, Sourcegraph, Tessl, LangChain, Fireworks, Baseten, DeepInfra"),
        ("SRC-007","vcmaps LLMOps & AI Observability map + OnePC landscape","https://vcmaps.com/maps/llmops-observability ; https://onepc.org/en/track/eval-and-observability","directory","web","112 LLMOps companies","2026","","Segment funding totals and company lists","medium",TODAY,"Funding figures approximate; verify before quoting"),
        ("SRC-008","Big tech / growth company tracker rows + public knowledge","repo:Summer2027_SWE_Tracker.csv","tracker","scraped_csv","OpenAI, Anthropic, xAI, Perplexity, Harvey, Sierra, Glean, Replit, Lovable, Hebbia, Mercor, Handshake, Whatnot, Discord, Roblox","current","","Company presence and tracker listings","medium",TODAY,"Details not deeply verified this batch"),
        ("SRC-009","YC company pages (FullSeam, GovGuard, Respan)","https://www.ycombinator.com/companies/*","accelerator","web","FullSeam W26, GovGuard P26","2026","W26/P26","Founder bios and UIUC education","high",TODAY,"Thomas Dowling UIUC BA + Oxford Rhodes"),
        ("SRC-010","Repo outreach drafts","repo:outreach/drafts/*.md ; repo:outreach/legacy/send_ready_contacts.csv","repo","draft","Quadrillion, Wajo, Corello, Circleback, CTGT, Pure","2026","","Existing verified-contact drafts migrated into this system","high",TODAY,"Drafts were already verified; migrated not rewritten"),
        ("SRC-011","LinkedIn/YC/news batch-2 contact verification","linkedin.com; ycombinator.com; company blogs","company","web","Multifactor, Nori, Sava, Helonic, LangChain, Poolside, Magic, Augment/Harness, Tessl, Fireworks, Baseten, DeepInfra, Comet, Maxim/Bifrost, HoneyHive/Elastic, Future AGI, LangWatch, Openlayer, Martian, Unify, Promptfoo/OpenAI, Traceloop/ServiceNow","2026","","Founder names, LinkedIn URLs, funding, acquisition statuses","high",TODAY,"Acquisitions found: Augment->Harness, Traceloop->ServiceNow, Promptfoo->OpenAI, HoneyHive->Elastic; renames: Articulate->Helonic, Maxim->Bifrost; departures: Athina founders->Gooseworks, Beyang Liu->Amp, Igor Ostrovsky->Harness"),
        ("SRC-012","LinkedIn/company-site batch-3 niche verification","linkedin.com; company sites","company","web","Greptile, Graphite, Qodo, Zed, Temporal, Inngest, LiveKit, Supabase, Turso, Neon, Convex, Upstash, PlanetScale, Snyk, Drata, Socket, Apollo, Attio, Gong, Navan, Cline, Freeplay, Vals AI, TrueFoundry, Restate, Fivetran/dbt, Hightouch","2026","","Founder names, LinkedIn URLs, funding, M&A statuses","high",TODAY,"Acquisitions found: Graphite->Cursor->SpaceXAI, Turso->Supabase, Neon->Databricks ($1B), Wiz->Google ($32B), dbt Labs->Fivetran, Airtable->Bending Spoons; closures: Freeplay Apr 2026; CEO changes: Apollo (Matt Curl), Snyk (interim)"),
    ]
    src_rows = src_seed + [dict(zip(src_fields, s)) for s in new_sources] + load("research_sources_extra.csv")

    write("companies.csv", merged, comp_fields)
    # Base company IDs can disappear when spelling variants are deduplicated.
    opportunities = load("opportunities.csv")
    opportunity_fields = list(opportunities[0]) if opportunities else []
    for opportunity in opportunities:
        opportunity["company_id"] = comp_lookup.get(norm(opportunity["company_name"]), opportunity["company_id"])
    write("opportunities.csv", opportunities, opportunity_fields)
    write("contacts.csv", out_contacts, contact_fields)
    write("research_sources.csv", src_rows, src_fields)
    write("outreach_tracker.csv", tracker_rows, tracker_fields)

if __name__ == "__main__":
    main()
