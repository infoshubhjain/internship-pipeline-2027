#!/usr/bin/env python3
"""Regenerate company_research.csv with guaranteed column alignment.
Data is dict-based so missing fields are explicit."""
import csv

COLS = ["company_name","website","industry","sub_industry","company_description",
"headquarters","founded_year","employee_count","company_stage","funding_amount",
"latest_funding_round","latest_funding_year","investors","accelerator",
"uiuc_connection","uiuc_connection_details","relevant_technologies","relevant_products",
"technical_fit_score","project_relevance_score","relevant_project","internship_potential",
"internship_status","careers_page","company_status","recommended_outreach_strategy",
"priority_tier","overall_score","source_ids","research_notes","last_verified"]

D = "2026-12-02"
R = []
def c(name, **kw):
    row = {k: "" for k in COLS}
    row["company_name"] = name
    row["last_verified"] = D
    row.update(kw)
    R.append(row)

# ---------- UIUC × YC (SearchAnyone SRC-003 + Landuyt SRC-004) ----------
c("Driver", website="https://www.driver.ai", industry="Software", sub_industry="AI devtools",
  company_description="Context layer for codebases; helps AI coding tools understand large repositories",
  headquarters="San Francisco", founded_year="2024", company_stage="seed", accelerator="Y Combinator W24",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Adam Tilton studied at UIUC before YC",
  relevant_technologies="LLM context; code search; developer tools", relevant_products="codebase context API",
  technical_fit_score="85", project_relevance_score="85", relevant_project="Mnemostack",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 1", overall_score="88", source_ids="SRC-003",
  research_notes="YC W24 company; founder Adam Tilton UIUC alumnus per SearchAnyone directory")

c("GovGuard", website="https://govguard.com", industry="Government", sub_industry="Workflow automation",
  company_description="Automates government workflows starting with FOIA requests",
  headquarters="San Francisco", founded_year="2026", company_stage="pre-seed/seed", accelerator="Y Combinator P26",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Aditya Sabharwal (UIUC CS Masters) and Gleb Hulting studied at UIUC",
  relevant_technologies="LLM workflows; document processing; govtech", relevant_products="FOIA automation platform",
  technical_fit_score="70", project_relevance_score="70", relevant_project="Mega Service Solutions pipelines",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 2", overall_score="72", source_ids="SRC-003",
  research_notes="YC P26; two UIUC founders; Aditya Sabharwal profile on YC directory")

c("Respan", website="https://respan.ai", industry="Software", sub_industry="AI observability",
  company_description="Self-driving observability, evals, and gateway for AI agents (formerly Keywords AI)",
  headquarters="San Francisco", founded_year="2024", company_stage="seed", funding_amount="$5M raised",
  latest_funding_round="seed", latest_funding_year="2025", investors="Y Combinator; Lightspeed India",
  accelerator="Y Combinator W24",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Andy Li studied at UIUC; ex-Apple",
  relevant_technologies="LLM observability; evals; API gateway", relevant_products="AI agent observability platform",
  technical_fit_score="95", project_relevance_score="95", relevant_project="Meter; GroundWorks",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 1", overall_score="92", source_ids="SRC-003;SRC-007",
  research_notes="YC W24; vcmaps lists Respan (formerly Keywords AI) $5M raised; UIUC founder per SearchAnyone")

c("Signadot", website="https://www.signadot.com", industry="Software", sub_industry="DevOps/validation",
  company_description="Scalable validation infrastructure for AI agents; testing and verification for agentic systems",
  headquarters="San Francisco", founded_year="2020", company_stage="growth", funding_amount="$105M raised",
  latest_funding_round="Series B", latest_funding_year="2024", investors="Kleiner Perkins; others",
  accelerator="Y Combinator W20",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Arjun Iyer studied at UIUC; ex-Oracle",
  relevant_technologies="agent validation; testing infra; Kubernetes", relevant_products="agent testing platform",
  technical_fit_score="90", project_relevance_score="85", relevant_project="GroundWorks",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_engineering_leader",
  priority_tier="Tier 1", overall_score="86", source_ids="SRC-003;SRC-007",
  research_notes="YC W20; UIUC founder per SearchAnyone; agent validation infra directly adjacent to GroundWorks")

c("Refresh", website="https://www.refresh.dev", industry="Software", sub_industry="AI training data",
  company_description="Training gyms and environments for computer-use and software-engineering agents",
  headquarters="San Francisco", founded_year="2025", company_stage="seed", accelerator="Y Combinator P25",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Christopher Settles studied at UIUC; ex-Uber",
  relevant_technologies="RL environments; agent training; evals", relevant_products="agent training gyms",
  technical_fit_score="85", project_relevance_score="80", relevant_project="GroundWorks",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 1", overall_score="82", source_ids="SRC-003",
  research_notes="YC P25; UIUC founder; agent training environments adjacent to perturbation evals")

c("StableBrowse", website="https://stablebrowse.ai", industry="Software", sub_industry="AI data/evals",
  company_description="Platform to help frontier labs build better models (data and eval workflows)",
  headquarters="San Francisco", founded_year="2026", company_stage="pre-seed", accelerator="Y Combinator P26",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Deepit Shah studied at UIUC; ex-Amazon",
  relevant_technologies="model training data; evals", relevant_products="frontier-lab data platform",
  technical_fit_score="80", project_relevance_score="80", relevant_project="GroundWorks",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 1", overall_score="80", source_ids="SRC-003",
  research_notes="YC P26; UIUC founder ex-Amazon")

c("Mod AI", website="https://usemod.ai", industry="Software", sub_industry="Fintech automation",
  company_description="Automates invoice and accounts-payable processing for growing enterprises",
  headquarters="San Francisco", founded_year="2025", company_stage="seed", accelerator="Y Combinator F25",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Evan Meyer (ex-LinkedIn) and Sunjeet Chugh (ex-Amazon) are UIUC-affiliated founders; Jeet Chugh current UIUC student",
  relevant_technologies="document AI; AP automation; data pipelines", relevant_products="touchless AP automation",
  technical_fit_score="70", project_relevance_score="65", relevant_project="Mega Service Solutions pipelines",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 2", overall_score="72", source_ids="SRC-003;SRC-004",
  research_notes="YC F25; UIUC founders/students per Landuyt Center article")

c("Bluejay", website="https://getbluejay.ai", industry="Software", sub_industry="Voice AI testing",
  company_description="Test, monitor, and improve voice and chat AI agents",
  headquarters="San Francisco", founded_year="2025", company_stage="seed", accelerator="Y Combinator P25",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Faraz Siddiqi studied at UIUC; ex-Microsoft",
  relevant_technologies="voice agent evals; monitoring", relevant_products="agent testing platform",
  technical_fit_score="85", project_relevance_score="85", relevant_project="GroundWorks",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 1", overall_score="82", source_ids="SRC-003",
  research_notes="YC P25; UIUC founder ex-Microsoft; agent QA directly relevant")

c("BlueHill Payments", website="https://www.usebluehill.com", industry="Software", sub_industry="Fintech",
  company_description="Client management, communication, and payments in one platform for agencies",
  headquarters="San Francisco", founded_year="2022", company_stage="growth", accelerator="Y Combinator S22",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Himanshu Minocha studied at UIUC; ex-HubSpot and Oracle",
  relevant_technologies="payments; client portal; SaaS", relevant_products="agency payments platform",
  technical_fit_score="60", project_relevance_score="55", relevant_project="RecallRush full-stack",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="60", source_ids="SRC-003",
  research_notes="YC S22; UIUC founder ex-HubSpot/Oracle")

c("Omnara", website="https://omnara.com", industry="Software", sub_industry="Agent infrastructure",
  company_description="Control plane for AI agents; manage and orchestrate coding agents",
  headquarters="San Francisco", founded_year="2025", company_stage="seed", accelerator="Y Combinator S25",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Ishaan Sehgal studied at UIUC; ex-Microsoft and Roblox",
  relevant_technologies="agent orchestration; control plane", relevant_products="agent management platform",
  technical_fit_score="85", project_relevance_score="80", relevant_project="Mnemostack",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 1", overall_score="82", source_ids="SRC-003",
  research_notes="YC S25; UIUC founder; agent control plane relevant to MCP/code tooling")

c("Kastle", website="https://kastle.ai", industry="Software", sub_industry="AI agents/fintech",
  company_description="AI agents for mortgage servicing and lending operations",
  headquarters="San Francisco", founded_year="2024", company_stage="seed", accelerator="Y Combinator S24",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Nitish Poddar studied at UIUC; ex-Verkada",
  relevant_technologies="LLM agents; mortgage tech; workflow automation", relevant_products="mortgage AI agents",
  technical_fit_score="75", project_relevance_score="70", relevant_project="Mega Service Solutions pipelines",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 2", overall_score="74", source_ids="SRC-003",
  research_notes="YC S24; UIUC founder ex-Verkada; also appears in SWE tracker")

c("Memoir", website="https://www.trymemoir.ai", industry="Software", sub_industry="Marketing AI",
  company_description="Generates marketing campaigns from everything a team ships",
  headquarters="San Francisco", founded_year="2026", company_stage="pre-seed", accelerator="Y Combinator P26",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Maanav Agrawal BS/MCS UIUC; ex-IMC Trading and PwC",
  relevant_technologies="LLM content generation; marketing automation", relevant_products="AI marketing platform",
  technical_fit_score="65", project_relevance_score="60", relevant_project="AI learning platform agents",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="66", source_ids="SRC-003",
  research_notes="YC P26; UIUC founder")

c("Origin", website="https://origin.bio", industry="Healthcare", sub_industry="Biotech AI",
  company_description="AI and data platform for cancer therapeutics research",
  headquarters="San Francisco", founded_year="2026", company_stage="pre-seed", accelerator="Y Combinator W26",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Malhar Bhide and Yash Rathod studied at UIUC",
  relevant_technologies="bioinformatics; ML for therapeutics", relevant_products="cancer research platform",
  technical_fit_score="60", project_relevance_score="55", relevant_project="Alpha Engine data pipelines",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="62", source_ids="SRC-003",
  research_notes="YC W26; two UIUC founders")

c("AgentPhone", website="https://agentphone.ai", industry="Software", sub_industry="Telecom API",
  company_description="Phone numbers and voice infrastructure for AI agents",
  headquarters="San Francisco", founded_year="2026", company_stage="pre-seed", accelerator="Y Combinator P26",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Manav Modi studied at UIUC",
  relevant_technologies="telecom APIs; voice agents; agent infrastructure", relevant_products="agent telephony platform",
  technical_fit_score="75", project_relevance_score="70", relevant_project="Meter (agent-facing infra)",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 2", overall_score="74", source_ids="SRC-003",
  research_notes="YC P26; UIUC founder; infrastructure layer for agents")

c("Aemon", website="https://aemon.ai", industry="Software", sub_industry="AI services",
  company_description="Forward-deployed AI research engineers embedded with customers",
  headquarters="San Francisco", founded_year="2026", company_stage="pre-seed", accelerator="Y Combinator W26",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Ray Xu studied at UIUC; ex-IBM",
  relevant_technologies="forward-deployed AI; applied research", relevant_products="AI engineering services",
  technical_fit_score="70", project_relevance_score="65", relevant_project="GroundWorks research",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 2", overall_score="70", source_ids="SRC-003",
  research_notes="YC W26; UIUC founder ex-IBM")

c("Parrot", website="https://www.useparrot.com", industry="Software", sub_industry="Vertical AI",
  company_description="Agentic operating system for auto repair shops",
  headquarters="San Francisco", founded_year="2026", company_stage="pre-seed", accelerator="Y Combinator P26",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Liam McBride studied at UIUC",
  relevant_technologies="vertical AI agents; shop management", relevant_products="auto repair OS",
  technical_fit_score="65", project_relevance_score="60", relevant_project="ScrollEat vertical backend",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="64", source_ids="SRC-003",
  research_notes="YC P26; UIUC founder")

c("Rudus", website="https://rudus.ai", industry="Software", sub_industry="Construction tech",
  company_description="AI takeoffs and estimating for concrete contractors",
  headquarters="San Francisco", founded_year="2026", company_stage="pre-seed", accelerator="Y Combinator P26",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Rishi Pankhaniya studied at UIUC; ex-Airbnb and Apple",
  relevant_technologies="document AI; takeoff automation; estimating", relevant_products="construction estimating AI",
  technical_fit_score="70", project_relevance_score="65", relevant_project="document pipelines",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 2", overall_score="70", source_ids="SRC-003",
  research_notes="YC P26; UIUC founder ex-Airbnb/Apple")

c("Tinfoil", website="https://tinfoil.sh", industry="Software", sub_industry="Privacy infra",
  company_description="Encrypted AI inference with verifiable privacy guarantees",
  headquarters="San Francisco", founded_year="2025", company_stage="seed", accelerator="Y Combinator P25",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Tanya Verma studied at UIUC; ex-Cloudflare",
  relevant_technologies="confidential computing; encrypted inference; security", relevant_products="private AI inference",
  technical_fit_score="85", project_relevance_score="75", relevant_project="Meter security audit angle",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 1", overall_score="80", source_ids="SRC-003",
  research_notes="YC P25; UIUC founder ex-Cloudflare; security engineering fit")

c("pap!", website="https://joinpap.com", industry="Consumer", sub_industry="Agentic commerce",
  company_description="AI agents that earn consumers money when they shop, travel, and live",
  headquarters="San Francisco", founded_year="2024", company_stage="seed", accelerator="Y Combinator S24",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Weijie Wang studied at UIUC; ex-Wish",
  relevant_technologies="consumer agents; agentic commerce", relevant_products="shopping agents platform",
  technical_fit_score="70", project_relevance_score="65", relevant_project="ScrollEat consumer app",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 2", overall_score="70", source_ids="SRC-003",
  research_notes="YC S24; UIUC founder ex-Wish")

c("MochaCare", website="https://www.mochacare.com", industry="Healthcare", sub_industry="Agentic care",
  company_description="Agentic care management platform for healthcare organizations",
  headquarters="San Francisco", founded_year="2026", company_stage="pre-seed", accelerator="Y Combinator W26",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Pranav Uppiliappan studied at UIUC",
  relevant_technologies="healthcare agents; care coordination", relevant_products="care management agents",
  technical_fit_score="65", project_relevance_score="60", relevant_project="agent workflows",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="64", source_ids="SRC-003",
  research_notes="YC W26; UIUC founder")

c("Panacea", website="https://withpanacea.com", industry="Healthcare", sub_industry="Regulatory AI",
  company_description="AI-native FDA regulatory services and submissions",
  headquarters="San Francisco", founded_year="2026", company_stage="pre-seed", accelerator="Y Combinator P26",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Yaman Ziadeh (Founder & CTO) studied at UIUC; ex-Bloomberg",
  relevant_technologies="regulatory AI; document automation; FDA submissions", relevant_products="FDA regulatory platform",
  technical_fit_score="65", project_relevance_score="60", relevant_project="document pipelines",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_cto",
  priority_tier="Tier 3", overall_score="66", source_ids="SRC-003",
  research_notes="YC P26; UIUC founder & CTO ex-Bloomberg")

c("Avea Robotics", website="https://www.avearobotics.com", industry="Robotics", sub_industry="Industrial AI",
  company_description="Human-in-the-loop robot systems for industrial tasks",
  headquarters="San Francisco", founded_year="2026", company_stage="pre-seed", accelerator="Y Combinator P26",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Vikram Vadrevu studied at UIUC",
  relevant_technologies="robotics; teleoperation; CV", relevant_products="industrial robot systems",
  technical_fit_score="55", project_relevance_score="50", relevant_project="AstraSign CV",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="58", source_ids="SRC-003",
  research_notes="YC P26; UIUC founder")

c("Mbodi AI", website="https://www.mbodi.ai", industry="Robotics", sub_industry="Industrial AI",
  company_description="Industrial robots that learn and operate like humans",
  headquarters="San Francisco", founded_year="2025", company_stage="seed", accelerator="Y Combinator P25",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Xavier Chi studied at UIUC; ex-Google",
  relevant_technologies="robot learning; imitation learning; CV", relevant_products="industrial robots",
  technical_fit_score="55", project_relevance_score="50", relevant_project="AstraSign CV",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="58", source_ids="SRC-003",
  research_notes="YC P25; UIUC founder ex-Google")

c("Kaigo Health", website="https://www.kaigohealth.ai", industry="Healthcare", sub_industry="AI care",
  company_description="AI outpatient care management for older adults; care agents handle outreach and monitoring",
  headquarters="San Francisco", founded_year="2025", company_stage="seed", accelerator="Y Combinator F25",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Kazuki Shin (M.S. CE) and Peter Chien (B.S. ME) are UIUC alumni",
  relevant_technologies="healthcare AI agents; remote monitoring", relevant_products="AI care management",
  technical_fit_score="65", project_relevance_score="60", relevant_project="agent workflows",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="64", source_ids="SRC-003;SRC-004",
  research_notes="YC F25; UIUC alumni founders per Landuyt article")

c("Nori", website="https://nori.ai", industry="Healthcare", sub_industry="Consumer health",
  company_description="Personal health agent aggregating wearables, nutrition, labs into daily plans (Nori 2.0)",
  headquarters="New York", founded_year="2025", company_stage="seed", accelerator="Y Combinator F25",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Harish Agarwal (B.S. Physics UIUC; UC Berkeley MS Physics; ex-Octopart YC W07, Chartable acquired by Spotify) is UIUC alumnus",
  relevant_technologies="health data aggregation; LLM coaching", relevant_products="Nori health agent",
  technical_fit_score="60", project_relevance_score="55", relevant_project="AI learning platform",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="62", source_ids="SRC-004;SRC-011",
  research_notes="YC F25; ~11 employees; co-founders Harish Agarwal and Dave Zohrob; Nori 2.0 personal health agent launched 2026")

c("Sava Trust Company", website="https://savatrustcompany.com", industry="Fintech", sub_industry="Trust admin",
  company_description="Chartered Nevada trust company ('agentic trust company') modernizing trust administration with AI agents",
  headquarters="New York", founded_year="2025", company_stage="seed", funding_amount="$10M",
  latest_funding_round="seed", latest_funding_year="2026", investors="Gradient Ventures; Y Combinator; SV Angel",
  accelerator="Y Combinator F25",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Nimit Maru (UIUC alumnus per Landuyt article) is UIUC alumnus",
  relevant_technologies="agentic document workflows; compliance; back-office automation", relevant_products="trust administration platform",
  technical_fit_score="65", project_relevance_score="60", relevant_project="document pipelines",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="66", source_ids="SRC-004;SRC-011",
  research_notes="YC F25; $10M led by Gradient Ventures per CEO post; founders@savahq.com published on YC page; co-founder Rush Sadiwala COO")

