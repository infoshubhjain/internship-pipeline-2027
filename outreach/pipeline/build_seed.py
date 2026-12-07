#!/usr/bin/env python3
"""Seed outreach/pipeline CSVs from the repo's verified tracker data.

Sources (already scraped and verified by the internship-search pipeline):
  - Summer2027_SWE_Tracker.csv   (US SWE internships)
  - Summer2027_Intl_Tracker.csv  (international internships)

Outputs:
  - opportunities.csv  (one row per listing)
  - companies_base.csv (one row per unique company, tracker-derived fields only)
  - research_sources.csv seed rows for the two trackers

Researched company/contact/email data lives in separate hand-maintained CSVs
(company_research.csv, contacts_research.csv) merged by merge_research.py.
"""
import csv, os, re, sys
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(ROOT, "..", "..", "applications", "online_apps"))
TODAY = date.today().isoformat()

def norm_company(name):
    n = name.strip()
    n = re.sub(r"[^A-Za-z0-9 &]", "", n)
    return re.sub(r"\s+", " ", n).strip().lower()

def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def main():
    swe = load(os.path.join(REPO, "Summer2027_SWE_Tracker.csv"))
    intl = load(os.path.join(REPO, "Summer2027_Intl_Tracker.csv"))

    # ---- companies ----
    companies = {}  # norm_name -> row
    def company_row(name, source):
        key = norm_company(name)
        if key not in companies:
            companies[key] = {
                "company_id": "", "company_name": name.strip(), "website": "",
                "industry": "", "sub_industry": "", "company_description": "",
                "headquarters": "", "other_locations": "",
                "founded_year": "", "employee_count": "", "company_stage": "",
                "funding_amount": "", "latest_funding_round": "",
                "latest_funding_year": "", "investors": "", "accelerator": "",
                "uiuc_connection": "", "uiuc_connection_details": "",
                "relevant_technologies": "", "relevant_products": "",
                "technical_fit_score": "", "project_relevance_score": "",
                "relevant_project": "", "internship_potential": "",
                "internship_status": "", "careers_page": "",
                "company_status": "operating", "recommended_outreach_strategy": "",
                "priority_tier": "", "overall_score": "",
                "source_ids": "", "research_notes": "", "last_verified": TODAY,
                "_listings": 0, "_live": 0, "_prio": [], "_cats": set(),
                "_locs": set(), "_links": [], "_srcs": set(),
            }
        return companies[key]

    src_ids = {}
    def sid(name, url, cat, stype, notes):
        if name not in src_ids:
            src_ids[name] = f"SRC-{len(src_ids)+1:03d}"
        return src_ids[name]

    swe_src = sid("Summer2027_SWE_Tracker.csv (repo pipeline)",
                  "repo:Summer2027_SWE_Tracker.csv", "tracker", "scraped_csv",
                  "Aggregated SWE internship listings, scraped/verified by update_all.py")
    intl_src = sid("Summer2027_Intl_Tracker.csv (repo pipeline)",
                   "repo:Summer2027_Intl_Tracker.csv", "tracker", "scraped_csv",
                   "International internship listings via company board APIs")

    # ---- opportunities ----
    opps = []
    oid = 0
    for r in swe:
        oid += 1
        c = company_row(r["Company"], swe_src)
        c["_srcs"].add(swe_src)
        c["_listings"] += 1
        if r["Status"] == "Not Applied":
            c["_live"] += 1
        c["_prio"].append(int(r["Priority"]) if r["Priority"].isdigit() else 5)
        c["_cats"].add(r["Category"])
        if r["Location"]:
            c["_locs"].add(r["Location"])
        c["_links"].append(r["Link"])
        status = "open" if r["Status"] == "Not Applied" else "closed"
        cat = "A_verified_summer2027" if "summer" in (r["Role"] + r["Notes"]).lower() or "2027" in r["Role"] else "A_listed_internship"
        opps.append({
            "opportunity_id": f"OPP-{oid:05d}", "company_id": "",
            "company_name": r["Company"], "position_title": r["Role"],
            "position_type": "internship",
            "job_description": r.get("Notes", ""), "job_url": r["Link"],
            "location": r["Location"], "work_arrangement": "",
            "posted_date": r["Date Posted"], "application_deadline": r["Application Deadline"],
            "internship_period": "", "eligibility_requirements": r["Eligibility"],
            "work_authorization_information": r["Work Authorization/Sponsorship Notes"],
            "sponsorship_information": r["Work Authorization/Sponsorship Notes"],
            "hiring_status": status, "opportunity_category": cat,
            "relevance_to_my_background": r["Score Reasons"],
            "priority": r["Priority"], "source_ids": swe_src,
            "last_verified": TODAY,
        })

    intl_start = oid
    for r in intl:
        oid += 1
        c = company_row(r["Company"], intl_src)
        c["_srcs"].add(intl_src)
        c["_listings"] += 1
        if r["Status"] == "Not Applied":
            c["_live"] += 1
        c["_prio"].append(5)
        c["_cats"].add(r["Category"])
        loc = ", ".join(x for x in [r["City"], r["Country"]] if x)
        if loc:
            c["_locs"].add(loc)
        c["_links"].append(r["Link"])
        status = "open" if r["Status"] == "Not Applied" else "closed"
        opps.append({
            "opportunity_id": f"OPP-{oid:05d}", "company_id": "",
            "company_name": r["Company"], "position_title": r["Title"],
            "position_type": "internship",
            "job_description": r.get("Why It Fits", "") + (" Barriers: " + r["Barriers"] if r.get("Barriers") else ""),
            "job_url": r["Link"], "location": loc, "work_arrangement": "",
            "posted_date": r["Date Posted"], "application_deadline": r["Application Deadline"],
            "internship_period": f"{r['Expected Start']} to {r['Expected End']}",
            "eligibility_requirements": f"Undergrad: {r['Undergrad Eligible']}; Intl: {r['International Eligible']}; Visa: {r['Visa Category']} ({r['Visa Explanation']})",
            "work_authorization_information": r["Work Auth Required"],
            "sponsorship_information": r["Visa Sponsorship"],
            "hiring_status": status, "opportunity_category": "A_verified_international",
            "relevance_to_my_background": r["Why It Fits"],
            "priority": "", "source_ids": intl_src,
            "last_verified": TODAY,
        })

    # Hand-checked employer postings have stable IDs and survive seed regeneration.
    verified_path = os.path.join(ROOT, "verified_opportunities.csv")
    if os.path.exists(verified_path):
        for verified in load(verified_path):
            url = verified["job_url"].split("?")[0].rstrip("/")
            opps = [o for o in opps if o["job_url"].split("?")[0].rstrip("/") != url]
            opps.append(verified)

    # ---- finalize companies ----
    comp_rows = []
    for i, (key, c) in enumerate(sorted(companies.items(), key=lambda kv: kv[1]["company_name"].lower()), 1):
        cid = f"CO-{i:04d}"
        c["company_id"] = cid
        best_prio = min(c["_prio"])
        live = c["_live"]
        # rough overall score: tracker priority is 1(best)-5(worst) -> invert to 0-100 scale
        prio_score = {1: 95, 2: 80, 3: 60, 4: 40, 5: 25}.get(best_prio, 30)
        live_bonus = min(20, live * 5)
        c["internship_potential"] = "high" if live >= 3 else ("medium" if live >= 1 else "speculative")
        c["internship_status"] = "open_listings" if live else "closed_or_unverified"
        c["overall_score"] = min(100, prio_score + live_bonus)
        c["priority_tier"] = ("Tier 1" if c["overall_score"] >= 80 else
                              "Tier 2" if c["overall_score"] >= 60 else
                              "Tier 3" if c["overall_score"] >= 40 else "Tier 4")
        c["careers_page"] = next((l for l in c["_links"] if "greenhouse" in l or "lever" in l or "ashby" in l or "myworkday" in l or "careers" in l or "jobs" in l), "")
        c["other_locations"] = "; ".join(sorted(c["_locs"])[:8])
        c["relevant_technologies"] = "; ".join(sorted(c["_cats"]))
        c["source_ids"] = ",".join(sorted(c["_srcs"]))
        comp_rows.append({k: v for k, v in c.items() if not k.startswith("_")})

    # link opportunities to company ids
    name_to_id = {norm_company(r["company_name"]): r["company_id"] for r in comp_rows}
    for o in opps:
        o["company_id"] = name_to_id.get(norm_company(o["company_name"]), o.get("company_id", ""))

    # ---- write ----
    def write(name, rows, fields=None):
        fields = fields or (list(rows[0].keys()) if rows else [])
        path = os.path.join(ROOT, name)
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
        print(f"wrote {name}: {len(rows)} rows")

    opp_fields = ["opportunity_id","company_id","company_name","position_title","position_type",
        "job_description","job_url","location","work_arrangement","posted_date",
        "application_deadline","internship_period","eligibility_requirements",
        "work_authorization_information","sponsorship_information","hiring_status",
        "opportunity_category","relevance_to_my_background","priority","source_ids","last_verified"]
    write("opportunities.csv", opps, opp_fields)

    comp_fields = ["company_id","company_name","website","industry","sub_industry",
        "company_description","headquarters","other_locations","founded_year",
        "employee_count","company_stage","funding_amount","latest_funding_round",
        "latest_funding_year","investors","accelerator","uiuc_connection",
        "uiuc_connection_details","relevant_technologies","relevant_products",
        "technical_fit_score","project_relevance_score","relevant_project",
        "internship_potential","internship_status","careers_page","company_status",
        "recommended_outreach_strategy","priority_tier","overall_score","source_ids",
        "research_notes","last_verified"]
    write("companies_base.csv", comp_rows, comp_fields)

    src_fields = ["source_id","source_name","source_url","source_category","source_type",
        "relevant_company_or_person","relevant_year","relevant_yc_batch",
        "information_supported","source_quality","date_accessed","research_notes"]
    src_rows = [{
        "source_id": swe_src, "source_name": "Summer2027_SWE_Tracker.csv",
        "source_url": "repo:Summer2027_SWE_Tracker.csv", "source_category": "tracker",
        "source_type": "scraped_csv", "relevant_company_or_person": "1,451 companies",
        "relevant_year": "2026-2027", "relevant_yc_batch": "",
        "information_supported": "US SWE internship listings, roles, locations, links, deadlines, sponsorship notes",
        "source_quality": "high", "date_accessed": TODAY,
        "research_notes": "Generated by internship-search update_all.py pipeline",
    }, {
        "source_id": intl_src, "source_name": "Summer2027_Intl_Tracker.csv",
        "source_url": "repo:Summer2027_Intl_Tracker.csv", "source_category": "tracker",
        "source_type": "scraped_csv", "relevant_company_or_person": "international listings",
        "relevant_year": "2026-2027", "relevant_yc_batch": "",
        "information_supported": "International internship listings with visa classification and match scores",
        "source_quality": "high", "date_accessed": TODAY,
        "research_notes": "Generated by intl_tracker.py via company board APIs",
    }]
    if os.path.exists(verified_path):
        src_rows += load(os.path.join(ROOT, "verified_sources.csv"))
    write("research_sources_seed.csv", src_rows, src_fields)

if __name__ == "__main__":
    main()