c("Flick", website="", industry="Media", sub_industry="AI video",
  company_description="End-to-end AI filmmaking software for creators producing short films",
  headquarters="San Francisco", founded_year="2025", company_stage="seed", accelerator="Y Combinator F25",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Ray Wang (CS alumnus) is UIUC alumnus",
  relevant_technologies="generative video; creator tools", relevant_products="AI film production",
  technical_fit_score="60", project_relevance_score="55", relevant_project="AstraSign multimodal",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="60", source_ids="SRC-004",
  research_notes="YC F25 per Landuyt article; website unverified")

c("Multifactor", website="", industry="Security", sub_industry="Auth infra",
  company_description="Unified vault for passwords, passkeys and 2FA; lets users securely share accounts with AI agents",
  headquarters="San Francisco", founded_year="2025", company_stage="seed", funding_amount="$15M seed",
  latest_funding_round="seed", latest_funding_year="2025", investors="Nexus Venture Partners",
  accelerator="Y Combinator F25",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Vivek Nair (UIUC alumnus; UC Berkeley CS PhD; ex-CIA/DOD cyber technical lead) is UIUC alumnus",
  relevant_technologies="auth; passkeys; agent permissions", relevant_products="credential vault for agents",
  technical_fit_score="85", project_relevance_score="80", relevant_project="Meter reservation/auth design",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 1", overall_score="84", source_ids="SRC-004;SRC-011",
  research_notes="YC F25; $15.1M seed led by Nexus confirmed; acquired Keypo 2026; trustless auth for humans and AI agents; ~6 employees")

c("Helonic", website="https://helonic.com", industry="Construction", sub_industry="AI coordination",
  company_description="AI construction drawing analysis: detects clashes and inconsistencies across disciplines, generates draft RFIs (formerly Articulate)",
  headquarters="Chicago", founded_year="2025", company_stage="seed", accelerator="Y Combinator F25",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Milind Sagaram (UIUC B.S., Michigan M.E.; ex-SpaceX/Northrop/BMW) is UIUC alumnus",
  relevant_technologies="construction AI; document analysis; workflow automation", relevant_products="drawing clash detection platform",
  technical_fit_score="65", project_relevance_score="60", relevant_project="document pipelines",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="66", source_ids="SRC-004;SRC-011",
  research_notes="YC F25; renamed Articulate to Helonic; founders@helonic.com published on YC page; demo: 193 pages flagged 444 issues")

c("Clad Labs", website="https://cladlabs.ai", industry="Software", sub_industry="AI devtools",
  company_description="Chad IDE: AI coding editor integrating agentic coding workflows, gaming and entertainment into the IDE loop",
  headquarters="San Francisco", founded_year="2025", company_stage="seed", accelerator="Y Combinator F25",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Kevin Le (M.S. CS, B.S. CE) is UIUC alumnus; ex-Meta",
  relevant_technologies="AI IDE; coding agents; developer tools", relevant_products="Chad IDE",
  technical_fit_score="90", project_relevance_score="90", relevant_project="Mnemostack",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 1", overall_score="88", source_ids="SRC-003;SRC-004",
  research_notes="YC F25; UIUC founder ex-Meta; direct adjacency to Mnemostack code-retrieval work")

c("Mesh", website="https://mesh.ai", industry="Software", sub_industry="Work management",
  company_description="Performance management platform that fits the way teams work",
  headquarters="San Francisco", founded_year="2020", company_stage="growth", accelerator="Y Combinator S20",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Saurabh Nangia studied at UIUC; ex-Amazon",
  relevant_technologies="collaboration; performance management", relevant_products="SaaS platform",
  technical_fit_score="55", project_relevance_score="50", relevant_project="full-stack SaaS",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="56", source_ids="SRC-003",
  research_notes="YC S20; UIUC founder ex-Amazon")

c("Kamion", website="https://www.kamion.co", industry="Logistics", sub_industry="Freight marketplace",
  company_description="Uber for trucks in Turkey; digital freight brokerage",
  headquarters="Istanbul", founded_year="2022", company_stage="growth", accelerator="Y Combinator S22",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Berkay Adlim studied at UIUC",
  relevant_technologies="freight marketplace; logistics tech", relevant_products="freight platform",
  technical_fit_score="55", project_relevance_score="50", relevant_project="data pipelines",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="56", source_ids="SRC-003",
  research_notes="YC S22; UIUC founder")

c("Loop Health", website="https://www.loophealth.com", industry="Healthcare", sub_industry="Insurtech",
  company_description="Technology-first health insurance for employees in India",
  headquarters="Bangalore", founded_year="2020", company_stage="growth", accelerator="Y Combinator W20",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Ryan Singh studied at UIUC",
  relevant_technologies="health insurance; insurtech platform", relevant_products="health benefits platform",
  technical_fit_score="55", project_relevance_score="50", relevant_project="backend SaaS",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="56", source_ids="SRC-003",
  research_notes="YC W20; UIUC founder")

c("Vena Vitals", website="https://venavitals.com", industry="Healthcare", sub_industry="Wearables",
  company_description="Small wearable sticker that monitors blood pressure continuously",
  headquarters="San Francisco", founded_year="2020", company_stage="seed", accelerator="Y Combinator S20",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Josh Kim (UIUC) and Ray Liu (ex-Siemens) are UIUC-affiliated founders",
  relevant_technologies="wearable sensors; health monitoring", relevant_products="continuous BP wearable",
  technical_fit_score="45", project_relevance_score="45", relevant_project="AstraSign CV",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 4", overall_score="48", source_ids="SRC-003",
  research_notes="YC S20; UIUC founders")

c("Quicket Solutions", website="", industry="Government", sub_industry="SaaS",
  company_description="Cloud-based applications for local government data capture and management",
  headquarters="Chicago", founded_year="2013", company_stage="small business",
  accelerator="EnterpriseWorks 2015-2018",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Co-founders Christiaan Burner and Akshay Singh are UIUC graduates",
  relevant_technologies="govtech SaaS; data management", relevant_products="government data platform",
  technical_fit_score="55", project_relevance_score="55", relevant_project="Mega Service Solutions pipelines",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="58", source_ids="SRC-005",
  research_notes="EnterpriseWorks graduate per UIUC Research Park; website needs verification")

# inactive / acquired UIUC-YC companies (kept for coverage)
for nm, site, desc, batch, acc, note in [
 ("Nestybox","https://www.nestybox.com","Enables Linux containers to act as super fast efficient VMs","S20","Y Combinator S20","YC S20; acquired by Docker; UIUC founder Rodny Molina"),
 ("FutureAdvisor","http://futureadvisor.com","Online financial management service","S10","Y Combinator S10","YC S10; acquired by BlackRock; UIUC founder Bo Lu"),
 ("FirstIgnite","https://firstignite.com","AI-powered business development for scientific organizations","S21","Y Combinator S21","YC S21; acquired; UIUC founder Cody Pawlowski"),
 ("TaxProper","https://taxproper.com","Property tax software for institutional real estate investors","S19","Y Combinator S19","YC S19; acquired by Opendoor 2022; UIUC founder Thomas Dowling (now FullSeam CEO)"),
 ("Glimmer","https://www.withglimmer.com","AI search for massive PDFs","W24","Y Combinator W24","YC W24; appears inactive; UIUC founders Arman Rafati and Praneeth Guduguntla"),
 ("Revery AI","https://revery.ai","TikTok for fashion designers","S21","Y Combinator S21","YC S21; appears inactive; UIUC founders Kedan Li and Min Jin Chong"),
 ("Mezli","https://www.mezli.com","Autonomous restaurants","W21","Y Combinator W21","YC W21; appears inactive; UIUC founder Alex Gruebele"),
 ("RedCarpetUp","http://redcarpetup.com","Credit cards for Indians that banks cannot see","S15","Y Combinator S15","YC S15; likely inactive; UIUC founder Kartik Venkataraman"),
]:
    c(nm, website=site, industry="Software", company_description=desc,
      accelerator=acc, uiuc_connection="founder_alumnus",
      uiuc_connection_details="UIUC alumnus founder(s) per SearchAnyone directory",
      internship_potential="low", internship_status="monitor_future_opening",
      company_status="acquired" if "acquired" in note.lower() or "Docker" in note or "BlackRock" in note or "Opendoor" in note else "inactive",
      recommended_outreach_strategy="low_priority", priority_tier="Tier 4", overall_score="30",
      source_ids="SRC-003", research_notes=note)

c("FullSeam", website="https://fullseam.com", industry="Software", sub_industry="AI agents/accounting",
  company_description="AI agents for corporate accounting teams: AP, AR, reconciliation automation",
  headquarters="San Francisco", founded_year="2026", company_stage="seed", accelerator="Y Combinator W26",
  uiuc_connection="founder_alumnus", uiuc_connection_details="Thomas Dowling has BA from UIUC and MSc from Oxford (Rhodes Scholar); previously co-founded TaxProper (acquired by Opendoor)",
  relevant_technologies="AI agents; accounting automation; LLM workflows", relevant_products="accounting agents platform",
  technical_fit_score="75", project_relevance_score="70", relevant_project="agent workflows; document pipelines",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 2", overall_score="74", source_ids="SRC-009",
  research_notes="YC W26; UIUC alumnus founder; small team (high founder accessibility)")

# ---------- AI eval / observability / infra (SRC-006, SRC-007) ----------
EVAL = "Software"
evals = [
 ("Galileo","https://galileo.ai","AI evals","AI evaluation, observability, and guardrails platform for GenAI apps and agents; now part of Cisco","San Francisco","2021","growth","$68M raised","Series B","2024","Battery Ventures; Scale Ventures; Databricks Ventures","","Vikram Chatterji CEO (ex-Google AI); Atindriyo Sanyal CPO; Yash Sheth CTO","LLM evals; observability; guardrails","evaluation platform","95","95","GroundWorks","https://galileo.ai/careers","acquired","contact_engineering_leader; apply via Cisco careers","Tier 1","90","SRC-006","AI eval leader; acquired by Cisco per founder LinkedIn"),
 ("Braintrust","https://www.braintrust.dev","AI evals","End-to-end platform for building AI apps: tracing, evals, and production observability","San Francisco","2023","growth","$121M raised","Series A","2025","Elad Gil; others","","Ankur Goyal founder/CEO (ex-Impira/Figma, ex-SingleStore)","LLM evals; observability; prompt management","evals platform","95","90","GroundWorks","","operating","contact_founder","Tier 1","90","SRC-006","AI eval leader ~$36M ARR per industry reporting"),
 ("Patronus AI","https://www.patronus.ai","AI evals","Behavioral research lab for AI: evals, simulation environments, and digital world models for agents","San Francisco","2023","growth","$70M raised","Series B","2026","Greenfield Partners; Lightspeed; Notable Capital; Datadog; Samsung","","Anand Kannappan CEO; Rebecca Qian CTO","agent evals; simulation; world models","evals and simulation platform","95","95","GroundWorks","","operating","contact_founder","Tier 1","92","SRC-006","Closest analog to GroundWorks; $50M Series B June 2026; ~63 employees"),
 ("Arize AI","https://arize.com","ML/LLM observability","AI observability, evaluation, and guardrails; creators of Phoenix open-source eval framework","Berkeley","2020","growth","$70M+ raised","Series B","2023","Battery Ventures; others","","Jason Lopatecki CEO; Aparna Dhinakaran CPO","LLM observability; evals; guardrails","Phoenix and AX platform","85","85","GroundWorks","","operating","contact_founder","Tier 1","84","SRC-006","Established AI observability player"),
 ("Raindrop","https://www.raindrop.ai","Agent monitoring","Monitoring and observability for AI agents; Simulations replay production traffic against agent changes","San Francisco","2023","seed/Series A","$50M raised","Series A","2026","CRV; Lightspeed; Y Combinator","","Zubin Koticha CEO; Ben Hylak CTO; Alexis Gauba","agent monitoring; anomaly detection; simulations","agent reliability platform","95","90","GroundWorks","","operating","contact_founder","Tier 1","90","SRC-006","Series A Sep 2026; 17 employees; agent failure detection matches GroundWorks"),
 ("Confident AI","https://confident-ai.com","LLM evals","AI quality platform: evals, monitoring, red teaming for LLM apps and agents; makers of DeepEval","San Francisco","2023","seed","$2.2M raised","seed","2025","Y Combinator W25; Flex Capital; January Capital","Y Combinator W25","Jeffrey Ip CEO (DeepEval creator); Kritin Vongthongsri CTO","LLM evals; DeepEval; CI/CD evals","evaluation platform","90","90","GroundWorks","","operating","contact_founder","Tier 1","86","SRC-003;SRC-006","YC W25; DeepEval leading OSS LLM eval framework"),
 ("Langfuse","https://langfuse.com","LLM observability","Open-source LLM engineering platform: tracing, evals, prompt management, metrics","Berlin/Remote","2023","growth","","acquired","2026","ClickHouse","Y Combinator W23","Marc Klingen CEO; Max Deichmann CTO; Clemens Rawert","LLM tracing; evals; prompt management","open-source LLM platform","85","85","GroundWorks","","acquired","monitor; product team now inside ClickHouse","Tier 2","72","SRC-006","Acquired by ClickHouse Jan 2026"),
 ("OpenRouter","https://openrouter.ai","LLM infrastructure","First and largest LLM router/marketplace: one API for 500+ models across 80+ providers","New York","2023","growth","$153M raised","Series B","2026","a16z; others","","Alex Atallah CEO (ex-OpenSea); Louis Vichy CTO (Plasmo); Chris Clark COO","LLM routing; model marketplace; API aggregation","LLM gateway platform","90","85","Meter dual-protocol routing","","acquired","apply via Stripe; merger closed Nov 2026","Tier 1","82","SRC-006","Acquired by/merged with Stripe Nov 2026 per LinkedIn"),
 ("LiteLLM (Berri AI)","https://www.litellm.ai","LLM infrastructure","Open-source AI gateway: one OpenAI-compatible API to 140+ providers with cost tracking and guardrails","San Francisco","2023","seed","$1.6M+ raised","seed","2023","Y Combinator W23; Gravity Fund; Pioneer Fund","Y Combinator W23","Krrish Dholakia CEO; Ishaan Jaffer CTO","LLM gateway; proxy; cost tracking","AI gateway and SDK","95","90","Meter","","operating","contact_founder","Tier 1","86","SRC-003;SRC-006","YC W23; 60k+ GitHub stars; direct analog to Meter proxy"),
 ("Factory","https://factory.ai","Software","AI coding agents","Agent-native software development: Droids for enterprise engineering teams","San Francisco","2023","growth","$220M raised","growth round","2026","Blackstone; Khosla; Sequoia; Insight","","Matan Grinberg CEO; Eno Reyes CTO","coding agents; enterprise devtools","agentic SDLC platform","85","85","Mnemostack","","operating","contact_founder","Tier 1","82","SRC-006","$200M raise Sep 2026 at $5B valuation per Reuters"),
 ("Cognition","https://cognition.ai","Software","AI coding agents","Maker of Devin autonomous AI software engineer and Devin Desktop (formerly Windsurf)","San Francisco","2023","late stage","$1.6B+ raised","Series D","2025","Founders Fund; others","","Scott Wu CEO; Steven Hao; Walden Yan","autonomous coding agents; AI SWE","Devin platform","85","85","Mnemostack","","operating","apply_via_careers","Tier 2","80","SRC-006","Reported valuations vary ($26B-$48B); formal hiring mainly"),
 ("Anysphere (Cursor)","https://cursor.com","Software","AI devtools","AI-first code editor Cursor with agentic coding, Bugbot review; acquired by SpaceX Aug 2026","San Francisco","2022","late stage","","acquisition","2026","Thrive; others","","Michael Truell CEO; Sualeh Asif; Arvid Lunnemark; Aman Sanger","AI IDE; coding agents; code review","Cursor editor","90","85","Mnemostack","","acquired","SpaceX subsidiary; formal hiring only","Tier 2","74","SRC-006","Acquired by SpaceX Aug 14 2026; ~$9B valuation"),
 ("Poolside","https://poolside.ai","Software","AI coding models","AI coding models and agents for enterprise software development","San Francisco/Paris","2023","growth","$626M raised","Series B","2025","BCG; others","","Jason Warner (ex-GitHub CTO); Eiso Kant","code LLMs; coding agents","model and agent platform","80","80","Mnemostack","","operating","contact_founder","Tier 2","78","SRC-006","Enterprise coding models"),
 ("Magic","https://magic.dev","Software","AI coding agents","Frontier coding models and agents (LTM) for software engineering","San Francisco","2022","growth","$465M raised","Series C","2025","Eric Schmidt others","","Eric Steinberger CEO; Sebastian De Ro CTO","code generation models; agents","coding model API","80","80","Mnemostack","","operating","contact_founder","Tier 2","78","SRC-006","$1.5B valuation reported"),
 ("Augment Code","https://www.augmentcode.com","Software","AI devtools","AI coding assistant for large enterprise codebases; Context Engine; Cosmos agents; now part of Harness","Palo Alto","2022","growth","$252M raised","Series B","2025","Sutter Hill; others","","Igor Ostrovsky (departed Oct 2026); Matt McClernan CEO; Guy Gur-Ari","codebase context; AI coding assistant","enterprise coding assistant","85","80","Mnemostack","","acquired","monitor_future_opening; apply via Harness careers","Tier 2","74","SRC-006;SRC-011","Context engine parallels Mnemostack retrieval; acquired by Harness 2026; CEO is Matt McClernan"),
 ("Sourcegraph","https://sourcegraph.com","Software","Code intelligence","Code search platform; Amp agentic coding product","San Francisco","2013","growth","$245M raised","Series D","2021","Sequoia; others","","Quinn Slack CEO; Beyang Liu departed Jul 2026 to Amp","code search; code intelligence; AI agents","Amp and search platform","80","80","Mnemostack","","operating","contact_founder","Tier 2","76","SRC-006;SRC-011","Code intelligence pioneer; Amp is the agentic product; Beyang Liu now MTS at Amp"),
 ("Tessl","https://tessl.io","Software","Spec-driven devtools","Spec-centric software development platform; AI-native specs for code","London","2024","seed","$125M raised","seed","2025","Sequoia; others","","Guy Podjarny CEO (Snyk founder)","spec-driven development; AI tooling","spec platform","75","75","Mnemostack","","operating","contact_founder","Tier 2","74","SRC-006","$750M valuation reported"),
 ("LangChain","https://www.langchain.com","Software","LLM frameworks","LangChain framework and LangSmith platform for building and observing LLM apps and agents","San Francisco","2022","growth","$300M raised","growth round","2026","Sequoia; others","","Harrison Chase CEO","LLM frameworks; agent orchestration; observability","LangSmith platform","85","80","GroundWorks","","operating","contact_founder","Tier 1","82","SRC-006;SRC-011","$300M at $3B valuation Nov 2026; LangSmith default observability"),
 ("Fireworks AI","https://fireworks.ai","Software","Inference cloud","Platform for training and serving custom/open models; specialized intelligence","San Mateo","2022","late stage","$1.5B raised","Series D","2026","Atreides; Index; TCV; Lightspeed; NVIDIA","","Lin Qiao CEO; researchers incl. UIUC prof Chris Re","model serving; fine-tuning; inference","Fireworks platform","80","80","Alpha Engine pipelines","","operating","apply_via_careers","Tier 2","76","SRC-006","$17.5B valuation Jul 2026; Chris Re UIUC affiliation noted"),
 ("Baseten","https://www.baseten.co","Software","Inference infra","Inference infrastructure to run AI models in production at scale","San Francisco","2019","late stage","$1.5B raised","Series F","2026","Altimeter; Conviction; Spark; Sands; Wellington","","Tuhin Srivastava CEO; Amir Haghighat; Phil Howes; Pankaj Gupta","model inference; deployment","model serving platform","75","75","Alpha Engine infra","","operating","apply_via_careers","Tier 2","74","SRC-006","$13B valuation Jun 2026"),
 ("DeepInfra","https://deepinfra.com","Software","Inference cloud","Inference cloud for open-source models: OpenAI-compatible APIs, owned GPU infrastructure","Palo Alto","2022","growth","$153.6M raised","growth","2026","500 Global; Georges Harik; Felicis; NVIDIA","","Nikola Borisov CEO; Georgios Papoutsis; Yessenzhar Kanapin","inference APIs; GPU infra","DeepInfra platform","75","75","Alpha Engine infra","","operating","contact_founder","Tier 2","74","SRC-006;SRC-011","$153.6M total; 190+ models; 4T+ tokens/week; ex-imo messenger infra team"),
 ("Traceloop","https://www.traceloop.com","Software","LLM observability","OpenLLMetry and Traceloop Hub: open telemetry for LLM apps and agents; now part of ServiceNow AI Control Tower","San Francisco","","seed","$10.8M raised","acquisition","2026","Y Combinator; Ibex; Sorenson","Y Combinator","Nir Gazit (now Dir PM at ServiceNow); Gal Kleinman CTO","LLM tracing; OpenTelemetry","observability platform","80","80","GroundWorks","","acquired","monitor; product inside ServiceNow","Tier 2","70","SRC-007;SRC-011","Acquired by ServiceNow Mar 2026; OpenLLMetry became the OTel standard for LLM tracing"),
 ("Promptfoo","https://www.promptfoo.dev","Software","LLM evals","Open-source LLM eval/red-team tool; 350k+ OSS users, ~half the Fortune 100; now part of OpenAI","San Francisco","2023","growth","$23.4M raised","acquisition","2026","Y Combinator; a16z; Insight Partners","Y Combinator","Ian Webster (now OpenAI cyber); Michael D'Angelo CTO","LLM evals; red teaming; CI evals","promptfoo framework","85","85","GroundWorks","","acquired","monitor; Ian Webster joined OpenAI cyber","Tier 2","72","SRC-007;SRC-011","Acquired by OpenAI Mar 2026; remains open source"),
 ("Cleanlab","https://cleanlab.ai","Software","Data-centric AI","Data-centric AI platform: find and fix label errors and data issues for ML","Somerville MA","2017","growth","$30M raised","Series A","2022","others","","MIT spinout; founder details unverified this batch","data quality; label errors; ML reliability","data platform","75","75","GroundWorks measurement rigor","","operating","contact_founder","Tier 2","72","SRC-007","MIT spinout; data-quality for ML"),
 ("Comet (Opik)","https://www.comet.com","Software","ML/LLM observability","Comet ML platform; Opik open-source LLM evaluation and tracing (150k+ users)","New York","2017","growth","$63M raised","Series B","2023","Scale Venture Partners; others","","Gideon Mendels CEO (publishes gideon.mendels@comet.ml); Irfan Alibegovic","ML/LLM observability; evals","Opik platform","80","80","GroundWorks","","operating","contact_founder","Tier 2","78","SRC-007;SRC-011","Opik major OSS eval/tracing tool; agent observability focus"),
 ("Maxim AI (Bifrost)","https://www.getmaxim.ai","Software","LLM evals","GenAI eval/observability platform; Bifrost open-source AI gateway for LLMs/MCPs/agents (H3 Labs Inc.)","San Francisco","2023","seed","$3M raised","seed","2023","Elevation Capital; angels (Postman, Chargebee founders)","Y Combinator","Vaibhavi Gangwar CEO (ex-Google PM); Akshay Deo CTO","LLM evals; AI gateway; governance","evaluation platform + Bifrost gateway","82","82","GroundWorks","","operating","contact_founder","Tier 2","78","SRC-007;SRC-011","Rebranded toward Bifrost gateway; SOC2/ISO27001; Fortune 500 deployments"),
 ("HoneyHive","https://www.honeyhive.ai","Software","LLM observability","Agent observability and evaluation platform; Fortune 500 deployments; joining Elastic","New York","2022","seed","$9.3M raised","acquisition","2026","Insight Partners","","Mohak Sharma CEO; Dhruv Singh CTO","agent observability; evals; LLMOps","evaluation platform","80","80","GroundWorks","","acquired","monitor; product joining Elastic","Tier 2","70","SRC-007;SRC-011","Acquisition by Elastic announced Nov 2026"),
 ("Future AGI","https://www.futureagi.com","Software","LLM evals","Agent engineering platform: simulations, testing at scale, synthetic data for self-improving agents","San Francisco","2024","pre-seed","$1.6M raised","pre-seed","2024","others","","Nikhil Pareek CEO; Charu Gupta co-founder","LLM evals; simulations; synthetic data","evaluation platform","80","80","GroundWorks","","operating","contact_founder","Tier 2","76","SRC-007;SRC-011","Open-source agent platform; multimodal eval focus per Forbes"),
 ("Athina AI","https://www.athina.ai","Software","LLM evals","LLM eval/observability platform (athina-evals OSS); founders departed Jan 2026 to build Gooseworks","San Francisco","2022","seed","$4.1M raised","seed","2023","others","Y Combinator W23","Shiv Sakhuja and Himanshu Bamoria (now Gooseworks YC W23)","LLM evals; monitoring","evaluation platform","70","70","GroundWorks","","inactive","monitor","Tier 3","55","SRC-007;SRC-011","Founders left to found Gooseworks (GTM agents); treat as inactive"),
 ("LangWatch","https://www.langwatch.ai","Software","LLM evals","Agent testing platform: Scenario OSS agent simulations, evals, governance; enterprise customers (Deloitte, Danske Bank)","Amsterdam","2023","seed","","","","Antler; others","","Manouk Draisma CEO; Rogerio Chaves CTO","agent testing; simulations; LLMOps","evaluation platform","78","80","GroundWorks","","operating","contact_founder","Tier 2","76","SRC-007;SRC-011","Whole platform open-sourced May 2026; agent simulation niche"),
 ("Openlayer","https://www.openlayer.com","Software","ML/LLM monitoring","AI governance platform: test, monitor, govern every model/agent; 100+ automated tests, guardrails","San Francisco","2021","growth","$19.5M raised","growth","2025","First Round; others","Y Combinator S21","Gabriel Bayomi CEO (ex-Apple Siri); Vikas Nair; Rishab Ramanathan CTO","AI governance; evals; observability","governance platform","78","80","GroundWorks","","operating","contact_founder","Tier 2","78","SRC-007;SRC-011","Founded by ex-Apple Siri/Vision Pro team; regulated-enterprise focus"),
 ("Martian","https://withmartian.com","Software","LLM routing","Model router and LLM cost/latency optimization; AI interpretability research lab (ex-DeepMind/Anthropic/Meta researchers)","San Francisco","2022","seed","$9M raised","seed","2023","others","","Etan Ginsberg co-CEO; Shriyash Upadhyay co-CEO","LLM routing; interpretability; model optimization","routing layer","82","78","Meter cost governance","","operating","contact_founder","Tier 2","78","SRC-007;SRC-011","Ex-big-lab interpretability researchers; router product"),
 ("Unify","https://www.unify.ai","Software","LLM routing","Continual learning for AI agents: trains the model driving your agent; originated as dynamic LLM router (YC W23)","London","2023","seed","$8M raised","seed","2024","others","Y Combinator W23","Daniel Lenton CEO; Haris Mahmood founding AI engineer","LLM routing; continual learning; model optimization","routing platform","80","78","Meter","","operating","contact_founder","Tier 2","76","SRC-007;SRC-011","$8M raised May 2024; pivoted from router to continual learning; publishes Continual-ARC research"),
]
for t in evals:
    t = list(t)
    if len(t) == 26:  # has explicit industry field at idx 2 (always "Software")
        t = t[:2] + t[3:]
    (nm,site,subind,desc,hq,fy,stage,famt,round,fyr,inv,acc,team,tech,prod,fit,pscore,proj,careers,cstat,strat,tier,score,src,note) = t
    c(nm, website=site, industry=EVAL, sub_industry=subind, company_description=desc,
      headquarters=hq, founded_year=fy, company_stage=stage, funding_amount=famt,
      latest_funding_round=round, latest_funding_year=fyr, investors=inv, accelerator=acc,
      uiuc_connection="partial" if "Chris Re" in team else "not_uiuc",
      uiuc_connection_details=("UIUC professor Chris Re among research collaborators" if "Chris Re" in team else team),
      relevant_technologies=tech, relevant_products=prod,
      technical_fit_score=fit, project_relevance_score=pscore, relevant_project=proj,
      internship_potential="speculative", internship_status="speculative_outreach",
      careers_page=careers, company_status=cstat, recommended_outreach_strategy=strat,
      priority_tier=tier, overall_score=score, source_ids=src, research_notes=note)

# ---------- UIUC Research Park / OTM (SRC-005) ----------
c("Lanward", website="", industry="Construction", sub_industry="Site screening",
  company_description="AI platform screening substation capacity for developers in 48 hours",
  headquarters="Champaign IL", founded_year="2025", company_stage="small",
  accelerator="Research Park", uiuc_connection="not_uiuc",
  uiuc_connection_details="UIUC Research Park tenant; founders students/recent grads",
  relevant_technologies="site screening; infrastructure data", relevant_products="power infrastructure platform",
  technical_fit_score="60", project_relevance_score="55", relevant_project="data pipelines",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="60", source_ids="SRC-005",
  research_notes="UIUC Research Park startup per RP news Aug 2026; website unverified")

c("Hisia Space", website="", industry="Climate", sub_industry="Climate intelligence",
  company_description="AI-powered climate intelligence platform: satellite+IoT data infrastructure for resilience",
  headquarters="Champaign IL", founded_year="2025", company_stage="small",
  accelerator="Research Park", uiuc_connection="not_uiuc",
  uiuc_connection_details="UIUC Research Park tenant",
  relevant_technologies="climate data; AI analytics", relevant_products="climate intelligence platform",
  technical_fit_score="60", project_relevance_score="55", relevant_project="Alpha Engine data pipelines",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="60", source_ids="SRC-005",
  research_notes="UIUC Research Park startup; contact aganze@illinois.edu published on RP page; website unverified")

c("Archean Sciences", website="https://archean.bio", industry="Biotech", sub_industry="Alternative computing",
  company_description="Biocomputing company enabling faster predictive drug testing via biological computation",
  headquarters="Champaign IL", founded_year="2025", company_stage="small",
  accelerator="Research Park", uiuc_connection="not_uiuc",
  uiuc_connection_details="UIUC Research Park tenant at 60 Hazelwood Dr",
  relevant_technologies="biocomputing; drug testing", relevant_products="biological computing",
  technical_fit_score="50", project_relevance_score="50", relevant_project="Alpha Engine pipelines",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="52", source_ids="SRC-005",
  research_notes="UIUC Research Park tenant; contact austin@archean.bio published on RP page")

c("HexaF Innovations", website="https://hexaf.io", industry="Space", sub_industry="Aerospace AI",
  company_description="Resilion: physics-integrated AI platform turning space-environment data into decisions",
  headquarters="Champaign IL", founded_year="2025", company_stage="small",
  accelerator="Research Park", uiuc_connection="not_uiuc",
  uiuc_connection_details="UIUC Research Park tenant",
  relevant_technologies="space situational awareness; AI", relevant_products="space data platform",
  technical_fit_score="55", project_relevance_score="55", relevant_project="data pipelines",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="56", source_ids="SRC-005",
  research_notes="UIUC Research Park tenant; contact frazbashir@hexaf.io published")

c("Globi Social", website="", industry="Social", sub_industry="Consumer app",
  company_description="Social application (details TBD); UIUC Research Park tenant",
  headquarters="Champaign IL", founded_year="2025", company_stage="small",
  accelerator="Research Park", uiuc_connection="not_uiuc",
  uiuc_connection_details="UIUC Research Park tenant",
  relevant_technologies="consumer app", relevant_products="TBD",
  technical_fit_score="50", project_relevance_score="50", relevant_project="ScrollEat mobile",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="50", source_ids="SRC-005",
  research_notes="UIUC Research Park tenant; early stage; details sparse")

c("EarthSense", website="https://earthsense.co", industry="AgTech", sub_industry="AI+robotics",
  company_description="AI and robotics for agriculture challenges; UIUC IP-based startup",
  headquarters="Champaign IL", founded_year="2010s", company_stage="growth",
  accelerator="UIUC OTM", uiuc_connection="not_uiuc",
  uiuc_connection_details="Launched from UIUC IP via Office of Technology Management",
  relevant_technologies="agricultural AI; robotics", relevant_products="precision ag platform",
  technical_fit_score="55", project_relevance_score="50", relevant_project="data pipelines",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="56", source_ids="SRC-005",
  research_notes="UIUC OTM startup; established company")

c("IntelinAir", website="https://www.intelinair.com", industry="AgTech", sub_industry="Ag analytics",
  company_description="Automated crop intelligence from aerial imagery and sensors",
  headquarters="Champaign IL", founded_year="2014", company_stage="growth",
  accelerator="UIUC OTM", uiuc_connection="not_uiuc",
  uiuc_connection_details="UIUC IP-based startup",
  relevant_technologies="aerial analytics; agtech", relevant_products="crop intelligence",
  technical_fit_score="60", project_relevance_score="55", relevant_project="Alpha Engine data pipelines",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="60", source_ids="SRC-005",
  research_notes="UIUC OTM startup; historically raised Series B")

c("Habiterre", website="https://habiterre.com", industry="AgTech", sub_industry="Ag analytics",
  company_description="Environmental and productivity insights for agriculture from satellite data",
  headquarters="Champaign IL", founded_year="2014", company_stage="small",
  accelerator="UIUC OTM", uiuc_connection="not_uiuc",
  uiuc_connection_details="UIUC IP-based startup",
  relevant_technologies="satellite ag analytics", relevant_products="ag analytics platform",
  technical_fit_score="55", project_relevance_score="55", relevant_project="Alpha Engine pipelines",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="56", source_ids="SRC-005",
  research_notes="UIUC OTM startup")

c("Epicore Biosystems", website="https://epicorebiosystems.com", industry="Healthcare", sub_industry="Wearables",
  company_description="Biowearable sweat-sensing for hydration, nutrition, stress biomarkers",
  headquarters="Champaign IL", founded_year="2015", company_stage="growth",
  accelerator="UIUC OTM", uiuc_connection="not_uiuc",
  uiuc_connection_details="UIUC IP-based startup",
  relevant_technologies="biowearables; sensor analytics", relevant_products="epicore wearable",
  technical_fit_score="45", project_relevance_score="45", relevant_project="AstraSign CV",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="50", source_ids="SRC-005",
  research_notes="UIUC OTM startup")

c("SpectroClick", website="https://spectroclick.com", industry="AgTech", sub_industry="Hardware+software",
  company_description="Handheld spectrometer tools measuring soil/water composition instantly",
  headquarters="Champaign IL", founded_year="2014", company_stage="small",
  accelerator="UIUC OTM", uiuc_connection="not_uiuc",
  uiuc_connection_details="UIUC IP-based startup",
  relevant_technologies="spectroscopy; field instruments", relevant_products="spectroclick device",
  technical_fit_score="45", project_relevance_score="45", relevant_project="hardware+software",
  internship_potential="speculative", internship_status="speculative_outreach",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="48", source_ids="SRC-005",
  research_notes="UIUC OTM startup")

# ---------- Big tech / growth (SRC-008) — brief rows; tracker holds detail ----------
for _ in [
 ("OpenAI","https://openai.com","AI","Frontier AI research and deployment company","San Francisco","2015","large","LLM APIs; agents; infra","ChatGPT/API platform","70","60","GroundWorks + Meter","72","Big Tech/AI lab; formal recruiting channels"),
 ("Anthropic","https://www.anthropic.com","AI","AI safety company building Claude models and agents","San Francisco","2021","large","LLM APIs; agents; safety","Claude platform","70","60","GroundWorks + Meter","72","Big Tech/AI lab; formal recruiting"),
 ("Perplexity","https://www.perplexity.ai","AI","AI answer engine and assistant with search and agent capabilities","San Francisco","2022","growth","search AI; agents; answer engine","Perplexity platform","70","65","GroundWorks","70","May already be in tracker; merged row"),
 ("Harvey","https://www.harvey.ai","Software","AI platform for legal work: research, drafting, review","San Francisco","2022","growth","legal AI; document analysis; agents","legal AI platform","75","70","document pipelines","74","Legal AI leader"),
 ("Sierra","https://sierra.ai","Software","AI customer service agents platform for enterprises","San Francisco","2023","growth","customer service agents; conversational AI","agent platform","75","70","GroundWorks","74","Agent platform"),
 ("Glean","https://www.glean.com","Software","Workplace AI search and assistant connecting enterprise data","Palo Alto","2019","growth","enterprise search; AI assistant","work AI platform","70","65","RecallRush + search","70","Enterprise search leader"),
 ("Replit","https://replit.com","Software","Browser-based IDE and AI app builder; Agent coding assistant","San Francisco","2016","growth","AI IDE; app builder; agents","Replit platform","75","75","Mnemostack","74","Coding agents relevant; likely in tracker"),
 ("Lovable","https://lovable.dev","Software","AI app builder: describe and ship full-stack web apps","Stockholm","2023","growth","AI app generation; full-stack","generative app builder","70","70","full-stack Next.js","70","Vibe-coding leader; hires internationally"),
 ("Hebbia","https://www.hebbia.ai","Software","Enterprise AI","Matrix: AI platform for complex knowledge work in finance/legal","New York","2020","growth","document AI; enterprise search","Hebbia Matrix","70","65","document pipelines","70","Enterprise doc AI"),
 ("Mercor","https://mercor.com","Software","AI recruiting/data","AI-powered recruiting and data platform connecting experts with AI labs","San Francisco","2023","growth","talent marketplace; data labeling","expert network platform","55","50","data pipelines","62","Likely in tracker"),
 ("Handshake","https://joinhandshake.com","Software","Campus recruiting","Campus recruiting platform connecting students with employers","San Francisco","2014","growth","recruiting platform; career network","Handshake platform","55","50","edtech","60","Likely in tracker"),
 ("Whatnot","https://www.whatnot.com","Consumer","Live shopping","Live video shopping marketplace","San Francisco","2019","growth","live commerce; real-time video","shopping platform","60","55","ScrollEat consumer","64","In tracker (YC W18)"),
 ("Discord","https://discord.com","Consumer","Communication","Voice/chat platform for communities; 200M+ MAU","San Francisco","2015","large","real-time communication; social","Discord platform","55","50","real-time systems","60","May be in tracker"),
 ("Roblox","https://www.roblox.com","Consumer","UGC platform","UGC gaming platform and creator economy","San Mateo","2004","large","game engine; UGC; real-time","Roblox platform","60","55","real-time + mobile","62","In tracker"),
]:
    if len(_) == 14:
        _ = list(_)[:3] + [""] + list(_)[3:]
    nm,site,ind,sub,desc,hq,fy,stage,tech,prod,fit,pscore,proj,score,note = _
    c(nm, website=site, industry=ind, sub_industry=sub, company_description=desc, headquarters=hq,
      founded_year=fy, company_stage=stage, relevant_technologies=tech,
      relevant_products=prod, technical_fit_score=fit, project_relevance_score=pscore,
      relevant_project=proj, internship_potential="verified_listing" if nm in ("Perplexity","Harvey","Sierra","Glean","Replit","Mercor","Handshake","Whatnot","Roblox","Discord","xAI") else "speculative",
      internship_status="open_listings" if nm in ("Perplexity","Harvey","Sierra","Glean","Replit","Mercor","Handshake","Whatnot","Roblox","Discord","xAI") else "speculative_outreach",
      company_status="operating", recommended_outreach_strategy="apply_via_careers",
      priority_tier="Tier 2" if score>="70" else "Tier 3", overall_score=score,
      source_ids="SRC-008", research_notes=note)

# ---------- Batch 2 additions ----------
c("Gooseworks", website="", industry="Software", sub_industry="GTM agents",
  company_description="AI agents for go-to-market teams; founded by ex-Athina AI founders (YC W23)",
  headquarters="San Francisco", founded_year="2026", company_stage="seed", accelerator="Y Combinator W23",
  relevant_technologies="GTM agents; LLM workflows; sales automation",
  relevant_products="GTM agent platform", technical_fit_score="70", project_relevance_score="70",
  relevant_project="AI learning platform agents", internship_potential="speculative",
  internship_status="speculative_outreach", company_status="operating",
  recommended_outreach_strategy="contact_founder", priority_tier="Tier 3", overall_score="62",
  source_ids="SRC-011", research_notes="YC W23; Shiv Sakhuja and Himanshu Bamoria ex-Athina AI (evals background)")

# ---------- Batch 3 additions: devtools / agent infra / data / product / security ----------
def c3(name, **kw):
    kw.setdefault("uiuc_connection","not_uiuc"); kw.setdefault("internship_potential","speculative")
    kw.setdefault("internship_status","speculative_outreach"); kw.setdefault("source_ids","SRC-012")
    kw.setdefault("last_verified","2026-12-02")
    c(name, **kw)

c3("Greptile", website="https://greptile.com", industry="Software", sub_industry="AI code review",
  company_description="AI code review agents with full codebase context; reviews 1%+ of all GitHub PRs daily; 22k+ teams incl. Nvidia, Coinbase, Vanta",
  headquarters="San Francisco", founded_year="2023", company_stage="growth", funding_amount="$50M Series B",
  latest_funding_round="Series B", latest_funding_year="2026",
  relevant_technologies="codebase context retrieval; PR review agents; AI validation",
  relevant_products="Greptile code review agent", technical_fit_score="92", project_relevance_score="88",
  relevant_project="Mnemostack code retrieval; GroundWorks agent evals",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 1", overall_score="90",
  research_notes="YC W24; ~42 employees; $50M Series B Oct 2026; Daksh Gupta CEO; direct adjacency to code-context work")

c3("Graphite", website="https://graphite.com", industry="Software", sub_industry="Code review",
  company_description="AI code review platform for stacked PRs; joined Cursor Dec 2025",
  headquarters="New York", founded_year="2020", company_stage="acquired", funding_amount="$74.2M raised",
  latest_funding_round="acquisition", latest_funding_year="2025",
  relevant_technologies="code review; stacked diffs; AI review",
  relevant_products="Graphite platform", technical_fit_score="75", project_relevance_score="70",
  relevant_project="Mnemostack",
  company_status="acquired", recommended_outreach_strategy="monitor; part of Cursor/SpaceXAI",
  priority_tier="Tier 3", overall_score="60",
  research_notes="Acquired by Cursor Dec 2025; Cursor acquired by SpaceX Aug 2026; monitor only")

c3("Qodo", website="https://www.qodo.ai", industry="Software", sub_industry="Code integrity",
  company_description="Agentic code integrity platform: PR review, testing, quality across SDLC; 15+ agentic workflows",
  headquarters="New York", founded_year="2022", company_stage="growth", funding_amount="$120.6M raised",
  latest_funding_round="growth", latest_funding_year="2025",
  relevant_technologies="multi-agent code review; automated testing; codebase understanding",
  relevant_products="Qodo platform", technical_fit_score="85", project_relevance_score="80",
  relevant_project="GroundWorks evals; Mnemostack",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 2", overall_score="82",
  research_notes="Ex-Codium; Itamar Friedman CEO (Boston/Tel Aviv); 128 employees; enterprise code-integrity focus")

c3("Zed Industries", website="https://zed.dev", industry="Software", sub_industry="Code editor",
  company_description="Open-source multiplayer code editor in Rust with built-in AI agent and OS-level next-edit model",
  headquarters="Remote", founded_year="2021", company_stage="growth",
  relevant_technologies="Rust systems; collaborative editing; local AI models; editor internals",
  relevant_products="Zed editor", technical_fit_score="80", project_relevance_score="72",
  relevant_project="Mnemostack",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 2", overall_score="76",
  research_notes="Nathan Sobo CEO (Atom/Electron creator, ex-GitHub); Max Brunsfeld co-founder; fully OSS")

c3("Temporal Technologies", website="https://temporal.io", industry="Software", sub_industry="Durable execution",
  company_description="Open-source durable execution platform for reliable backend workflows and AI agents; ~570 employees",
  headquarters="Bellevue", founded_year="2019", company_stage="late stage", funding_amount="$754.5M raised",
  latest_funding_round="growth", latest_funding_year="2025",
  relevant_technologies="durable execution; workflow orchestration; distributed systems; agent reliability",
  relevant_products="Temporal platform", technical_fit_score="85", project_relevance_score="78",
  relevant_project="Meter reliability patterns; agent orchestration",
  company_status="operating", recommended_outreach_strategy="apply_via_careers; contact_cto",
  priority_tier="Tier 2", overall_score="80",
  research_notes="Samar Abbas CEO, Maxim Fateev CTO (ex-AWS SQS/SWF, Uber Cadence); customers incl. Stripe, Datadog, Snap")

c3("Inngest", website="https://www.inngest.com", industry="Software", sub_industry="Event-driven workflows",
  company_description="Serverless event-driven durable functions and agent workflow platform; $20M Series A Sep 2026",
  headquarters="San Francisco", founded_year="2021", company_stage="seed", funding_amount="$20M Series A",
  latest_funding_round="Series A", latest_funding_year="2026",
  relevant_technologies="event-driven workflows; durable functions; agent orchestration",
  relevant_products="Inngest platform", technical_fit_score="78", project_relevance_score="75",
  relevant_project="agent orchestration; Meter event flows",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="72",
  research_notes="Tony Holdstock-Brown CEO, Dan Farrelly CTO; open-core; ex-Docker")

c3("LiveKit", website="https://livekit.io", industry="Software", sub_industry="Realtime AI agents",
  company_description="Open-source framework and cloud for building, testing, deploying voice/video AI agents in production; $1B valuation",
  headquarters="San Jose", founded_year="2021", company_stage="late stage", funding_amount="$181M raised",
  latest_funding_round="Series C", latest_funding_year="2026",
  relevant_technologies="WebRTC; voice agents; agent observability; realtime systems",
  relevant_products="LiveKit Agents platform", technical_fit_score="85", project_relevance_score="82",
  relevant_project="GroundWorks agent evals; multi-agent orchestration",
  company_status="operating", recommended_outreach_strategy="contact_founder; apply_via_careers",
  priority_tier="Tier 1", overall_score="84",
  research_notes="Russ d'Sa CEO, David Zhao CTO; $100M Series C at $1B Jan 2026; 178 employees; agent testing/observability built in")

c3("Supabase", website="https://supabase.com", industry="Software", sub_industry="Backend platform",
  company_description="Open-source Firebase alternative: Postgres, auth, realtime, storage, edge functions; acquired Turso Oct 2026",
  headquarters="San Francisco", founded_year="2020", company_stage="late stage", funding_amount="Series F Jun 2026",
  latest_funding_round="Series F", latest_funding_year="2026", accelerator="Y Combinator S20",
  relevant_technologies="Postgres; realtime; auth; edge functions; vector",
  relevant_products="Supabase platform", technical_fit_score="78", project_relevance_score="70",
  relevant_project="adaptive learning platform (Supabase backend); document pipelines",
  company_status="operating", recommended_outreach_strategy="apply_via_careers",
  priority_tier="Tier 2", overall_score="74",
  research_notes="Paul Copplestone CEO; ~120 employees; acquired Turso Oct 2026; 100k GitHub stars")

c3("Turso", website="https://turso.tech", industry="Software", sub_industry="Edge databases",
  company_description="LibSQL/SQLite edge database; acquired by Supabase Oct 2026",
  headquarters="San Francisco", founded_year="2022", company_stage="acquired",
  relevant_technologies="embedded replicas; edge SQLite; sync",
  relevant_products="Turso platform", technical_fit_score="65", project_relevance_score="55",
  relevant_project="mobile apps", internship_potential="speculative",
  company_status="acquired", recommended_outreach_strategy="monitor; part of Supabase",
  priority_tier="Tier 3", overall_score="50",
  research_notes="Acquired by Supabase Oct 2026")

c3("Neon", website="https://neon.com", industry="Software", sub_industry="Serverless Postgres",
  company_description="Serverless Postgres with separated storage/compute, branching; acquired by Databricks May 2025 for ~$1B",
  headquarters="San Francisco", founded_year="2021", company_stage="acquired", funding_amount="$429M raised",
  latest_funding_round="acquisition", latest_funding_year="2025",
  relevant_technologies="serverless Postgres; branching; agent-created databases",
  relevant_products="Neon/Lakebase", technical_fit_score="72", project_relevance_score="60",
  relevant_project="document pipelines; backend", internship_potential="speculative",
  company_status="acquired", recommended_outreach_strategy="monitor; Lakebase inside Databricks",
  priority_tier="Tier 3", overall_score="55",
  research_notes="Acquired by Databricks ~$1B May 2025; powers Databricks Lakebase")

c3("Convex", website="https://www.convex.dev", industry="Software", sub_industry="Reactive backend",
  company_description="Open-source reactive backend platform: database, functions, auth, AI gateway; 1M+ active backends",
  headquarters="San Francisco", founded_year="2020", company_stage="growth", funding_amount="$79.6M raised",
  latest_funding_round="Series B", latest_funding_year="2025",
  relevant_technologies="reactive database; TypeScript backend; real-time sync; AI model gateway",
  relevant_products="Convex platform", technical_fit_score="80", project_relevance_score="75",
  relevant_project="adaptive learning platform backend; mobile apps",
  company_status="operating", recommended_outreach_strategy="contact_founder; apply_via_careers",
  priority_tier="Tier 2", overall_score="76",
  research_notes="Jamie Turner CEO, James Cowling CTO (ex-Dropbox storage); revenue 10x in 2025")

c3("Upstash", website="https://upstash.com", industry="Software", sub_industry="Serverless data",
  company_description="Serverless Redis, Vector, QStash, Workflow; agent-facing DB branching feature",
  headquarters="San Jose", founded_year="2021", company_stage="seed", funding_amount="$10M+ raised",
  latest_funding_round="seed", latest_funding_year="2024", investors="Andreessen Horowitz",
  relevant_technologies="serverless Redis; vector search; agent DB isolation",
  relevant_products="Upstash platform", technical_fit_score="72", project_relevance_score="68",
  relevant_project="agent infrastructure; document pipelines",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="68",
  research_notes="Enes Akar CEO, Mehmet Dogan CTO; shipped agent DB branching Nov 2026")

c3("PlanetScale", website="https://planetscale.com", industry="Software", sub_industry="Managed databases",
  company_description="Managed MySQL (Vitess) and Postgres (Neki); Vitess creators; ~104 employees",
  headquarters="San Francisco", founded_year="2018", company_stage="growth", funding_amount="$105M raised",
  latest_funding_round="growth", latest_funding_year="2024",
  relevant_technologies="Vitess; distributed SQL; Postgres sharding",
  relevant_products="PlanetScale platform", technical_fit_score="70", project_relevance_score="60",
  relevant_project="Alpha Engine data pipelines", internship_potential="speculative",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="64",
  research_notes="Sam Lambert CEO; co-creator of Vitess")

c3("Snyk", website="https://snyk.io", industry="Software", sub_industry="Developer security",
  company_description="Developer security and AI trust platform securing GenAI code, AI-native apps, agentic systems; 4,800+ customers",
  headquarters="Boston", founded_year="2015", company_stage="late stage",
  relevant_technologies="SAST/dependencies; AI security; agentic system security",
  relevant_products="Snyk platform", technical_fit_score="72", project_relevance_score="65",
  relevant_project="Meter security audit; GroundWorks safety",
  company_status="operating", recommended_outreach_strategy="apply_via_careers",
  priority_tier="Tier 3", overall_score="66",
  research_notes="Guy Podjarny founder/chairman (now Tessl CEO); Peter McKay departed Apr 2026, interim CEO Ken MacAskill")

c3("Drata", website="https://drata.com", industry="Software", sub_industry="Compliance automation",
  company_description="AI-native agentic trust management platform: automated compliance, risk, security reviews; 8,000+ orgs",
  headquarters="San Francisco", founded_year="2020", company_stage="late stage", funding_amount="$328M+ raised",
  latest_funding_round="Series C", latest_funding_year="2022",
  relevant_technologies="compliance automation; AI policy mapping; evidence collection",
  relevant_products="Drata platform", technical_fit_score="68", project_relevance_score="62",
  relevant_project="document pipelines; regulated workflows",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="62",
  research_notes="Adam Markowitz CEO; $100M+ ARR; ex-NASA aerospace engineer")

c3("Socket", website="https://socket.dev", industry="Software", sub_industry="Supply-chain security",
  company_description="Developer-first supply-chain security blocking malicious/vulnerable OSS packages before install; protects AI coding agents",
  headquarters="San Francisco", founded_year="2020", company_stage="growth",
  relevant_technologies="dependency analysis; malware detection; AI-agent install blocking",
  relevant_products="Socket platform", technical_fit_score="75", project_relevance_score="70",
  relevant_project="Mnemostack dependency analysis; security-minded infra",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 2", overall_score="72",
  research_notes="Feross Aboukhadijeh CEO (WebTorrent/StandardJS, Stanford CS253); customers incl. 4 of Magnificent Seven")

c3("Apollo.io", website="https://www.apollo.io", industry="Software", sub_industry="GTM platform",
  company_description="AI GTM system: data, intelligence, execution; ~$200M ARR, 100k paying customers; Matt Curl CEO Feb 2026",
  headquarters="San Francisco", founded_year="2015", company_stage="late stage", funding_amount="$251M raised",
  latest_funding_round="Series D", latest_funding_year="2024",
  relevant_technologies="data enrichment; sales engagement; AI agents for GTM",
  relevant_products="Apollo platform", technical_fit_score="65", project_relevance_score="60",
  relevant_project="document pipelines; data systems", internship_potential="speculative",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="62",
  research_notes="Tim Zheng founder/chairman; Matt Curl CEO (ex-COO); Tim remains actively involved")

c3("Attio", website="https://attio.com", industry="Software", sub_industry="Agentic CRM",
  company_description="Agentic CRM: unified context layer, revenue agents, automations, dev platform (MCP/API/SDK); 5,000+ customers",
  headquarters="London", founded_year="2019", company_stage="growth", funding_amount="$72.5M+ raised",
  latest_funding_round="Series B", latest_funding_year="2025",
  relevant_technologies="CRM data model; agents; MCP/API/SDK dev platform",
  relevant_products="Attio platform", technical_fit_score="78", project_relevance_score="75",
  relevant_project="AI learning platform agents; document pipelines",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 2", overall_score="76",
  research_notes="Nicolas Sharp CEO, Alexander Christie CTO; $52M Series B GV Aug 2025")

c3("Gong", website="https://www.gong.io", industry="Software", sub_industry="Revenue AI",
  company_description="Revenue AI platform: conversation intelligence + agents for GTM teams; $7.25B valuation; 5,000+ orgs",
  headquarters="San Francisco", founded_year="2015", company_stage="late stage", funding_amount="$588M raised",
  latest_funding_round="Series E", latest_funding_year="2021",
  relevant_technologies="conversation AI; revenue agents; large-scale ML",
  relevant_products="Gong platform", technical_fit_score="70", project_relevance_score="65",
  relevant_project="AI learning platform agents", internship_potential="speculative",
  company_status="operating", recommended_outreach_strategy="apply_via_careers",
  priority_tier="Tier 3", overall_score="64",
  research_notes="Amit Bendov CEO; hiring mainly via formal channels")

c3("Navan", website="https://navan.com", industry="Software", sub_industry="Business travel",
  company_description="Public AI-powered business travel and expense platform; formerly TripActions; ~2,800 employees",
  headquarters="Palo Alto", founded_year="2015", company_stage="public", funding_amount="public (NAVN)",
  relevant_technologies="travel platform; expense automation; AI agents (Navan Edge)",
  relevant_products="Navan platform", technical_fit_score="62", project_relevance_score="55",
  relevant_project="document pipelines", internship_potential="formal_internship_only",
  internship_status="apply_via_careers_only",
  company_status="operating", recommended_outreach_strategy="apply_via_careers",
  priority_tier="Tier 3", overall_score="55",
  research_notes="Ariel Cohen CEO, Ilan Twig CTO; public company; formal channels only")

c3("Cline", website="https://cline.bot", industry="Software", sub_industry="AI coding agent",
  company_description="Open-source AI coding agent with Plan/Act modes and MCP integration; 11M+ developers; $32M raised",
  headquarters="San Francisco", founded_year="2024", company_stage="growth", funding_amount="$32M raised",
  latest_funding_round="Series A", latest_funding_year="2025",
  relevant_technologies="open-source coding agents; MCP; model-agnostic inference",
  relevant_products="Cline agent", technical_fit_score="90", project_relevance_score="85",
  relevant_project="Mnemostack MCP tools; agent workflows",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 1", overall_score="86",
  research_notes="Saoud Rizwan founder/CEO (UCSD); Emergence/Pace led; 57k+ GitHub stars")

c3("Freeplay", website="https://freeplay.ai", industry="Software", sub_industry="LLM evals",
  company_description="Evals/observability platform for GenAI products; permanently closed Apr 2026",
  headquarters="Boulder", founded_year="2022", company_stage="closed",
  relevant_technologies="LLM evals; monitoring; human-in-the-loop analysis",
  relevant_products="Freeplay platform", technical_fit_score="70", project_relevance_score="65",
  relevant_project="GroundWorks", internship_potential="none",
  internship_status="company_closed",
  company_status="closed", recommended_outreach_strategy="monitor",
  priority_tier="Tier 3", overall_score="40",
  research_notes="CLOSED Apr 2026; CEO Ian Cairns joined NVIDIA; do not outreach")

c3("Vals AI", website="https://www.vals.ai", industry="Software", sub_industry="Model benchmarks",
  company_description="Independent, continuously evolving benchmarks for LLMs on real-world industry tasks; a16z-backed",
  headquarters="San Francisco", founded_year="2023", company_stage="seed",
  relevant_technologies="model evaluation; private benchmarks; eval methodology",
  relevant_products="Vals benchmarks", technical_fit_score="88", project_relevance_score="90",
  relevant_project="GroundWorks eval methodology (direct adjacency)",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 1", overall_score="88",
  research_notes="Rayan Krishnan co-founder/CEO (Stanford SAIL, ex-Palantir), Langston Nashold CTO; contact@vals.ai published")

c3("TrueFoundry", website="https://www.truefoundry.com", industry="Software", sub_industry="AI gateway",
  company_description="Enterprise AI Gateway: LLM/MCP/Agent gateway + deployment; SOC2/HIPAA/ITAR; Fortune 500 customers",
  headquarters="San Francisco", founded_year="2021", company_stage="growth",
  relevant_technologies="LLM gateway; MCP gateway; agent governance; Kubernetes AI infra",
  relevant_products="TrueFoundry platform", technical_fit_score="85", project_relevance_score="82",
  relevant_project="Meter LLM proxy; Mnemostack MCP tools",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 1", overall_score="84",
  research_notes="Nikunj Bajaj CEO (UC Berkeley MS, ex-Facebook ML lead); Sequoia/Intel Capital backed; 137 employees")

c3("Restate", website="https://restate.dev", industry="Software", sub_industry="Durable execution",
  company_description="Lightweight durable execution runtime for AI agents, workflows, microservices; powers Replit Agent; $20M Series A",
  headquarters="Berlin", founded_year="2022", company_stage="seed", funding_amount="$20M Series A",
  latest_funding_round="Series A", latest_funding_year="2026",
  relevant_technologies="durable execution; agent reliability; idempotency; distributed state",
  relevant_products="Restate runtime", technical_fit_score="88", project_relevance_score="82",
  relevant_project="Meter reliability; GroundWorks agent failure modes",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 1", overall_score="85",
  research_notes="Stephan Ewen founder/CEO (Apache Flink co-creator, ex-dataArtisans CTO); 24 employees; hiring")

c3("Fivetran", website="https://www.fivetran.com", industry="Software", sub_industry="Data pipelines",
  company_description="Automated data movement platform; merged with dbt Labs Jun 2026; ~1,500 employees; YC W13",
  headquarters="Oakland", founded_year="2012", company_stage="late stage", accelerator="Y Combinator W13",
  relevant_technologies="ELT pipelines; 300+ connectors; data integration",
  relevant_products="Fivetran platform", technical_fit_score="70", project_relevance_score="62",
  relevant_project="Alpha Engine data pipelines; MegaSVS pipelines", internship_potential="formal_internship",
  internship_status="apply_via_careers",
  company_status="operating", recommended_outreach_strategy="apply_via_careers",
  priority_tier="Tier 3", overall_score="62",
  research_notes="George Fraser CEO, Taylor Brown co-founder; dbt Labs merged Jun 2026; Tristan Handy now President")

c3("Hightouch", website="https://hightouch.com", industry="Software", sub_industry="Agentic marketing",
  company_description="Agentic marketing platform (CDP + AI agents for marketers); publishes founder emails",
  headquarters="San Francisco", founded_year="2019", company_stage="growth", accelerator="Y Combinator S19",
  relevant_technologies="data activation; AI agents; composable CDP",
  relevant_products="Hightouch platform", technical_fit_score="68", project_relevance_score="62",
  relevant_project="AI learning platform agents", internship_potential="speculative",
  company_status="operating", recommended_outreach_strategy="contact_founder",
  priority_tier="Tier 3", overall_score="62",
  research_notes="Kashish Gupta & Tejas Manohar co-CEOs publish emails on LinkedIn; Josh Curl CTO")

# ---------- Batch 4: YC startups / small tech (agent infra, vertical AI, devtools, robotics, fintech) ----------
def c4(name, website, desc, hq="San Francisco", stage="seed", accel="", uiuc="", uicd="",
       tech="", fit="80", proj="", relproj="", status="operating", strat="contact_founder",
       tier="Tier 2", score="75", notes="", **kw):
    c(name, website=website, industry="Software", sub_industry=kw.pop("sub",""),
      company_description=desc, headquarters=hq, company_stage=stage, accelerator=accel,
      uiuc_connection=uiuc or "not_uiuc", uiuc_connection_details=uicd,
      relevant_technologies=tech, relevant_products=kw.pop("prod",""),
      technical_fit_score=fit,
      project_relevance_score=(relproj if str(relproj).strip().isdigit() else fit),
      relevant_project=((relproj if not str(relproj).strip().isdigit() else "") or proj or "agent systems; evals; infra"),
      internship_potential=kw.pop("pot","speculative"),
      internship_status=kw.pop("ist","speculative_outreach"),
      company_status=status or "operating", recommended_outreach_strategy=strat,
      priority_tier=tier, overall_score=score, source_ids="SRC-013",
      research_notes=notes)

c4("Agentic Fabriq","","Identity + governance hub for AI agents; Fabriq Developer: 500+ integrations in one prompt","San Francisco","seed","Y Combinator W26","","","agent identity; governance; MCP integrations","80","agent governance; Mnemostack MCP","agent identity","",tier="Tier 2",score="76",notes="Paulina Xu co-founder/CEO linkedin.com/in/paulina-xu-5bba0821b")
c4("Ressl AI","","Custom AI agents integrated with existing systems; delivers business process automation in weeks","San Francisco","seed","Y Combinator W26","","IIT Bombay","vertical agents; system integration","70","vertical agents","business automation","",tier="Tier 3",score="68",notes="Abhishek Eswaran co-founder linkedin.com/in/abhishek-eswaran")
c4("Sila","https://silaintelligence.com","Agentic workplace messaging/collaboration; custom Claude agents in team channels","New York","seed","Y Combinator W26","","","agent collaboration; human-AI workflows","78","multi-agent orchestration","workplace agents","",tier="Tier 2",score="74",notes="Mith Paresh Patel co-founder/CEO; Carl Huang co-founder/CTO linkedin.com/in/carl-huang-")
c4("Vela","","AI agent for complex personalized scheduling; CC it like an executive assistant","San Francisco","seed","Y Combinator W26","","ex-Perplexity growth, ex-BCG, Wharton","scheduling agents; email negotiation","72","agent workflows","scheduling","",tier="Tier 3",score="68",notes="Gobhanu Sasankar Korisepati co-founder/CEO linkedin.com/in/gobhanu")
c4("Fenrock AI","","AI agents preventing financial crime for regulated institutions; audit logs; 10x analyst throughput","San Francisco","seed","Y Combinator W26","","ex-LinkedIn, ex-SignalFire, Forbes 30U30","financial crime agents; compliance AI","76","regulated agents; audit trails","fintech compliance","",tier="Tier 2",score="74",notes="Charu Sharma co-founder/CEO linkedin.com/in/charusharma1; $3.1M raised")
c4("Humwork","https://humwork.ai","MCP server connecting AI agents (Claude Code, OpenClaw) to verified human experts in <30s","San Francisco","seed","Y Combinator P26","","ex-HappyRobot","MCP; human-in-the-loop; agent tooling","85","Mnemostack MCP tools; agent workflows","human-AI layer","",tier="Tier 1",score="82",notes="Yash Goenka co-founder/CEO linkedin.com/in/yashvg")
c4("Hexa","","AI agents for industrial distributors: RFQs, quoting, order entry, invoice processing; ERP-integrated","San Francisco","seed","Y Combinator P26","","","vertical agents; ERP integration","74","vertical agents; document pipelines","distribution agents","",tier="Tier 3",score="70",notes="Ishaan Makkar co-founder/CEO linkedin.com/in/ishaan-makkar; Mann Patira + Aurideep N co-founders; $16k MRR")
c4("ProjectX","","Infinity: agent-first OS, no API keys/rate limits, compute through conversation","San Francisco","seed","Y Combinator P26","","IIT Bombay","agent OS; compute infra","75","agent infra","agent OS","",tier="Tier 3",score="70",notes="Rounak Adhikary founder/CEO linkedin.com/in/rounakadhikary; Stanford ASES/Draper")
c4("Whitespace","","AI agents for wholesale distributors across existing systems: queries, inventory planning","San Francisco","seed","Y Combinator S26","","ex-BCG, ex-Ankar","vertical agents; distribution","72","vertical agents","distribution agents","",tier="Tier 3",score="68",notes="Alex Tung co-founder/CEO linkedin.com/in/alexytung")
c4("Grep AI","","Self-improving agents automating growth bottlenecks for high-stakes work","San Francisco","seed","Y Combinator F26","","ex-Coinbase, ex-Brex AI/ML products; Scoopler YC S08 acquired by Google","growth agents; agent improvement","78","self-improving agents; evals","growth agents","",tier="Tier 2",score="76",notes="AJ Asver CEO; YC founders page ycombinator.com/founders/aj-asver")
c4("fAlpha.ai","","BAM.money: AI-native banking/fintech products","New York","seed","","uiuc_alumni","Uttkarsh Singh co-founder/CTO is UIUC CS senior","fintech; banking infra","68","fintech infra","neobank","",tier="Tier 3",score="66",notes="Uttkarsh Singh linkedin.com/in/karsh-singh")
c4("Permute AI","","AI data infrastructure and analytics","Chicago","seed","YC alum","uiuc_alumni","Eric Mills co-founder/CTO is UIUC CS; YC alum; hiring","data infra; analytics","72","Alpha Engine pipelines; data infra","data infra","",tier="Tier 3",score="70",notes="Eric Mills linkedin.com/in/ericmills2; Density Collective founder")
c4("Jvala","","Structured flare data analytics for personalized treatment (energy/health crossover)","Chicago","pre-seed","iVenture","uiuc_alumni","Yash Yardi co-founder/CTO is UIUC CS+Physics; publishes yyardi@illinois.edu","scientific data analytics; ML","70","scientific ML","health analytics","",tier="Tier 3",score="66",notes="Yash Yardi linkedin.com/in/yash-yardi; $20K+ from 1517 Fund")
c4("Operator","","Privacy-focused AI systems","San Francisco","seed","","uiuc_alumni","Surya Sridharan co-founder is UIUC CS+Econ; publishes surya6@illinois.edu; SWE intern at LatentForce building MCP tools","privacy AI; MCP tools","78","Mnemostack MCP; privacy","privacy agents","",tier="Tier 2",score="74",notes="Surya Sridharan linkedin.com/in/surya-sridharan; residual RL research")
c4("Plyxl","","Dynamic business software / cohesive workspace","Chicago","seed","Y Combinator W27","uiuc_alumni","Aarush Bhardwaj founder is UIUC Data Science; publishes aarush@plyxl.com","business software","65","document pipelines","workspace","",tier="Tier 3",score="62",notes="Aarush Bhardwaj linkedin.com/in/aarush-bhardwaj-6007a22a4; Mitchell Crevier co-founder linkedin.com/in/mitchellcrevier")
c4("Latent","https://runlatent.ai","Scores every model answer from inside the model; catches wrong answers before customers; 660x cheaper than LLM-as-judge","San Francisco","seed","Y Combinator F26","","","model internals; uncertainty; agent reliability","90","GroundWorks evals; Meter","model reliability","",tier="Tier 1",score="88",notes="Vedant Gaur founder publishes vedant@runlatent.ai; linkedin.com/in/vedantgaur; agentic tool-call support")
c4("Gandr","","Text-to-speech layer for autonomous systems: robots, voice agents, physical AI","San Francisco","seed","Y Combinator F26","","UC Berkeley math+CS; ex-Google? ex-voice research","speech models; robotics audio","80","voice agents; multimodal","embodied speech","",tier="Tier 2",score="74",notes="Sam Alghaithi co-founder linkedin.com/in/sam-alghaithi")
c4("Invertix","","AI operating system for energy: agents audit telemetry, automate O&M, financial compliance for solar","Munich","seed","Y Combinator F26","","ex-TUM.ai E-Lab; MIT research collab","energy agents; multimodal agents; O&M automation","82","multi-agent systems; telemetry","energy agents","",tier="Tier 2",score="80",notes="Joseph Perrotta CEO linkedin.com/in/joseph-perrottaa; Kaan Durmaz CTO linkedin.com/in/kdurmaz; Prometheus physics-grounded agentic system")
c4("Dreamscale Labs","https://dreamscalelabs.com","Fastest cloud inference platform for robotics","San Francisco","seed","Y Combinator F26","","UNSW CRUISE Lab world models; ex-Nullify AI pentester","robotics inference; cloud GPU","78","infra; inference","robotics cloud","",tier="Tier 2",score="74",notes="Chris Yoo co-founder linkedin.com/in/chris-yoo; 15x hackathon winner")
c4("Opera","","AI decision engine for factories, warehouses, fleets","San Francisco","seed","Y Combinator F26","","MIT student; Imperial College","industrial decision agents","75","agent orchestration","industrial AI","",tier="Tier 2",score="72",notes="Cesar Dori founding FDE linkedin.com/in/cesar-dori")
c4("Agnost AI","","Infra for self-improving agents: finds where agents silently fail, trains better models; Fortune 50 customers","San Francisco","seed","Y Combinator S26","","ex-Cisco SWE, ex-Formbricks first hire","agent observability; self-improvement; evals","90","GroundWorks evals","agent improvement","",tier="Tier 1",score="88",notes="Shubham Palriwala CEO linkedin.com/in/shubhampalriwala; Entrepreneurs First S25")
c4("Almanac","https://usealmanac.com","Self-updating brain for AI agents: persistent context, memory, always-on computer","San Francisco","seed","Y Combinator S26","","ex-Arcesium financial systems; BITS Pilani","agent memory; context","85","Mnemostack context; agent memory","agent memory","",tier="Tier 1",score="82",notes="Divit Sheth founder linkedin.com/in/divit-sheth")
c4("Sidekick","https://textsidekick.com","AI agent for frontline ops over SMS: SOP Q&A, work orders, knowledge base that grows","San Francisco","seed","Y Combinator S26","","","frontline agents; knowledge base; SMS","74","vertical agents; RAG","frontline ops","",tier="Tier 3",score="72",notes="Justin So founder/CEO linkedin.com/in/justinso1; live in 4 countries, hundreds of workers")
c4("Alkera AI","","Data agents with unified context/lineage across entire pipeline: database to transformations","New York","seed","Y Combinator S26","","ex-TikTok agentic engine SWE","data agents; lineage; context","80","data pipelines; agent context","data agents","",tier="Tier 2",score="76",notes="Tony Li co-founder/COO linkedin.com/in/tonyli4722; built CodeFlow agentic framework at TikTok")
c4("Osmaura","","AI agents that surf the web for new client opportunities for law firm partners","San Francisco","seed","Y Combinator S26","","ex-MIT CS","legal agents; web research","74","research agents","legal BD","",tier="Tier 3",score="70",notes="Jity Woldemichael co-founder linkedin.com/in/tselote")
c4("LatentForce","https://latentforce.ai","LatentGraph: company brain/context graph for codebases queried by MCP agents; mined from code+PRs","Bengaluru","seed","","","IIT Delhi; ex-Meesho, ex-Flipkart; ex-IBM, Samsung","code context graph; MCP; coding agents","92","Mnemostack (direct adjacency!)","codebase context","",tier="Tier 1",score="90",notes="Aravind Jayendran founder/CEO linkedin.com/in/aravind-jayendran; Vinay Kyatham CTO linkedin.com/in/vinay-kyatham-3a3961a1; Prathosh AP co-founder; $1.7M raised; 50% more tasks resolved claim")
c4("Proprio Robotics","","Autonomous robots operating data centers: assembly, maintenance, decommissioning of AI compute infra","San Francisco","seed","Y Combinator S26","","UC Berkeley BAIR robotics researcher","robotics; manipulation; datacenter automation","82","robotics; systems","datacenter robots","",tier="Tier 2",score="78",notes="Anirudh Pai CEO linkedin.com/in/apai25")
c4("Rodeo Robotics","","Robots for vehicle maintenance","San Francisco","seed","Y Combinator F26","","ex-Applied Intuition PM, ex-Google, Stanford CS","vehicle maintenance robots","75","robotics; autonomy","maintenance robots","",tier="Tier 3",score="70",notes="Michael Hazard founder/CEO linkedin.com/in/michael-hazard")
c4("InLoop Robotics","https://inloop-robotics.com","Intelligent bimanual robot system for manufacturing/assembly/logistics; works from day one","San Francisco","seed","Y Combinator P26","","ex-Bosch, ex-BMW; roboTUM RL/VLA","bimanual manipulation; RL; VLA models","82","robotics; ML","manufacturing robots","",tier="Tier 2",score="78",notes="Zakariea Sharfeddine co-founder/CEO linkedin.com/in/zakariea-sharfeddine")
c4("Neuromorphic","","Embodiment-agnostic robot brains","San Francisco","seed","Y Combinator S26","","ex-Augmentus Robotics lead, ex-KABAM navigation","robot learning; VLA; navigation","78","robotics; ML","robot brains","",tier="Tier 2",score="74",notes="Vatan Aksoy Tezer co-founder/CEO linkedin.com/in/vatanaksoytezer")
c4("Enact","","Post-training infrastructure making robotics models work in the real world","San Francisco","seed","Y Combinator S26","","","robot post-training; sim-to-real","80","ML infra; robotics","robot training","",tier="Tier 2",score="76",notes="James Stevens co-founder/CEO linkedin.com/in/james-stevens-440362200")
c4("Prized","https://prized.dev","Cloud devbox that feels local: files sync to real folder, ports on localhost, agents keep working when laptop closes","San Francisco","seed","Y Combinator S26","","Stanford","cloud dev environments; agent compute","85","agent infra; devtools","agent devbox","",tier="Tier 1",score="82",notes="Marinos Eliades co-founder publishes marinos@prized.dev; linkedin.com/in/meliades")
c4("machine0","https://machine0.io","Persistent VMs for AI agents: billed by minute, driven via CLI or MCP; NixOS-based","San Francisco","seed","Y Combinator S26","","ex-Upflow co-founder","agent VMs; MCP; infra","82","agent infra; MCP","agent compute","",tier="Tier 1",score="80",notes="Barnaby Malet founder/CEO linkedin.com/in/barnabymalet; Rheese Burgess co-founder/CTO")
c4("herdr","","Runtime your coding agents live on; terminal-native; 25k GitHub stars, 340k downloads, 500 plugins","Remote","seed","Y Combinator F26","","Rust","agent runtime; terminal tools; Rust","80","agent tooling; Rust","agent runtime","",tier="Tier 2",score="78",notes="Can Celik founder linkedin.com/in/ogulcancelik; FOSS")
c4("/dev/fast","https://dev.fast","AI-native code forge; Whiteboard canvas for PRs","San Francisco","seed","Y Combinator W26","","ex-Palantir tech lead, Harvard","code forge; AI-native devtools","82","devtools; agent workflows","code forge","",tier="Tier 1",score="80",notes="Sidharth Menon co-founder/CEO linkedin.com/in/sidkmenon")
c4("Ardent","","Postgres DB sandboxes for agents/devs: clone any DB in 6s","New York","seed","Y Combinator X26","","","DB sandboxes; agent testing; Postgres","85","agent testing; infra","db sandboxes","",tier="Tier 1",score="82",notes="Vikram C. solo founder linkedin.com/in/vikram-chennai; $2.1M raised")
c4("Sponge","https://paysponge.com","Financial infrastructure for the agent economy: agents hold and spend money","San Francisco","seed","Y Combinator W26","","ex-Stripe staff SWE (stablecoin payments)","agent payments; stablecoins; fintech infra","85","agent infra; fintech","agent payments","",tier="Tier 1",score="82",notes="Eric Zhang co-founder linkedin.com/in/ericzhang98")
c4("Kira","","AI banking infrastructure for cross-border payments","Miami","seed","","","ex-YC visiting partner; ex-Arcus founder (sold to Mastercard)","cross-border payments; AI banking","76","fintech infra; agents","payments infra","",tier="Tier 2",score="74",notes="Edrizio De La Cruz co-founder/CEO linkedin.com/in/edrizio-de-la-cruz; 10+ yrs LatAm fintech")
c4("HEVN","","Business banking powered by stablecoins: US/Swiss/UAE accounts, ACH/SEPA/SWIFT/USDC","San Francisco","seed","Y Combinator P26","","ex-HOT Labs CTO (15M MAU wallet)","stablecoin banking; FX/hedge","76","fintech infra","stablecoin banking","",tier="Tier 2",score="72",notes="Andrew Zhevlakov co-founder/CTO linkedin.com/in/azbang")
c4("Infinite","","Global stablecoin payments + compliance orchestration; KYC/AML embedded","San Francisco","seed","Y Combinator W25","","ex-Sardine payments tech lead; UWaterloo","stablecoin payments; compliance","74","fintech infra","payments","",tier="Tier 3",score="70",notes="Raj Lad co-founder linkedin.com/in/rajlad; Sphere Labs advisor")
c4("End Close","","AI-powered reconciliation for high-volume payments; agents investigate/resolve exceptions","San Francisco","seed","Y Combinator W26","","","payment reconciliation agents","78","agents; fintech ops","reconciliation","",tier="Tier 2",score="74",notes="David Newell co-founder/CTO linkedin.com/in/dnewell1; $3.5M seed Foundation Capital")
c4("Aegis","","AI agents turning denied health insurance claims into dollars","San Francisco","seed","Y Combinator X25","","Carnegie Mellon","healthcare revenue agents","78","vertical agents; document AI","claims agents","",tier="Tier 2",score="76",notes="Krishang Todi co-founder/CEO linkedin.com/in/krishang-todi-a6525b135")
c4("Eigenomic","","AI agents running operations end-to-end: quoting, intake, compliance reporting; 4-6 week production systems","United States","consultancy","YC alum","","MIT EECS; ex-Zapier founding AI team; ex-YC startup exit","vertical ops agents","80","vertical agents; document pipelines","ops agents","",tier="Tier 2",score="78",notes="Ankit Gordhandas founder linkedin.com/in/agordhandas; books via cal.com/ankit/ai-consult; legal/mfg/logistics/insurance/healthcare")
c4("Akomi","","AI agents automating healthcare tasks (referrals, prior auths) across phone, fax, browsers","United States","seed","","","ex-RedBrick AI CEO (Sequoia/YC backed); aerospace eng","healthcare voice agents; fax/browser automation","80","voice agents; document automation","healthcare agents","",tier="Tier 2",score="78",notes="Shivam Sharma co-founder/CEO linkedin.com/in/shivam-sharma-akomi")
c4("Experiential Labs","","Open-source AI gateway turning traffic into better models; continual learning as a service","San Francisco","seed","Y Combinator S26","","ex-AutoGPT founding AI engineer; ex-Stackwise YC W24","AI gateway; continual learning; agent improvement","88","LLM routing; evals; agent improvement","model gateway","",tier="Tier 1",score="85",notes="Silen Naihin co-founder/CTO linkedin.com/in/silen-naihin; 7-figure run rate in 1 month; 18k repo stars")
c4("Xulux","","Evals SDK finding and fixing agent failures in devtools","San Francisco","seed","Y Combinator W27","","ex-P satisfo founder","agent evals; devtools","82","GroundWorks evals","agent evals","",tier="Tier 1",score="80",notes="Joshua Chung co-founder/CTO linkedin.com/in/joshua-y-chung; ex-Polis founder; Character Capital backed")
c4("AgentBlazo","","Open-source observability platform for AI agents: traces, LLM/tool calls, MCP, cost, failures","San Francisco","nonprofit","","","","agent observability; OSS; OpenTelemetry","85","GroundWorks; agent observability","agent observability","",tier="Tier 2",score="78",notes="Shashank Mishra founder linkedin.com/in/shashankmishrra")
c4("BaseFrame","","Finds 5-10 repetitive tasks worth automating weekly; sets them up in existing tools","San Francisco","seed","Y Combinator W26","","ex-HappyRobot founding engineer","automation discovery; agents","74","automation; agents","automation","",tier="Tier 3",score="70",notes="Anshul Paul co-founder/CEO linkedin.com/in/anshulpaul30")
c4("Autostep","","Finds repetitive tasks worth automating; agents that build themselves","San Francisco","seed","Y Combinator P26","","Georgia Tech ML; backed by Walden Yan (Cognition co-founder)","agent automation discovery","76","agent automation","automation discovery","",tier="Tier 2",score="74",notes="Aidan Pratt founder/CEO linkedin.com/in/aidan-pratt")
c4("Minicor","","Platform for building/running desktop automations at scale with computer-use agents","San Francisco","seed","Y Combinator P26","","ex-Typecast founding eng, ex-Secoda, ex-Phoenix YC","computer-use agents; desktop automation","80","computer-use agents; automation","desktop agents","",tier="Tier 2",score="76",notes="Faizaan Chishtie CEO linkedin.com/in/fchishtie; legacy desktop integration focus")
c4("Caddy","","Voice-first productivity: use your voice to get work done faster","New York","seed","Y Combinator F25","","ex-Atlassian senior PM","voice productivity","68","voice interfaces","voice AI","",tier="Tier 3",score="64",notes="Connor Waslo co-founder/CEO linkedin.com/in/connor-waslo")
c4("RetroFix","","Plain-English automation: deterministic workflows across agents, browser, code, knowledge bases; 2800+ apps","New York","seed","Y Combinator S24","","","workflow automation; browser agents; deterministic","78","agent workflows; reliability","automation","",tier="Tier 2",score="74",notes="Isaac T. co-founder/CEO linkedin.com/in/isaac-toscano-mina")
c4("Kairos Health","https://kairoshealthai.com","Voice AI for dentists: patient engagement, phones, insurance","San Francisco","seed","Y Combinator F26","","","healthcare voice agents","78","voice agents; vertical","dental agents","",tier="Tier 2",score="76",notes="Aditya Jain co-founder publishes aditya@kairoshealthai.com; linkedin.com/in/aditya-jain27")
c4("Duet Machines","","Self-improving voice agents for enterprise; Fortune 500 customers","San Francisco","seed","Y Combinator S26","","ex-Google (YouTube, Gmail, Antigravity)","voice agents; self-improvement","82","voice agents; agent improvement","voice agents","",tier="Tier 2",score="80",notes="Hans Ibarra co-founder/CTO publishes hans@dlgs.ai; linkedin.com/in/hans-ibarra; also Dialogus")
c4("telli","https://telli.com","Platform for building consumer-facing AI voice agents; telli Duo full-duplex agents","Berlin","seed","Y Combinator F24","","Stanford CS","voice agent platform","80","voice agents","voice platform","",tier="Tier 2",score="76",notes="Seb Hapte-Selassie co-founder/CTO linkedin.com/in/sebhs; hiring founding associate")
c4("Talking Computers","https://talkingcomputers.ai","AI lab building interaction models; voice agents at intelligence/latency frontier","San Francisco","seed","Y Combinator W26","","ex-TextQL","voice interaction models; low-latency agents","82","voice agents; ML","voice models","",tier="Tier 1",score="80",notes="Zayaan Mulla co-founder zayaan@talkingcomputers.ai; Parsa Bahrami CTO; contact@talkingcomputers.ai published")
c4("Alloovium","https://alloovium.com","Voice AI for construction site operations: diaries, records, action from speech","San Francisco","seed","Y Combinator S26","","","construction voice AI; field ops","76","voice agents; vertical","construction AI","",tier="Tier 3",score="72",notes="Zander Schweitzer co-founder zander@alloovium.com; Cielo Nicolosi co-founder; privacy@alloovium.com published")
c4("Applied Kinetics","","AI-native manufacturer of datacenter power/cooling equipment: transformers quoted/built/tested in 7 weeks","San Francisco","seed","Y Combinator F26","","ex-IBM AI agents","manufacturing; supply chain agents","72","vertical agents; hardware","energy hardware","",tier="Tier 3",score="70",notes="Adhik Durga founder linkedin.com/in/adhikdurga; Rohit Naras co-founder")
c4("Edviro","","AI that operates energy infrastructure: facilities power optimization","San Francisco","seed","Y Combinator S26","","MIT Climate & Energy Prize quarterfinalist","energy ops agents","74","vertical agents; energy","energy AI","",tier="Tier 3",score="70",notes="Hursh Shah founder/CEO linkedin.com/in/hursh-shah")
c4("Sutrix","","AI software turning patient records into study-ready datasets for healthcare research","San Francisco","seed","Y Combinator F26","","ex-Hospital for Special Surgery research","healthcare data infra; AI pipelines","76","document pipelines; health data","health data","",tier="Tier 2",score="74",notes="Ritvik Panuganti founder/CEO linkedin.com/in/ritvik-panuganti-739822273")
c4("Easydata","","Real human data for physical & spatial AI","San Francisco","seed","","","ex-TypeOS head of growth","data infra; robotics data","70","data pipelines","robotics data","",tier="Tier 3",score="66",notes="Remy Aleagha founder linkedin.com/in/remyale")
c4("pgrust","","Data infrastructure (prev: Freshpaint YC S19 healthcare marketing privacy, 100-150 employees)","San Francisco","seed","YC alum","","Michael Malis founder; ex-Heap database team lead","data infra; privacy","70","data infra","data infra","",tier="Tier 3",score="66",notes="Michael Malis linkedin.com/in/michael-malis-270354150")
c4("Daqstra","","All-in-one platform for physical test operations/execution/analysis for aerospace/hardware teams","San Diego","seed","Y Combinator S26","","UCSD Basement; DSTA scholar","hardware test automation; data","72","hardware; data pipelines","test ops","",tier="Tier 3",score="70",notes="Darell Chua co-founder/CEO linkedin.com/in/darell-chua; Anchit Kumar co-founder; $100k+ revenue")
c4("Compliance Everywhere","","Automated compliance (SOC2, ISO, HIPAA, GDPR) + security","San Francisco","seed","","","ex-Clara YC P26 SWE","compliance automation; security","70","compliance; security","compliance","",tier="Tier 3",score="68",notes="Ryan Cruz co-founder/CEO publishes ryan@complianceeverywhere.com; linkedin.com/in/ryancruzb")
c4("Armorer Labs","https://armorerlabs.com","AI agent control/governance for companies; agentic security","San Francisco","seed","Y Combinator F26","","ex-AWS AI Security lead; author of SIR-Bench, Black Hat USA 2026","agent security; governance; evals","85","GroundWorks; agent governance","agent security","",tier="Tier 1",score="85",notes="Daniel Begimher co-founder/CEO linkedin.com/in/begimher")
c4("0.security","","Applied AI research lab finding/fixing security risks; open-source security harness 'Zero'","San Francisco","seed","Y Combinator F26","","","AI security agents; vuln discovery","82","security agents; agent tooling","security agents","",tier="Tier 1",score="80",notes="Fabian Zbinden co-founder linkedin.com/in/fabian-zbinden; Doruk co-founder; vulns found in OS/government code/3B devices")
c4("Shiboleth.ai","","Automates compliance and QA for customer interactions","San Francisco","seed","Y Combinator W24","","ethical hacking background; OSCP/CISSP","conversation compliance; QA agents","76","conversation AI; compliance","compliance agents","",tier="Tier 2",score="72",notes="Esty Scheiner co-founder/CEO publishes esty@shiboleth.ai; linkedin.com/in/esty-scheiner-cissp-oscp-9ab3a9142")
c4("Prism","https://tryprism.com","AI-native recruiting agency: agents source/engage/screen; 89.6 public sourcing benchmark","San Francisco","seed","Y Combinator P26","","Cambridge CS dropout; MIT Media Lab CHI '26","recruiting agents; people search","74","agents; vertical","recruiting agents","",tier="Tier 3",score="70",notes="Theo Kitsberg co-founder/CEO linkedin.com/in/theokitsberg publishes cal.com/theokitsberg/30mins; Axel La Pira CTO ex-Oxford/Citadel")
c4("Bloomy","","AI-powered K-12 mastery learning: real-time gap diagnosis, Socratic scaffolding","San Francisco","seed","Y Combinator S26","","ex-Teach For America, Stanford GSB, McKinsey","education AI; mastery learning","72","AI learning platform","edtech","",tier="Tier 3",score="70",notes="Alex Southmayd founder linkedin.com/in/alex-southmayd")
c4("Covera","","AI agents for insurance brokers: submissions, quoting on carrier portals, servicing, cross-sell","San Francisco","seed","Y Combinator F26","","ex-Gorgias AI agent GTM lead; ex-McKinsey","insurance agents; portal automation","78","vertical agents; browser automation","insurance agents","",tier="Tier 2",score="76",notes="Tiphaine Venet co-founder/CEO linkedin.com/in/tiphaine-venet")
c4("Pelica","https://www.pelica.com","AI operating system for value-based care: copilots for risk adjustment, Stars quality, pharmacy, care management","San Francisco","seed","","","ex-Google staff engineer (45+ eng org); ex-Google Pay India payments","healthcare data agents; claims+EHR integration","80","health data; agents","healthcare agents","",tier="Tier 2",score="78",notes="Lalit Kundu founder/CEO; Catherine Zhao founder/COO; 350k+ members served")
c4("Praxis","https://runpraxis.ai","AI agents running law firm operations end-to-end: intake to paid invoice; lawyer supervises","San Francisco","seed","","","ex-Gorgias AI agent GTM; ex-McKinsey","legal ops agents","82","vertical agents; document AI","legal agents","",tier="Tier 1",score="80",notes="Diana Khramina founder/CEO; Maxence Guegnolle--Santi founder/CTO; ex-NextDNS/SightCall")

# ---------- Batch 5: small consulting / dev studios / AI agencies ----------
def c5(name, website, desc, hq="", stage="consultancy", accel="", uiuc="", uicd="",
       tech="", fit="65", proj="", status="operating", strat="contact_founder",
       tier="Tier 3", score="60", notes="", **kw):
    c(name, website=website, industry="Consulting", sub_industry=kw.pop("sub","IT services"),
      company_description=desc, headquarters=hq, company_stage=stage, accelerator=accel,
      uiuc_connection=uiuc or "not_uiuc", uiuc_connection_details=uicd,
      relevant_technologies=tech, relevant_products=kw.pop("prod",""),
      technical_fit_score=fit,
      project_relevance_score=(proj if str(proj).strip().isdigit() else fit),
      relevant_project=((proj if not str(proj).strip().isdigit() else "") or "client delivery; AI automation") ,
      internship_potential=kw.pop("pot","unlikely"),
      internship_status=kw.pop("ist","speculative_outreach"),
      company_status="operating", recommended_outreach_strategy="contact_founder",
      priority_tier=tier, overall_score=score, source_ids="SRC-014",
      research_notes=notes)

c5("Peak AI","https://www.peak-ai.ai","Boutique AI engineering consultancy (Bucharest, remote): agents, retrieval, recommenders, MLOps; discovery sprint -> production build","Bucharest","consultancy","","","","AI agents; RAG; evals; MLOps","75","production AI delivery","agent systems","",tier="Tier 2",score="68",notes="Founders Dan Stinga + Sergiu Craioveanu lead engagements; ex-Deutsche Bank/ING/PwC engineers")
c5("BroutonLab","https://broutonlab.com","Boutique AI engineering for vertical-AI founders: dedicated teams shipping production AI agents/voice AI","Tbilisi","consultancy","","","","LLM agents; voice AI; matching/retrieval; MLOps","78","agent systems; evals","production AI","",tier="Tier 2",score="72",notes="Founder/CEO Mikhail Iurushkin; hello@broutonlab.com published; 7 people senior-only")
c5("ThinkSwarm","https://thinkswarm.net","Boutique AI products + consulting: solopreneur agent teams, vertical AI (Listlume SEO, WEFT commerce, DIRA real estate), Salesforce","Singapore","consultancy","","","","vertical AI products; agents; Salesforce","70","vertical agents","AI products","",tier="Tier 3",score="64",notes="contact@thinkswarm.net published; senior operators only")
c5("NIDAI","https://nidai.eu","Berlin AI studio: document/call/portal/workflow AI systems for German businesses","Berlin","consultancy","","","","document AI; workflow automation; agents","70","document pipelines","AI studio","",tier="Tier 3",score="64",notes="Co-founders Abdelrahman Abdelrahman + Mohamed Shafey; hallo@nidai.eu published")
c5("WE BUILD AI","https://www.we-build-ai.de","Cologne AI consultancy for Mittelstand: 150+ AI projects, process redesign","Cologne","consultancy","","","","AI implementation; process automation","62","AI consulting","Mittelstand AI","",tier="Tier 3",score="58",notes="Founder Frederic Bauerfeind publishes frederic.bauerfeind@we-build-ai.de")
c5("LevelByte","","ASU-student-run studio building custom software for small businesses (dashboards, portals, invoicing)","Chandler AZ","consultancy","","","","custom software; SMB systems","55","custom software","SMB software","",tier="Tier 3",score="52",notes="Founder Dmitriy Razmyslovich (ASU student)")
c5("SCD LLC","","Casper WY full-stack dev shop: custom systems, websites, mobile apps","Casper WY","consultancy","","","","custom software; web/mobile","55","custom software","dev shop","",tier="Tier 3",score="52",notes="Founder Chris C. publishes SCDLLCS@gmail.com")
c5("RSquare Technologies","https://rsquaretek.com","11+ yr Laravel/PHP shop: CRMs, ERPs, eCommerce, payment integrations; 40+ projects","Tamil Nadu","consultancy","","","","Laravel; CRM/ERP; integrations","60","custom software","web dev","",tier="Tier 3",score="56",notes="Founder Amildirin Raja publishes raja@rsquaretek.com")
c5("AlphaCRUD","","Rawalpindi dev shop: web/mobile apps, AI automation, UI/UX","Rawalpindi","consultancy","","","","web/mobile; AI automation","58","custom software","dev shop","",tier="Tier 3",score="54",notes="Founder Suleman Hashmi publishes suleman@alphacrud.com")
c5("Codology","https://codologysoftware.com","Cairo web/mobile dev company; enterprise clients (Lafarge, Suez Cement)","Cairo","consultancy","","","","web/mobile dev","55","custom software","dev shop","",tier="Tier 3",score="52",notes="Founder Ramy Samaan publishes ramy@codologysoftware.com")
c5("eMediaAI","https://emediaai.com","AI consultancy for $5M-$50M companies: AI Opportunity Blueprint, implementations, CAIO retainer","US","consultancy","","","","AI strategy; implementation; enablement","65","AI consulting","AI strategy","",tier="Tier 3",score="60",notes="Founder Lee Pomerantz, Certified Chief AI Officer; 24 yrs agency")
c5("AI Guy / MetaTechAi","https://aiguyofficial.com","James Hill's AI consulting + MetaTechAi custom implementation for small business workflows","US","consultancy","","","","AI consulting; workflow automation","62","AI consulting","AI consulting","",tier="Tier 3",score="58",notes="hello@aiguyofficial.com published")
c5("MTB Media","https://robertdevivo.com","Rob DeVivo's AI consulting/integration practice; AI agents, dev tools, automation","New York","consultancy","","","","AI agents; integration; strategy","65","agent systems","AI consulting","",tier="Tier 3",score="60",notes="hello@robertdevivo.com published")
c5("andrelutter.com","https://andrelutter.com","André Lutter's AI workshops/consulting/agent builds; founder of HeyAva daycare platform","Germany","consultancy","","","","AI training; agents; automation","62","AI consulting","AI consulting","",tier="Tier 3",score="58",notes="hi@andrelutter.com published; NFX/German Accelerator alum")
c5("Expand AI Agency","https://tameshiaweaver.com","Strategy/automation/brand-systems agency for hospitality, retail, professional services","Costa Rica","consultancy","","","","AI automation; brand systems","58","automation","AI agency","",tier="Tier 3",score="54",notes="Founder Tameshia Weaver; hello@tameshiaweaver.com published")
c5("AVIZ","https://aviz.pro","Boutique AI consulting: production-grade agent systems for legal/insurance/manufacturing/e-commerce; Claude Code workshops","Jerusalem","consultancy","","","","agent systems; integrations; HITL workflows","72","agent systems","AI agents","",tier="Tier 2",score="66",notes="Founder Aviz Maeir publishes hi@aviz.pro; 50+ projects; fractional CTO")
c5("modernagents","","Vienna AI consulting + process automation for European SMEs; fixed-price pilots","Vienna","consultancy","","","","process automation; AI agents","62","automation","AI consulting","",tier="Tier 3",score="58",notes="Founder/MD Robert Henk Van Ysendyck; ex-Red Bull/Goldman/UNIQA; INSEAD")
c5("itellicoAI","","European platform for AI voice/chat agents (hosted EU); co-founded by Robert Van Ysendyck as CTO","Vienna","startup","","","","voice agents; chat agents","68","voice agents","voice AI","",tier="Tier 3",score="62",notes="Robert Henk Van Ysendyck co-founder/CTO")
c5("ACME AI Consulting","","SF consultancy helping engineering teams adopt agentic coding/autonomous SWE","San Francisco","consultancy","","","","agentic coding; devtools","70","agent tooling","AI consulting","",tier="Tier 3",score="64",notes="Founder Ben Kruger; also co-founder/CTO Hipaa Health")
c5("PixelForge Labs","","Minneapolis AI/data/blockchain consultancy; multi-agent systems, RAG, CRM automation","Minneapolis","consultancy","","","","multi-agent; RAG; automation","70","agent systems","AI consulting","",tier="Tier 3",score="64",notes="Founder/Principal John Akhilomen; ex-PayPal, Realtor.com")
c5("Uptick Systems","https://www.uptick.systems","Productized AI consulting: $999 AI audit -> $5k team audit -> workflow builds for founders/operators","US","consultancy","","","","agentic workflows; AI audits","66","agent systems","AI consulting","",tier="Tier 3",score="60",notes="Founder/CTO Vaughn DiMarco; public pricing")
c5("Scale me AI","https://scalemeai.com","Paul Bendzik's AI automation for SMBs: voice agents, chatbots, n8n/Make back-office workflows","Remote","consultancy","","","","voice agents; n8n; SMB automation","66","automation","AI automation","",tier="Tier 3",score="60",notes="Founder Paul Bendzik publishes scalemeai@gmail.com; 30+ SMBs")
c5("AvlokAI","https://avlokai.com","Hyderabad AI automation agency: autonomous workflows, agents, integrations for SMBs","Hyderabad","consultancy","","","","agents; n8n; LangChain","66","automation","AI automation","",tier="Tier 3",score="60",notes="Founder Sushanth Kasturi publishes sushanth@avlokai.com; VAPT/SOC background")
c5("NexoSync AI","","Dhaka AI automation agency: n8n/Zapier/Make, AI agents, CRM automation, RAG support agents","Dhaka","consultancy","","","","n8n; RAG agents; CRM automation","64","automation","AI automation","",tier="Tier 3",score="58",notes="Founder Rahat Antu; VAPI/Retell voice agents")
c5("Autometa","","Karachi AI solutions firm: voice agents, chatbots, custom AI systems for enterprises","Karachi","consultancy","","","","voice agents; chatbots; automation","64","automation","AI automation","",tier="Tier 3",score="58",notes="Founder Naveed Bin Shoaib publishes autometa.agency@gmail.com")
c5("313 Automations","https://313automations.com","Lahore AI automation agency (est. 2018): agents, chatbots, voice agents, n8n/Make, SEO/GEO","Lahore","consultancy","","","","agents; n8n; SEO/GEO","62","automation","AI automation","",tier="Tier 3",score="56",notes="Founder Ghulam Mustafa; hello@313automations.com published")
c5("In-Line Studio","https://in-line.studio","Burton UK bespoke software studio: automation/AI integrations, mobile, legacy rebuilds; fixed-price","UK","consultancy","","","","custom software; AI integrations","60","custom software","dev studio","",tier="Tier 3",score="56",notes="Founder/MD Scott-David Jones publishes hi@in-line.studio; 20+ yrs")
c5("MIT-DEV","https://mit-dev.com","Chisinau boutique IT studio: custom software, production AI, senior engineering; 20+ devs","Chisinau","consultancy","","","","custom software; production AI","62","custom software","dev studio","",tier="Tier 3",score="58",notes="Founder/CEO Mihai Tugui publishes mihai.tugui@mit-dev.com; 50+ products")
c5("OpenDev","https://opendev.com.au","Sydney venture studio: bespoke solutions + agentic AI systems","Sydney","consultancy","","","","agentic AI; product engineering","62","agent systems","venture studio","",tier="Tier 3",score="58",notes="Founder Joshua Todes publishes hello@joshuatodes.com")
c5("GenzeStack","","Dehradun IT solutions/custom software dev (MSME registered)","Dehradun","consultancy","","","","custom software; SaaS","50","custom software","dev shop","",tier="Tier 3",score="48",notes="Founder/CEO Abhishek Kumar; hello@genzestack.com published")
c5("PMX Tech Studio","","New Delhi small studio: web apps, AI agents, RAG, workflow automations; fixed-price","New Delhi","consultancy","","","","AI agents; RAG; automation","64","agent systems","dev studio","",tier="Tier 3",score="58",notes="Founder Prakhar Mishra; shipped PaycheckBase payroll calculator")
c5("n8n Lab","https://n8nlab.io","n8n automation consultancy: enterprise-grade workflows, AI agents, integrations","Newark DE","consultancy","","","","n8n; AI agents; integrations","66","automation","n8n consulting","",tier="Tier 3",score="60",notes="Co-founder Nemanja Stojisavljevic; team@n8nlab.io published")
c5("AutomationNex","https://kozakmichal.pl","Poznan automation/AI agency: n8n + Flowise process automation for SMEs; official n8n Ambassador Poland","Poznan","consultancy","","","","n8n; Flowise; LLM integration","64","automation","n8n consulting","",tier="Tier 3",score="58",notes="Founder/CEO Michal Kozak publishes hello@kozakmichal.pl; IT trainer, book author")
c5("Abhiman Labs","https://abhiman.io","Remote AI automation agency: production agents, n8n/Trigger.dev/Modal workflows, Notion systems for SMBs/US/UK/AU/CA","Remote","consultancy","","","","n8n; agents; evals; audit logs","70","agent systems","AI automation","",tier="Tier 3",score="64",notes="Founder Abhiman Sundararajan publishes abhi@abhiman.io; verified n8n creator")
c5("THworks","","Bengaluru AI automation agency for UK/US/Canada SMBs: agents, n8n, RAG, full-stack","Bengaluru","consultancy","","","","agents; n8n; RAG; full-stack","66","automation","AI automation","",tier="Tier 3",score="60",notes="Founder Selvaraj Kalimuthu publishes ksraj.odc@gmail.com; ex-WazirX/ShopX/Multipli")
c5("Zmachina","","Thailand-based AI/business automation consultancy for entrepreneurs/SMEs","Thailand","consultancy","","","","automation; AI systems","60","automation","AI consulting","",tier="Tier 3",score="56",notes="Founder Guillaume Trotignon; 12+ yrs IT")
c5("Two Dot AI","","Brisbane AI agency: agents plugged into existing business processes (supply chain, AR, legal docs)","Brisbane","consultancy","","","","business agents; process automation","66","agent systems","AI agency","",tier="Tier 3",score="60",notes="Founder/CEO Grant Moyle; 30 yrs tech+business")
c5("Forthwith AI","https://forthwithai.com","Berlin firm embedding AI agents into company systems and operating them post-launch","Berlin","consultancy","","","","agents; sales research agents","70","agent systems","AI agents","",tier="Tier 2",score="64",notes="Founder Mika Weissenberger publishes mika@forthwithai.com; ex-XAnge VC")
c5("Arcken","","Amsterdam AI build studio for European SMEs: audits, agent sprints, AI-native builds; EU-hosted, AI Act-ready","Amsterdam","consultancy","","","","agents; internal tools; n8n","66","agent systems","AI studio","",tier="Tier 3",score="60",notes="Co-founder Julius Peter; carbon-credit trader onboarding automation")
c5("Aiu Agency","","Las Vegas agency: AI agents for lead qual/follow-up/booking + brand ascension for entrepreneurs","Las Vegas","consultancy","","","","lead agents; funnels","60","automation","AI agency","",tier="Tier 3",score="56",notes="Founder Isaac Martinez; 48-hr implementations")
c5("Xerad","https://xerad.ca","Vancouver AI agency for SMBs (Farsi/English): WhatsApp lead agents, admin automation, internal assistants","Vancouver","consultancy","","","","WhatsApp agents; automation","62","automation","AI agency","",tier="Tier 3",score="56",notes="Founder Farzin Golkhosh; $3k CAD min engagement")
c5("Cake Studio AI","","Boulder consultancy: AI modernization for healthcare/civic tech/business ops; clinical trial doc automation, translation","Boulder","consultancy","","","","LLM extraction; document automation; civic tech","70","document pipelines","AI consulting","",tier="Tier 3",score="62",notes="Founder Kevin Gilbert publishes kevin@cakestudio.ai; Stanford PhD; CTO MeetingBriefs.ai")
c5("Qylogix","","Boston fractional CTO practice: local AI models, edge hardware, async agentic workflows for seed-Series B","Boston","consultancy","","","","edge AI; agentic workflows; fractional CTO","66","agent systems","fractional CTO","",tier="Tier 3",score="60",notes="Founder Jason Morris; ex-Microsoft AI strategy, AWS, Databricks")
c5("Ali Fouad Kwika","https://alifouad91.com","Dubai fractional CTO/AI consultant: LLM strategy, platform architecture, engineering leadership","Dubai","consultancy","","","","LLM strategy; architecture","60","AI strategy","fractional CTO","",tier="Tier 3",score="56",notes="eng.alifouad91@gmail.com published; ex-VOYA/Tickify/SkyLara CTO")
c5("Macleod Labs","https://macleodlabs.ai","Dubai fractional CTO/AI chief architect: agentic AI products, DevOps harness (TeamFlow)","Dubai","consultancy","","","","agentic AI; DevOps; LLM systems","66","agent systems","fractional CTO","",tier="Tier 3",score="60",notes="Founder Steve Messina publishes steve@macleodlabs.ai; ex-HSBC/BoA architecture; Azara.ai acquired 2024")
c5("Cloudburst Studio","https://cloudburststudio.com","Product studio (entrepreneur-run): custom software with people+AI agents; 100+ owner clients","US","consultancy","","","","custom software; AI-assisted builds","62","custom software","product studio","",tier="Tier 3",score="58",notes="Founder/CEO Zack Steven")
c5("ProductStudio","https://productstudio.us","SF product studio: SaaS, mobile, Shopify apps for cost-conscious startups; 500 Startups clients","San Francisco","consultancy","","","","SaaS; mobile; full-stack","58","custom software","product studio","",tier="Tier 3",score="54",notes="Founder Deepak Goel publishes hello@productstudio.us; ex-Packback CTO, IndiaHomes CPO, Coupons.com")
c5("HITORI","https://hitori-inc.com","Melbourne digital product studio: healthtech, enterprise mobility, AI/automation","Melbourne","consultancy","","","","healthtech; digital products","60","custom software","product studio","",tier="Tier 3",score="56",notes="Founder Nicholas Cole publishes hello@hitori-inc.com; Alfred Hospital/Austin Health clients")
c5("Novo Studio","https://vasily.dev","Lisbon solo tech lead/consultant: mobile & AI products, AI integration strategy","Lisbon","consultancy","","","","mobile; AI integration","60","AI integration","consulting","",tier="Tier 3",score="56",notes="Founder Vasilii Krylov publishes hi@vasily.dev")
c5("SEVENEDGE","https://sites.sevenedge.pl","Two-person Polish web boutique: Next.js 16 sites at fixed price, 3-10 day delivery","Krosno","consultancy","","","","Next.js; Supabase; web dev","55","custom software","web studio","",tier="Tier 3",score="50",notes="Co-founders Adrian Hunia + Igor Panek; contact@sevenedge.pl published")
c5("Automatik IT","https://automatikit.com","UK automation consultancy: custom software, business automation, ESG/regulatory reporting","UK","consultancy","","","","automation; ESG data; compliance","60","automation","IT consulting","",tier="Tier 3",score="56",notes="Founder Jimmy Ehrenhave publishes info@automatikit.com; 25 yrs; reaches via email not LinkedIn")
c5("AI JUGAAD","","Nashik agency: websites, branding, AI-powered solutions for founders","Nashik","consultancy","","","","web; AI solutions","52","custom software","AI agency","",tier="Tier 3",score="48",notes="Founder Simran Singh publishes simmraannsinghh@gmail.com")
c5("NextLayer Studio","","Delhi AI automation agency: n8n systems, lead gen, CRM outreach automation, cold email systems","Delhi","consultancy","","","","n8n; lead gen; CRM automation","60","automation","AI automation","",tier="Tier 3",score="56",notes="Founder Ishan chauhan publishes ishanokn@gmail.com")
c5("NOVA LOGIC","","Medellin agency: web dev, n8n/Codex automation, Airtable data architecture (Farsi? no - Spanish)","Medellin","consultancy","","","","n8n; web; data architecture","58","automation","AI agency","",tier="Tier 3",score="54",notes="Founder alejandro vega publishes novalogics.ia@gmail.com")
c5("Origin Pixel Solutions","","Chennai full-service digital studio: marketing, content, design, AI automation, web/app dev","Chennai","consultancy","","","","digital studio; AI automation","55","automation","digital studio","",tier="Tier 3",score="50",notes="Founder Hariprathish G publishes hariprathishg@gmail.com")
c5("Evaan Automation Agency","","India-focused AI automation agency: chatbots, voice agents (EN/Telugu), WhatsApp automation for healthcare/real estate/law","India","consultancy","","","","chatbots; voice agents; WhatsApp","62","voice agents","AI automation","",tier="Tier 3",score="58",notes="Founder A. Chandrashekhar; 15+ bots deployed")
c5("Safock","https://hafizaliahmed.xyz","Karachi AI automations company (founded Jul 2025): agentic systems + own AI-native product","Karachi","consultancy","","","","agentic systems; automation","64","agent systems","AI automations","",tier="Tier 3",score="60",notes="Co-founder/CEO Hafiz Ali Ahmed publishes hafizaliahmed2004@gmail.com; mentors 1500+ students")
c5("AutoRunX","","Hyderabad AI automation studio: custom agents, CRM/ERP integrations for e-commerce/SaaS","Hyderabad","consultancy","","","","agents; integrations","62","automation","AI automation","",tier="Tier 3",score="58",notes="Founder U Vishnu publishes vishnu.uppara20@gmail.com")
c5("VEXA","","Karachi enterprise AI automation: multi-agent workflows (n8n/Make), revenue engines, cognitive data processing","Karachi","consultancy","","","","multi-agent; n8n; outbound","64","agent systems","AI automation","",tier="Tier 3",score="58",notes="Founder/Chief Automation Architect Jahanzeb Junaid publishes vexa.agencyhq@gmail.com")
c5("NoCode Digital","https://nocodedigital.dev","Serbia/US studio: custom software + AI features; prototype-first, fixed-price phases; 30+ products","Serbia","consultancy","","","","custom software; AI features","62","custom software","product studio","",tier="Tier 3",score="58",notes="Founder/CEO Ognjen Maksimovic; hello@nocodedigital.com published")
c5("Averolt","https://averolt.com","Pakistan product studio: senior engineers, fixed-price; React Native/Firebase/mobile+web+backend+AI","Pakistan","consultancy","","","","React Native; Firebase; mobile","58","custom software","product studio","",tier="Tier 3",score="54",notes="Co-founders Jahanzaib Ramzan + Khawar; live apps 100k+ installs")
c5("Middly","https://middly.dev","Gdansk product studio: web/mobile apps for startups; discovery->design->dev->launch","Gdansk","consultancy","","","","React/Next.js; NestJS; React Native","58","custom software","product studio","",tier="Tier 3",score="54",notes="Founder Michal Kukiełka; hello@middly.dev published")
c5("DevPulse","https://devpulse.co.nz","Auckland team: web, cloud, data, AI solutions for NZ businesses; 1:1 AI coaching","Auckland","consultancy","","","","full-stack; AI coaching","60","custom software","IT consulting","",tier="Tier 3",score="56",notes="Founder Dev Sundar publishes hello@devpulse.co.nz")
c5("Yunque Dev Studio","https://yunquedevstudio.com","Puerto Rico tech studio: websites, custom software, AI automation; US Army Signal Corps founder","Puerto Rico","consultancy","","","","custom software; AI automation","62","custom software","dev studio","",tier="Tier 3",score="58",notes="Founder/CEO Kevin E. Sanchez; veteran")
c5("Jyosa Labs","https://jyosalabs.ai","Bangalore engineer-led AI consulting: LLM infra (vLLM/GPU), multi-agent RAG, voice AI, fine-tuning","Bangalore","consultancy","","","","vLLM; multi-agent; RAG; voice AI","78","agent systems","AI consulting","",tier="Tier 2",score="70",notes="Founder Vipul Maheshwari publishes hello@jyosalabs.ai + cal.com booking")
c5("Evergrow","https://soumyaswaraj.com","Bangalore AI content OS: LLM agents/RAG for AI-search content; founder ex-JPMorgan Chase","Bangalore","consultancy","","","","LLM agents; RAG; AWS","68","agent systems","AI products","",tier="Tier 3",score="62",notes="Founder Soumya Swaraj; 10M+ req/day platforms at JPMC")
c5("4Loop Studio","https://4loop.studio","Fractional CTO practice: production systems + AI agents; 5 agent systems live since 2023","US","consultancy","","","","agent systems; fractional CTO","68","agent systems","fractional CTO","",tier="Tier 3",score="62",notes="Founder Robert Barrueco; 30 yrs; ex-fractional CTO GreatFlorida Insurance")
c5("AI Agent Cafe","https://aiagentcafe.com","Gurgaon boutique AI consultancy: production agents with evals/guardrails/cost ceilings; 12 agents in prod","Gurgaon","consultancy","","","","agents; evals; LangGraph","72","agent systems","AI consultancy","",tier="Tier 2",score="66",notes="Founder-led; LangGraph/OpenAI/Anthropic/Pinecone/Supabase stack")
c5("Azan Akram","https://azanakram.com","Faisalabad agentic AI engineer/solution architect: multi-agent systems, RAG, MCP servers, voice agents","Faisalabad","consultancy","","","","multi-agent; RAG; MCP; voice","72","agent systems","AI consulting","",tier="Tier 3",score="64",notes="contact@azanakram.com published; free first consult")
c5("Pavo Labs","https://pavolabs.dev","Kelowna AI/tech strategy studio for founders: AI systems, advisory, product design, mentorship","Kelowna","consultancy","","","","AI strategy; custom AI tools","64","AI strategy","strategy studio","",tier="Tier 3",score="58",notes="Founder Juan Rojas publishes juan@pavolabs.dev; Teck/UBC clients")
c5("IDLogix","https://idlogixconsulting.com","SaaS/API/AI consulting studio: custom platforms, integrations, secure AI systems; fixed pricing","US","consultancy","","","","SaaS; APIs; AI systems","62","custom software","consulting","",tier="Tier 3",score="58",notes="info@idlogixconsulting.com published")
c5("APP3","https://app3.be","Belgium senior AI/software consultancy: safe-step AI adoption, agentic integrations, native/web","Belgium","consultancy","","","","agentic AI; architecture","64","agent systems","AI consulting","",tier="Tier 3",score="58",notes="Founder Dirk Vranckaert; ex-Cadenza agentic platform, Barco")
c5("Creatiosoft","","Noida poker-game dev company (15 yrs): white-label poker software, gaming infra","Noida","consultancy","","","","gaming software; poker platforms","50","custom software","gaming dev","",tier="Tier 4",score="45",notes="Co-founder Rishabhh Agrawal publishes rishabh@creatiosoft.com; hiring principal SWE")
c5("MARAKOR","https://marakor.com","Remote-first software studio (US/UK/CA/AU): custom builds, direct team access","Remote","consultancy","","","","custom software","58","custom software","dev studio","",tier="Tier 3",score="54",notes="Founder/CEO Ahsan Raza publishes ahsan@marakor.com")
c5("Latent Minds","https://latentminds.ai","AI workflow consultancy: embedded consulting for agent-driven workflows, spec-driven dev","US","consultancy","","","","agent workflows; process redesign","68","agent systems","AI consulting","",tier="Tier 3",score="62",notes="Founder-led consultancy; engineering+business tracks")
c5("Workflow Alpha","https://workflowalpha.com","Applied-AI studio: agentic systems, workflow automation, AI transformation programs","US","consultancy","","","","agentic systems; workflows","68","agent systems","AI studio","",tier="Tier 3",score="62",notes="hello@workflowalpha.co published; 2-week sprints")
c5("Smart AI Workspace","https://www.smartaiworkspace.tech","Founder-led B2B AI automation: Claude/OpenAI agents, n8n agentic workflows, RAG pipelines","US","consultancy","","","","Claude agents; n8n; RAG","66","agent systems","AI automation","",tier="Tier 3",score="60",notes="Founder Tariq Osmani publishes tosmani@smartaiworkspace.tech")
c5("Sudo Sapient","https://sudosapient.com","India AI agency: audit-first AI agents for local service businesses; handover model","India","consultancy","","","","agents; local services","62","automation","AI agency","",tier="Tier 3",score="56",notes="Founder Sabari K; hello@sudosapient.com published")
c5("Fullspec Studio","","West Jordan Utah studio: AI-native products (JobMap, Cue, AnswerEng) + small agents/automations + fractional eng","West Jordan","consultancy","","","","AI products; agents; Go/TS/Python","70","agent systems","studio","",tier="Tier 3",score="62",notes="Founder Brandon Johnson; ex-Moov Financial payments infra")
c5("Paradoqx","https://paradoqx.com","Pune custom software studio: AI agents, RAG, voice agents, CRMs/ERPs, data pipelines, marketing engines","Pune","consultancy","","","","AI agents; RAG; voice; pipelines","70","agent systems","dev studio","",tier="Tier 3",score="64",notes="Founder Kedar Gaikwad publishes connect@paradoqx.com; finance-trained")
c5("DevCore Studio","","Slough UK software engineering + AI solutions: custom software, AI, mobile, Unity games","Slough","consultancy","","","","custom software; AI","58","custom software","dev studio","",tier="Tier 3",score="52",notes="Founder/CEO Ali Hamza")
c5("Arkturus Media","https://arkturus-media.com","US AI implementation consultancy for $100k-$5M businesses: audits, roadmaps, done-for-you AI","US","consultancy","","","","AI implementation; enablement","62","AI consulting","AI consulting","",tier="Tier 3",score="58",notes="Founder Kolo Bell publishes kolo@arkturus-media.com; 25 yrs EMR systems")
c5("Descry Labs","https://dbfournier33.github.io","Fort Worth solo AI/systems consultant: fixed-scope AI builds; cut $300k/yr cloud spend; 1M+ record migration","Fort Worth","consultancy","","","","AI systems; cloud; integrations","68","AI systems","consulting","",tier="Tier 3",score="62",notes="Don Fournier publishes don@descrylabs.com; Navy vet 23 yrs systems")
c5("GoodAil Consulting","","Jacksonville AI implementation consultancy: agentic workflows, prompt libraries, MCP integrations, AWS builds","Jacksonville","consultancy","","","","agentic workflows; MCP; enablement","66","agent systems","AI consulting","",tier="Tier 3",score="60",notes="Founder Benjamin Goodall; UGA MIS; Curriculum Associates AI Advisor Program")
c5("2seconds.ai","","San Diego AI solutions: 'business in one place the team can ask', automations on GPT/Zapier/Airtable/HighLevel","San Diego","consultancy","","","","AI implementation; automation","62","automation","AI consulting","",tier="Tier 3",score="58",notes="Founder Adam Wayne publishes adam@adamwayne.com")
c5("AI Systems Integration","https://aisystemsintegration.tech","Florida solo AI platform consultancy: training systems, request mgmt, AI agents, admin controls for industrial/regulated","Port St Lucie","consultancy","","","","AI agents; operational platforms","66","agent systems","AI consulting","",tier="Tier 3",score="60",notes="Founder Dean Arciero publishes dean@aisystemsintegration.tech")
c5("Kamaan AI","https://kamaan.ai","Mumbai AI-native OS for mid-sized companies: AIOS agents, RevX sales pipeline, NativeX software; ex-Aikiaa 50+ clients","Mumbai","consultancy","","","","AIOS; sales agents; custom software","70","agent systems","AI OS","",tier="Tier 2",score="64",notes="Founder/CEO Akhil L Chandna publishes akhil@kamaan.ai; Build Club Mumbai lead")
c5("AGI Automations","https://agi-automations.com","UK agency: agentic operating systems for property/marketing agencies; custom instruments","UK","consultancy","","","","agentic OS; real estate agents","62","agent systems","AI agency","",tier="Tier 3",score="58",notes="Founder Benjamin Van Dyke publishes benvandyke@agi-automations.com")
c5("Unity Impact Solutions","","Chicago AI automation for local service businesses: voice/chat/SMS agents on GoHighLevel","Chicago","consultancy","","","","voice agents; GHL; SMS","62","voice agents","AI automation","",tier="Tier 3",score="56",notes="Founder Charles Shumate; 30-yr barber + agency")
c5("AGE AI","","Founding-partner AI consultancy: agentic systems, semantic tech, custom AI integration for complex orgs","UK","consultancy","","","","agentic systems; semantic tech","64","agent systems","AI consulting","",tier="Tier 3",score="58",notes="Founding partner Luke Ijebor; healthcare/finance/legal/government")
c5("lgi.systems","https://lgi.systems","Independent consultancy designing AI-ready knowledge systems for messy real-world work","UK","consultancy","","","","knowledge systems; AI-ready orgs","62","knowledge systems","consulting","",tier="Tier 3",score="56",notes="Luke Ijebor independent consultant")
c5("AI Infinity","","Bengaluru RPA+AI consultancy (11 yrs): UiPath, ML/NLP, deep learning, training","Bengaluru","consultancy","","","","RPA; ML; training","55","automation","RPA consulting","",tier="Tier 3",score="50",notes="aiinfiniity@gmail.com published")
c5("CodeByFlo","","Seattle-area solo engineer/founder: automotive analytics, dispensary ops, edtech; Flask/Python/Flutter/AI","US","consultancy","","","","full-stack; AI integrations","60","custom software","consulting","",tier="Tier 3",score="56",notes="Founder Sebastian Flores; Xyon Software principal engineer")
c5("Harpreet Singh (automation)","","Chandigarh automation builder: n8n, AI agents, APIs, LLM workflows, marketing systems","Chandigarh","consultancy","","","","n8n; agents; marketing automation","58","automation","automation","",tier="Tier 4",score="50",notes="11+ yrs video/ads background; Meta/Google ads")
# ---------- Existing outreach targets (migrated drafts, SRC-010) ----------
c("Quadrillion Labs", website="https://quadrillion.ai", industry="Software", sub_industry="AI research agents",
  company_description="Qualia: research-agent platform; Lemma evaluates whether failed experiments rule out ideas",
  headquarters="", company_stage="startup", accelerator="Y Combinator",
  relevant_technologies="research agents; LLM evals; experiment tracking", relevant_products="Qualia platform",
  technical_fit_score="90", project_relevance_score="90", relevant_project="GroundWorks",
  internship_potential="verified_listing", internship_status="open_listings",
  careers_page="https://quadrillion.ai/", company_status="operating",
  recommended_outreach_strategy="contact_founder", priority_tier="Tier 1", overall_score="88",
  source_ids="SRC-010", research_notes="Summer 2027 engineering internship live; Agent Engineering group; drafts exist for Trenton Chang, E Chi, Ethan Sunshine, general inbox")
c("Wajo AI", website="https://wajo.ai", industry="Software", sub_industry="Action agents",
  company_description="fo: action agents for real-world tasks; hiring research intern to evaluate agent task completion",
  company_stage="startup", relevant_technologies="action agents; evaluation; traces",
  relevant_products="fo agent platform", technical_fit_score="90", project_relevance_score="90",
  relevant_project="GroundWorks", internship_potential="verified_listing",
  internship_status="open_listings", company_status="operating",
  recommended_outreach_strategy="contact_founder", priority_tier="Tier 1", overall_score="86",
  source_ids="SRC-010", research_notes="Research internship posted Oct 2026 on MIT CSAIL jobs page; Rianna Zhou contact verified")
c("Corello", website="https://corello.ai", industry="Manufacturing", sub_industry="Industrial AI",
  company_description="Sophia: AI assistant for manufacturers; integrates years of scattered records into usable answers",
  company_stage="startup", relevant_technologies="data integration; document AI; CRM pipelines",
  relevant_products="Sophia assistant", technical_fit_score="80", project_relevance_score="80",
  relevant_project="Mega Service Solutions pipelines", internship_potential="speculative",
  internship_status="speculative_outreach", company_status="operating",
  recommended_outreach_strategy="contact_founder", priority_tier="Tier 2", overall_score="78",
  source_ids="SRC-010", research_notes="Founding engineer role published on MIT CSAIL jobs page; speculative intern inquiry; Carlos Maiguel verified")
c("Circleback", website="https://circleback.ai", industry="Software", sub_industry="Meeting AI",
  company_description="AI meeting assistant with folders, API, MCP, and CLI surfaces",
  company_stage="startup", accelerator="Y Combinator", relevant_technologies="meeting AI; API; MCP",
  relevant_products="meeting platform", technical_fit_score="80", project_relevance_score="80",
  relevant_project="QuantHQ API/MCP/CLI surfaces", internship_potential="verified_listing",
  internship_status="open_listings", company_status="operating",
  recommended_outreach_strategy="contact_founder", priority_tier="Tier 1", overall_score="80",
  source_ids="SRC-010", research_notes="Summer 2027 SWE internship live; Kevin Jacyna email publicly listed (deliverability unconfirmed)")
c("CTGT", website="https://www.ctgt.ai", industry="Software", sub_industry="Agentic compliance",
  company_description="Agentic compliance platform; Policy Engine; Concordance research on agent consistency",
  company_stage="startup", accelerator="Y Combinator", relevant_technologies="compliance AI; agent evals; policy engine",
  relevant_products="Policy Engine", technical_fit_score="95", project_relevance_score="95",
  relevant_project="GroundWorks", internship_potential="verified_listing",
  internship_status="open_listings", company_status="operating",
  recommended_outreach_strategy="contact_founder", priority_tier="Tier 1", overall_score="90",
  source_ids="SRC-010", research_notes="Summer 2027 SWE internship live (YC jobs); Cyril Gorlla verified; >200 applicants noted")
c("Pure", website="https://pure.com", industry="Consumer", sub_industry="Precious metals marketplace",
  company_description="Visible-price order-book marketplace for precious metals",
  company_stage="startup", accelerator="Y Combinator", relevant_technologies="marketplace; order book; pricing",
  relevant_products="metals marketplace", technical_fit_score="75", project_relevance_score="75",
  relevant_project="QuantHQ market-data work", internship_potential="verified_listing",
  internship_status="open_listings", company_status="operating",
  recommended_outreach_strategy="contact_founder", priority_tier="Tier 1", overall_score="78",
  source_ids="SRC-010", research_notes="Summer 2027 product engineering internship live; Trey Benedict verified; visa terms need clarification")

with open("company_research.csv","w",newline="",encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=COLS)
    w.writeheader()
    for r in R:
        w.writerow(r)
print("wrote", len(R), "companies")
