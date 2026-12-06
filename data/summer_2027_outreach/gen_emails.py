#!/usr/bin/env python3
"""Generate outreach_emails.csv, personalized drafts for batch-1 contacts.

Every email references a real, verified company fact and a real project from
the candidate profile. Nothing is sent by this script; status stays not_sent.
"""
import csv

SIG = ("\n\nBest,\nShubh Jain\n"
       "UIUC Computer Science (Class of 2028) | shubhj3@illinois.edu\n"
       "Portfolio: https://infoshubhjain.github.io/ | "
       "LinkedIn: https://www.linkedin.com/in/infoshubhjain/ | "
       "GitHub: https://github.com/infoshubhjain")

# fields: contact_id, company_name, person_name, channel, to, subject, body, hook_src, opp_type
E = []
def e(contact_id, company, person, channel, to, subject, body, hook_src, opp="speculative"):
    E.append(dict(contact_id=contact_id, company_name=company, person_name=person,
                  channel=channel, to=to, subject=subject,
                  complete_email=body.rstrip() + SIG,
                  personalization_source_url=hook_src, opportunity_type=opp))

GW = "https://openreview.net/forum?id=AB5kRc0EkX"

# ============ MIGRATED EXISTING DRAFTS (SRC-010) ============
e("CT-0056","Quadrillion Labs","Trenton Chang","email","ctrenton@umich.edu",
  "A question about evaluating research agents",
  """Hi Trenton,

Your question about what it means for an agent to actually do research caught my attention. In GroundWorks, our UIUC team found that agents can finish the original task but fail after a plausible change to the conversation or a tool result. I ran evaluations and analyzed cases where their account of what happened no longer matched the evidence.

I'm interested in Quadrillion's Summer 2027 engineering internship. Lemma seems to face a harder version of the same problem: an agent needs to decide whether a failed experiment rules out an idea or whether the experiment itself went wrong. How does your team evaluate that distinction? I'd enjoy talking about it and, if there's a fit, contributing to the engineering work this summer.

GroundWorks: https://openreview.net/forum?id=AB5kRc0EkX""",
  "https://www.linkedin.com/in/trenton-chang","formal_internship")

e("CT-0057","Wajo AI","Rianna Zhou","email","rianna@wajo.ai",
  "Testing when fo says it finished a task",
  """Hi Rianna,

Your post about action agents needing a different kind of evaluation stuck with me. A call getting answered or a browser flow reaching the last page doesn't necessarily mean the user's task was done correctly. That's the failure mode I worked on in GroundWorks at UIUC: we changed requirements or tool outcomes mid-conversation, then checked the agent's claims against the recorded evidence. I ran the evaluations and analyzed the failures across five agents.

Your internship post asks someone to run fo, read traces, make a change, and check whether the improvement holds up. That's exactly the cycle I want to work on. I'm a CS student rather than a PhD student, but I can show you the evaluation work I've done. Are you still considering applicants for this role?

Paper: https://openreview.net/forum?id=AB5kRc0EkX""",
  "https://www.linkedin.com/in/ruohua","formal_internship")

e("CT-0058","Corello","Carlos Maiguel","email","carlos.maiguel@corello.ai",
  "Corello's scattered-data problem and a summer internship",
  """Hi Carlos,

Your conversation about manufacturers having years of data but much of the useful know-how still living in people's heads caught my attention. The integration problem felt familiar. At MegaSVS, I help build Python pipelines to move more than 1,000 HubSpot and PandaDoc records into a Supabase-backed CRM. The hard part is making data from different sources usable together without losing what each record means.

I saw Corello's founding engineer role, but I'm still a UIUC CS student. Would you consider a Summer 2027 intern to help with integrations, data quality, or testing what Sophia can reliably answer from a manufacturer's records? I'd be glad to share my work.""",
  "https://thecorridor.coqui.vc/episodes/c-014-carlos-maiguel","speculative")

e("CT-0059","Circleback","Kevin Jacyna","email","kevin@circleback.ai",
  "Circleback folders and the Summer 2027 internship",
  """Hi Kevin,

I saw Circleback's recent release of folders across the app, API, MCP, and CLI. The part I find interesting is keeping one sharing rule consistent whether someone moves a meeting in the UI or an agent updates it through MCP. I have worked on similar interface boundaries: at QuantHQ, I exposed a Python research engine through CLI, HTTP, and MCP, with 1,009 tests across the system.

I'm a UIUC CS student applying for your Summer 2027 software engineering internship. I would be excited to work on the API and product foundations behind features like folders and search. My resume is attached; if you think my background fits, I would appreciate a chance to speak with the team.""",
  "https://circleback.ai/releases/folders","formal_internship")

e("CT-0060","CTGT","Cyril Gorlla","email","cyril@ctgt.ai",
  "Your Concordance finding and a Summer 2027 internship",
  """Hi Cyril,

I read your Concordance write-up. The detail that stuck with me was that the model gave the same answer to identical requests, but changing upload IDs upstream still changed which obligations the pipeline recorded. It is a useful reminder that an AI system can fail outside the model call.

I worked on a related problem in GroundWorks at UIUC. We changed requirements and tool outcomes during multi-turn tasks, then checked agents' claims against what actually happened. I helped run and analyze the evaluations across five agents and 1,040 paired scenarios.

I'm a UIUC CS student interested in CTGT's Summer 2027 software engineering internship. I'd like to work on the testing and infrastructure around the Policy Engine. Is there someone on the team I could speak with about the role? I've linked the paper and my work below.

GroundWorks: https://openreview.net/forum?id=AB5kRc0EkX""",
  "https://www.ctgt.ai/research/concordance","formal_internship")

e("CT-0061","Pure","Trey Benedict","email","trey@collectpure.com",
  "Pure's order book and the Summer 2027 product internship",
  """Hi Trey,

I saw your post about bringing visible prices and an order-book-style marketplace to precious metals. That is a much harder product problem than just putting listings online: a buyer has to trust the price, the item, and the handoff after the trade.

I'm a UIUC CS student applying for Pure's Summer 2027 product engineering internship. At QuantHQ, I built Python research tools for market data and caught survivorship conditioning that made a backtest look better than it was. At MegaSVS, I'm working on Python data migration into a Supabase-backed CRM. I'd be interested in the backend and data-integrity work behind Pure's pricing, seller tools, or order flows.

I plan to apply through YC as well. Would you be open to a brief conversation about what the engineering team wants an intern to own this summer?""",
  "https://www.ycombinator.com/companies/pure","formal_internship")

e("CT-0062","Quadrillion Labs","E Chi","x_dm","https://x.com/echinaceous",
  "GroundWorks researcher interested in Qualia's agent engineering internship",
  """Hi E, I'm a UIUC CS student applying for Quadrillion's Summer 2027 engineering internship. Your move from research on language models for trading to building Qualia stood out to me because my own work has crossed financial backtesting and agent evaluation.

At QuantHQ, I reran a 6,788-signal backtest after finding survivorship conditioning behind an apparent edge. In GroundWorks, I helped implement and run 1,040 paired evaluations to test whether agents' claims matched changing task and tool evidence. Qualia's focus on traceable research results is the part of the product I most want to help build.

Your site directs applicants to the careers page, and I'm using that route. If you're open to it, I'd appreciate a brief conversation about what the agent engineering team needs from an intern.

https://infoshubhjain.github.io/""",
  "https://x.com/echinaceous","formal_internship")

e("CT-0063","Quadrillion Labs","Ethan Sunshine","linkedin_message","https://www.linkedin.com/in/ethansunshine",
  "Research workflows at Quadrillion",
  """Hi Ethan,

Your description of Qualia evolving from a notebook tool into a command center for many agents caught my attention. I've worked on both sides of that problem: Python research pipelines at QuantHQ and GroundWorks, where we tested whether agents kept their claims grounded when tasks or tool results changed.

I'm a UIUC CS student applying for Quadrillion's Summer 2027 engineering internship. I'm curious what has been hardest about making research workflows dependable as Qualia grew. If you're open to a short conversation, I'd appreciate hearing how the engineering team approaches it.

https://infoshubhjain.github.io/""",
  "https://www.linkedin.com/in/ethansunshine","formal_internship")

e("CT-0064","Quadrillion Labs","Quadrillion team","email","hello@quadrillion.io",
  "Summer 2027 engineering internship | GroundWorks and Python research tools",
  """Hi Quadrillion team,

I'm a UIUC CS student applying for your Summer 2027 software engineering internship, especially the Agent Engineering group. I helped implement and run GroundWorks, a study of agent behavior across 1,040 paired multi-turn evaluations. I also built Python research tooling at QuantHQ and local code-retrieval tools in Mnemostack.

What interests me about Qualia is making long-running experiments reliable. Your recent releases added experiment graphs and agent-built dashboards; I care about whether the conclusions shown there can be traced back to what the agents actually ran. I'm preparing my application through your careers page, and I've attached my resume. If there's someone on Agent Engineering I should speak with, I'd appreciate an introduction.""",
  "https://quadrillion.ai/changelog","formal_internship")

# ============ NON-YC AI EVAL / INFRA FOUNDERS ============
e("CT-0046","Patronus AI","Anand Kannappan","linkedin_message","https://www.linkedin.com/in/anandnkannappan",
  "GroundWorks evals work and Patronus's simulation environments",
  """Hi Anand,

I read about Patronus's move from static eval datasets toward dynamic simulation environments for agents. That's the direction I've been working in from the other side: in GroundWorks at UIUC, we built 30 perturbation operators that change requirements and tool outcomes mid-task, then ran 1,040 paired evaluations across five agents to check whether agents' claims still matched the recorded evidence. We found a 47% average failure rate on perturbed scenarios, and I'm a fourth author on the paper submitted to ICLR 2027.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Your Digital World Model work is the closest thing I've seen to what we were approximating with perturbations. If you're open to it, I'd love to hear how the eval/simulation team thinks about failure coverage.""",
  "https://www.patronus.ai/company")

e("CT-0047","Raindrop","Zubin Singh Koticha","linkedin_message","https://www.linkedin.com/in/zkoticha",
  "Agent failure detection and GroundWorks perturbation evals",
  """Hi Zubin,

Raindrop Simulations replaying production traffic against agent changes is a great framing for the problem I worked on in GroundWorks at UIUC: we systematically perturbed multi-turn agent tasks (changed requirements, tool outcomes, and evidence mid-conversation) and measured whether agents' final claims still matched what actually happened. Across 1,040 paired evaluations and five agents, the average failure rate on perturbed scenarios was 47%. The paper is submitted to ICLR 2027 and I'm a fourth author.

I'm a UIUC CS student (Class of 2028) looking at Summer 2027 engineering roles. I'm curious how you think about eval coverage vs. production anomaly detection as complementary signals. Would you be open to a short chat?""",
  "https://www.raindrop.ai/blog/series-a/")

e("CT-0048","Confident AI","Jeffrey Ip","linkedin_message","https://www.linkedin.com/in/jeffreyipp",
  "DeepEval metrics and perturbation-based agent evals",
  """Hi Jeffrey,

DeepEval growing to millions of monthly eval runs is impressive, and your CI/CD angle is exactly where evals need to live. I'm a UIUC CS student who worked on GroundWorks, a study of agent reliability under perturbation: 30 operators that mutate requirements, tool outputs, and conversation state mid-task, 1,040 paired evaluations across five agents, ~47% average failure on perturbed scenarios. I'm a fourth author on the ICLR 2027 submission.

I'm exploring Summer 2027 engineering internships and Confident AI's agent evals (multi-agent, MCP, voice) are the closest product match to my work. Would you be open to a brief conversation about what the team is hiring for?""",
  "https://www.ycombinator.com/companies/confident-ai")

e("CT-0049","Braintrust","Ankur Goyal","linkedin_message","https://www.linkedin.com/in/ankrgyl",
  "Eval-driven development and GroundWorks agent evaluation",
  """Hi Ankur,

Your First Round interview point about evals being how teams avoid shipping regressions stuck with me, because that's exactly what we measured in GroundWorks at UIUC: agents that pass the original task but fail after a plausible mid-task perturbation. We built 30 perturbation operators and ran 1,040 paired evaluations across five agents; the paper is submitted to ICLR 2027 and I'm a fourth author.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering roles. Braintrust's evals-plus-observability loop is the product philosophy closest to my research. If you're open to it, I'd enjoy a short conversation about where the team sees the biggest eval gaps for agents.""",
  "https://review.firstround.com/podcast/what-braintrust-got-right-about-product-market-fit/")

e("CT-0050","OpenRouter","Alex Atallah","linkedin_message","https://www.linkedin.com/in/alexatallah",
  "LLM routing infrastructure and a cost-governance proxy I built",
  """Hi Alex,

OpenRouter processing trillions of tokens weekly across hundreds of models is a wild scale for a company that started as "a platform to aggregate LLMs." I built Meter, a FastAPI LLM cost-governance proxy: reservation/ledger system, SSE parsing, circuit breaker, security audit, Docker + GitHub Actions. Routing, fallback, and per-request cost accounting are exactly the layer I spent a semester hardening.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Now that OpenRouter is part of Stripe, I'm curious whether engineering roles route through Stripe's org or if there's still a standalone team to talk to. Either way, I'd love to hear how you think about reliability at the routing layer.""",
  "https://research.contrary.com/report/openrouter")

e("CT-0052","LiteLLM (Berri AI)","Krrish Dholakia","email","krrish@berri.ai",
  "Meter proxy and LiteLLM's gateway controls",
  """Hi Krrish,

Your YC page mentions krrish@berri.ai for provider integrations, so I'm writing here directly. I built Meter, a FastAPI LLM cost-governance proxy with a reservation/ledger system, SSE parsing, circuit breaker, and a security audit, essentially the same problem LiteLLM's gateway solves (cost tracking, guardrails, load balancing across 140+ providers) at smaller scope. Reading LiteLLM's architecture was genuinely useful when I designed the reservation flow.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would the Berri AI team consider a student engineer this summer? Happy to share the Meter codebase and tests.""",
  "https://www.ycombinator.com/companies/litellm")

e("CT-0053","Factory","Matan Grinberg","linkedin_message","https://www.linkedin.com/in/matan-grinberg",
  "Coding agents and the retrieval layer I built",
  """Hi Matan,

Factory's Droids owning planning through shipping is the agentic SDLC direction I've been building tooling for. My most relevant project is Mnemostack: dependency-aware code retrieval using tree-sitter parsing, FAISS HNSW vector search, SQLite FTS5/BM25, reciprocal-rank fusion, and two-hop call-graph BFS, eight MCP tools, 150+ tests. It's the retrieval/context layer a coding agent needs before it can safely edit a large repo.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. With Factory at ~$5B and hiring across research and product, I'd love to know whether there's a path for a student engineer on the agent infra side.""",
  "https://factory.ai")

e("CT-0054","Cognition","Scott Wu","linkedin_message","https://www.linkedin.com/in/scott-wu-8b94ab96",
  "Devin's intern pipeline and code retrieval work",
  """Hi Scott,

Cognition's claim that Devin's team works with ~5 Devins each is the kind of dogfooding I want to build toward. My relevant work is Mnemostack, a dependency-aware code-retrieval system (tree-sitter, FAISS HNSW, BM25 fusion, call-graph BFS, MCP tools, 150+ tests), the layer that gives an agent accurate context before it writes code.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. I know Cognition hires primarily through formal channels, so I'll also apply through careers, but if there's any path for a student engineer on Devin's infra or evals side, I'd be grateful for a pointer.""",
  "https://cognition.ai")

e("CT-0055","Galileo","Vikram Chatterji","linkedin_message","https://www.linkedin.com/in/vikram-chatterji",
  "GroundWorks agent evals and Galileo's eval platform",
  """Hi Vikram,

Congrats on the Cisco outcome. Galileo's eval/observability platform reaching that scale validates the category. My work sits right in it: GroundWorks at UIUC is a perturbation-based agent evaluation study: 30 operators mutating requirements and tool outcomes mid-task, 1,040 paired evaluations across five agents, ~47% failure on perturbed scenarios, ICLR 2027 submission (fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering roles. Now that Galileo is part of Cisco, I'm curious whether eval engineering roles route through Cisco careers or if the Galileo team still hires independently. Either way I'd love to connect.""",
  "https://galileo.ai/about")

# ============ UIUC × YC FOUNDERS ============
e("CT-0001","Driver","Adam Tilton","linkedin_message","https://www.linkedin.com/in/adamktilton/",
  "Codebase context and the retrieval system I built",
  """Hi Adam,

Driver's bet that codebase context is the bottleneck for coding agents matches what I ran into building Mnemostack: a dependency-aware code-retrieval system using tree-sitter parsing, FAISS HNSW vector search, SQLite FTS5/BM25, reciprocal-rank fusion, and two-hop call-graph BFS, exposed as eight MCP tools with 150+ tests. The hard part wasn't embeddings; it was keeping retrieval precise enough that an agent's edits stayed grounded.

I'm a UIUC CS student (Class of 2028), and Driver was on my list precisely because we work on the same layer from different angles. Would you be open to a short chat about what the team's hiring plans look like for Summer 2027?""",
  "https://www.driver.ai")

e("CT-0002","GovGuard","Aditya Sabharwal","linkedin_message","https://www.linkedin.com/in/aditya-sabharwal-a2454a1ab/",
  "FOIA automation and the data pipelines I built at MegaSVS",
  """Hi Aditya,

GovGuard starting with FOIA is a sharp wedge. It's a workflow where the document handling is genuinely hard, not just the LLM call. At Mega Service Solutions I've been building Python pipelines migrating 1,000+ HubSpot CRM records into a Supabase-backed CRM: field mappings, validation rules, exception reporting. The lesson that transfers to FOIA is that the pipeline's reliability matters more than the model's cleverness.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would the GovGuard team consider a student engineer this summer?""",
  "https://govguard.com")

e("CT-0004","Respan","Andy Li","linkedin_message","https://www.linkedin.com/in/hanheli/",
  "AI-agent observability and the Meter proxy I built",
  """Hi Andy,

Respan's "self-driving observability, evals, and gateway for AI agents" is almost exactly the layer I've been building toward. My project Meter is a FastAPI LLM cost-governance proxy: reservation/ledger system, SSE parsing, circuit breaker, security audit, Docker + GitHub Actions. I also worked on GroundWorks at UIUC, a perturbation-based agent evaluation study (1,040 paired evals, ~47% failure on perturbed scenarios, ICLR 2027 submission).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Respan is the closest product match to my projects that I've found. Would you be open to a short conversation?""",
  "https://respan.ai")

e("CT-0005","Signadot","Arjun Iyer","linkedin_message","https://www.linkedin.com/in/arjun-iyer-916332/",
  "Agent validation infra and GroundWorks perturbation evals",
  """Hi Arjun,

Signadot's validation infrastructure for AI agents is the category I keep circling. In GroundWorks at UIUC we built 30 perturbation operators that mutate requirements, tool outcomes, and conversation state mid-task, then ran 1,040 paired evaluations across five agents, ~47% average failure on perturbed scenarios, ICLR 2027 submission (fourth author). The finding that matters for validation infra: agents pass the original task but fail after plausible mid-task changes.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Is Signadot hiring interns this summer, and is there someone on the agent-validation side I should talk to?""",
  "https://www.signadot.com")

e("CT-0006","Refresh","Christopher Settles","linkedin_message","https://www.linkedin.com/in/christopher-settles/",
  "Training gyms for SWE agents and eval work",
  """Hi Christopher,

Refresh building training environments for software-engineering agents is a great bet: environments are where evals become training signal. My relevant work is GroundWorks at UIUC: 30 perturbation operators that change requirements and tool outcomes mid-task, 1,040 paired evaluations across five agents, ~47% failure on perturbed scenarios (ICLR 2027 submission, fourth author). I also built RecallRush, an adaptive study app with Bayesian-style difficulty adaptation, so the learn-from-failure loop is familiar territory.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering roles. Would Refresh consider a student engineer this summer?""",
  "https://www.refresh.dev")

e("CT-0007","StableBrowse","Deepit Shah","linkedin_message","https://www.linkedin.com/in/deepit-shah/",
  "Frontier-lab data/evals and GroundWorks",
  """Hi Deepit,

StableBrowse helping frontier labs build better models is the kind of unglamorous data-and-eval work that's actually decisive. My closest experience is GroundWorks at UIUC: perturbation-based agent evaluation: 30 operators mutating requirements and tool outcomes mid-task, 1,040 paired evals across five agents, ~47% failure rate on perturbed scenarios, ICLR 2027 submission (fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. If StableBrowse is hiring this summer, I'd love to hear what kind of eval/data work the team needs.""",
  "https://stablebrowse.ai")

e("CT-0008","Mod AI","Evan Meyer","linkedin_message","https://www.linkedin.com/in/evanameyer/",
  "AP automation and the CRM data migration I lead",
  """Hi Evan,

Mod AI automating invoice/AP processing is a data-pipeline problem before it's an AI problem. Invoices arrive in every format imaginable and the extraction has to be reliable. At Mega Service Solutions I lead three engineers migrating 1,000+ HubSpot CRM records into a Supabase-backed CRM: field mappings, validation, exception reporting. Same muscle: making messy real-world records usable by a system.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Mod AI consider a student engineer this summer?""",
  "https://usemod.ai")

e("CT-0010","Bluejay","Faraz Siddiqi","linkedin_message","https://www.linkedin.com/in/farazmsiddiqi/",
  "Voice/chat agent testing and GroundWorks evals",
  """Hi Faraz,

Bluejay testing voice and chat agents is the agent-QA category I know best from research. In GroundWorks at UIUC we built perturbation-based evaluations for agents: 30 operators that mutate requirements, tool outcomes, and conversation state mid-task; 1,040 paired evaluations across five agents; ~47% failure on perturbed scenarios; ICLR 2027 submission (fourth author). Voice agents add the audio layer, but the "does the agent's claim match what happened" problem is identical.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Bluejay consider a student engineer this summer?""",
  "https://getbluejay.ai")

e("CT-0011","BlueHill Payments","Himanshu Minocha","linkedin_message","https://www.linkedin.com/in/himanshu-m-2a8329ab/",
  "Payments SaaS and full-stack product work",
  """Hi Himanshu,

BlueHill consolidating client management, communication, and payments for agencies is a real full-stack SaaS problem. My background is product engineering: RecallRush (Next.js/TypeScript/Supabase adaptive study app where I managed five student developers), ScrollEat (React Native/Expo + FastAPI + PostgreSQL), and a FastAPI LLM cost-governance proxy called Meter with 1,009-test-scale rigor at QuantHQ.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would BlueHill consider a student engineer this summer?""",
  "https://www.usebluehill.com")

e("CT-0012","Omnara","Ishaan Sehgal","linkedin_message","https://www.linkedin.com/in/ishaan-sehgal/",
  "Agent control plane and MCP tooling",
  """Hi Ishaan,

Omnara as the control plane for coding agents is infrastructure I find genuinely interesting: someone has to own session state, permissions, and observability across agents. I built Mnemostack, a code-retrieval system exposed as eight MCP tools (tree-sitter parsing, FAISS HNSW, BM25 fusion, call-graph BFS; 150+ tests), and Meter, a FastAPI LLM cost-governance proxy with reservation/ledger accounting. Both are the kind of agent-facing plumbing a control plane needs.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Omnara consider a student engineer this summer?""",
  "https://omnara.com")

e("CT-0013","Kastle","Nitish Poddar","linkedin_message","https://www.linkedin.com/in/nitish-poddar/",
  "Mortgage agents and reliable document workflows",
  """Hi Nitish,

Kastle putting agents on mortgage servicing is a domain where a wrong answer has real cost, which is why the workflow reliability matters more than the model. My relevant experience: at MegaSVS I lead migration of 1,000+ HubSpot records into a Supabase-backed CRM with validation and exception reporting; and in GroundWorks at UIUC I studied how agents' claims drift from recorded evidence under perturbation (1,040 paired evals, ICLR 2027 submission).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Kastle consider a student engineer this summer?""",
  "https://kastle.ai")

e("CT-0015","Memoir","Maanav Agrawal","linkedin_message","https://www.linkedin.com/in/maanav-agrawal/",
  "Marketing agents and multi-agent backends",
  """Hi Maanav,

Memoir generating campaigns from what a team ships is a nice closed loop: the product improves as the customer's output grows. My relevant build is an adaptive learning platform with a seven-agent FastAPI backend (Bayesian Knowledge Tracing, OpenAI API, Supabase/Postgres, deployed on Cloud Run + Vercel). Orchestrating multiple LLM agents with distinct roles and shared state is the same pattern, different domain.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Memoir consider a student engineer this summer?""",
  "https://www.trymemoir.ai")

e("CT-0016","Origin","Malhar Bhide","linkedin_message","https://www.linkedin.com/in/malhar-bhide-9002791a7/",
  "Cancer-therapeutics data platform and research pipelines",
  """Hi Malhar,

Origin applying AI to cancer therapeutics is the kind of data-heavy problem where pipeline rigor decides whether the model learns anything real. My relevant work is Alpha Engine at QuantHQ: a deterministic multi-asset research engine: 22 analyzers, 25+ data sources, no-lookahead backtesting, CLI/HTTP/MCP interfaces, 1,009 tests. The discipline of never letting future data leak into a decision is the same discipline therapeutic data needs.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Origin consider a student engineer this summer?""",
  "https://origin.bio")

e("CT-0018","AgentPhone","Manav Modi","linkedin_message","https://www.linkedin.com/in/manav2modi/",
  "Phone infrastructure for agents and Meter's agent-facing proxy",
  """Hi Manav,

AgentPhone giving agents real phone numbers is a reminder that agent infrastructure is mostly unglamorous plumbing, telephony, auth, billing, reliability. I built Meter, a FastAPI LLM cost-governance proxy with reservation/ledger accounting, SSE parsing, circuit breaker, and security audit (Docker + GitHub Actions). It's the same genre: a boring, correct layer that agents depend on.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would AgentPhone consider a student engineer this summer?""",
  "https://agentphone.ai")

e("CT-0019","Aemon","Ray Xu","linkedin_message","https://www.linkedin.com/in/yifei-ray-xu/",
  "Forward-deployed AI engineering and research background",
  """Hi Ray,

Aemon's forward-deployed AI research engineer model is interesting because it keeps the engineer close to the customer's actual failure modes. My background is research-adjacent engineering: GroundWorks at UIUC (agent perturbation evals, 1,040 paired evaluations, ICLR 2027 submission, fourth author), plus shipped full-stack systems at MegaSVS and through independent projects.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering roles. Would Aemon consider a student engineer this summer?""",
  "https://aemon.ai")

e("CT-0020","Parrot","Liam McBride","linkedin_message","https://www.linkedin.com/in/ljmcb/",
  "Vertical AI agents and full-stack product work",
  """Hi Liam,

Parrot bringing an agentic OS to auto repair is vertical AI done right: pick a workflow with real money attached and own it end to end. My product-engineering background is ScrollEat, a React Native/Expo + FastAPI + PostgreSQL app with recommendation scoring, group voting, and SQLAlchemy/Alembic migrations, plus RecallRush where I PM'd five student developers on a Next.js/Supabase adaptive study app.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Parrot consider a student engineer this summer?""",
  "https://www.useparrot.com")

e("CT-0021","Rudus","Rishi Pankhaniya","linkedin_message","https://www.linkedin.com/in/rishi-pankhaniya-b69649183/",
  "AI takeoffs and document-extraction pipelines",
  """Hi Rishi,

Rudus automating concrete takeoffs is a document-understanding problem with zero tolerance for quiet errors. A missed rebar spec is a real cost. My relevant experience is building Python data pipelines at MegaSVS (1,000+ CRM records migrated with validation and exception reporting) and Alpha Engine at QuantHQ, where deterministic analyzers over 25+ data sources needed the same "no silent wrong answers" discipline.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Rudus consider a student engineer this summer?""",
  "https://rudus.ai")

e("CT-0022","Tinfoil","Tanya Verma","linkedin_message","https://www.linkedin.com/in/tanya-verma-130a23124/",
  "Encrypted inference and the security work in Meter",
  """Hi Tanya,

Tinfoil's verifiable-privacy approach to AI inference is the security layer the whole industry will need. My relevant project is Meter, a FastAPI LLM cost-governance proxy where I implemented a reservation/ledger system, SSE parsing, circuit breaker, and a security audit, with Docker + GitHub Actions throughout. The unsexy version of "trustworthy AI infra" is exactly the kind of work I like.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Tinfoil consider a student engineer this summer?""",
  "https://tinfoil.sh")

e("CT-0023","pap!","Weijie Wang","linkedin_message","https://www.linkedin.com/in/wjwang2/",
  "Consumer agents and the app I shipped",
  """Hi Weijie,

pap! having agents earn consumers money is a fun inversion of the usual agent story: the agent's value is measured in dollars saved, not tasks completed. My shipped consumer-facing work is ScrollEat, a React Native/Expo app with a Python/FastAPI backend, PostgreSQL, recommendation filters, and group voting; and RecallRush, a Next.js/Supabase adaptive study app I project-managed.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would pap! consider a student engineer this summer?""",
  "https://joinpap.com")

e("CT-0024","MochaCare","Pranav Uppiliappan","linkedin_message","https://www.linkedin.com/in/pranav-uppiliappan/",
  "Care-management agents and agent workflow design",
  """Hi Pranav,

MochaCare's agentic care management is a domain where agent reliability is a care-quality issue, not just a metric. My closest work is GroundWorks at UIUC: we studied how agents' claims drift from recorded evidence when requirements and tool outcomes change mid-task: 30 perturbation operators, 1,040 paired evaluations across five agents, ~47% failure on perturbed scenarios, ICLR 2027 submission (fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would MochaCare consider a student engineer this summer?""",
  "https://www.mochacare.com")

e("CT-0025","Panacea","Yaman Ziadeh","linkedin_message","https://www.linkedin.com/in/yaman-ziadeh/",
  "FDA regulatory AI and document pipelines",
  """Hi Yaman,

Panacea making FDA regulatory work AI-native is a document-understanding problem with compliance stakes, the kind where an incorrect extraction can matter years later. My relevant experience: Python data pipelines at MegaSVS (1,000+ records, validation, exception reporting) and document-adjacent agent work in GroundWorks at UIUC (ICLR 2027 submission, fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Panacea consider a student engineer this summer?""",
  "https://withpanacea.com")

e("CT-0026","Avea Robotics","Vikram Vadrevu","linkedin_message","https://www.linkedin.com/in/vikramvadrevu/",
  "Human-in-the-loop robots and applied CV",
  """Hi Vikram,

Avea keeping humans in the loop for industrial tasks is the pragmatic version of robotics AI: the model proposes, the human disposes, and the telemetry improves both. My CV-adjacent work is AstraSign, a real-time ASL/speech translator using React/TypeScript, FastAPI, MediaPipe, TensorFlow.js, Whisper, and Gemini, plus Llama Naturals/REVAMP, a DistilBERT compliance classifier across 15 FDA/FTC categories.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Avea consider a student engineer this summer?""",
  "https://www.avearobotics.com")

e("CT-0027","Mbodi AI","Xavier Chi","linkedin_message","https://www.linkedin.com/in/xavierchi/",
  "Robot learning and applied CV work",
  """Hi Xavier,

Mbodi's robots learning to operate like humans is imitation learning plus a lot of unglamorous data plumbing. My applied ML work includes AstraSign (real-time ASL/speech translation: MediaPipe, TensorFlow.js, Whisper, Gemini, ElevenLabs) and Llama Naturals/REVAMP (DistilBERT compliance classifier, 15 FDA/FTC categories). Both are "make a model reliable on real inputs" problems.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Mbodi consider a student engineer this summer?""",
  "https://www.mbodi.ai")

e("CT-0028","Kaigo Health","Kazuki Shin","linkedin_message","https://www.linkedin.com/in/kazuki-shin/",
  "AI outpatient care and agent workflows",
  """Hi Kazuki,

Kaigo's care agents handling outreach and monitoring for older adults is agentic AI where the cost of a wrong action is a missed appointment or worse. My closest work is GroundWorks at UIUC: perturbation-based agent evaluation, where agents that finish the original task but fail after plausible mid-task changes (1,040 paired evals, ~47% failure, ICLR 2027 submission, fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Kaigo consider a student engineer this summer?""",
  "https://www.kaigohealth.ai")

e("CT-0029","Mesh","Saurabh Nangia","linkedin_message","https://www.linkedin.com/in/saurabhnangia/",
  "Performance-management SaaS and full-stack background",
  """Hi Saurabh,

Mesh fitting performance management to how teams actually work is a product-design problem as much as an engineering one. My full-stack background: RecallRush (Next.js/TypeScript/Supabase adaptive study app, five student developers PM'd), ScrollEat (React Native/Expo + FastAPI + PostgreSQL), and a FastAPI LLM proxy with reservation/ledger accounting at QuantHQ.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Mesh consider a student engineer this summer?""",
  "https://mesh.ai")

e("CT-0030","Kamion","Berkay Adlim","linkedin_message","https://www.linkedin.com/in/badlim/",
  "Freight marketplace and data-pipeline experience",
  """Hi Berkay,

Kamion being the Uber for trucks in Turkey is a two-sided marketplace with brutal data and logistics constraints: matching empty trucks to loads across a country is a pipeline problem before it's an app problem. My relevant experience is Python data pipelines at MegaSVS (1,000+ records migrated with validation and exception reporting) and Alpha Engine's 25+ data-source ingestion at QuantHQ.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Kamion consider a student engineer this summer?""",
  "https://www.kamion.co")

e("CT-0031","Loop Health","Ryan Singh","linkedin_message","https://www.linkedin.com/in/ryanpreetsingh/",
  "Insurtech platform and backend experience",
  """Hi Ryan,

Loop Health's technology-first insurance for Indian employees is a backend-heavy insurtech problem: policy data, claims, integrations. My backend experience: FastAPI services (Meter LLM proxy, adaptive-learning platform with seven-agent orchestration, Supabase/Postgres data layer) and Python pipeline work at MegaSVS.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Loop Health consider a student engineer this summer?""",
  "https://www.loophealth.com")

e("CT-0032","Vena Vitals","Josh Kim","linkedin_message","https://www.linkedin.com/in/joshkim599/",
  "Continuous BP wearable and applied CV/sensor work",
  """Hi Josh,

Vena Vitals putting clinical-grade BP monitoring in a wearable sticker is a sensor-fusion problem, where the hard part is extracting a reliable signal from noisy physiology. My applied ML work is AstraSign (real-time ASL/speech translation with MediaPipe, TensorFlow.js, Whisper, Gemini) and a DistilBERT compliance classifier across 15 FDA/FTC categories at Llama Naturals.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Vena Vitals consider a student engineer this summer?""",
  "https://venavitals.com")

e("CT-0034","Clad Labs","Kevin Le","linkedin_message","https://www.linkedin.com/in/lekevin2/",
  "AI coding IDE and the retrieval layer I built",
  """Hi Kevin,

Clad Labs' Chad IDE is the AI-coding-editor bet I find most interesting as a fellow UIUC CS student: the IDE is where agent context either works or doesn't. My most relevant project is Mnemostack: dependency-aware code retrieval using tree-sitter, FAISS HNSW, SQLite FTS5/BM25, reciprocal-rank fusion, and two-hop call-graph BFS, exposed as eight MCP tools with 150+ tests. It's literally the retrieval layer an AI IDE needs.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Clad Labs consider a student engineer this summer? I'd love to compare notes on what retrieval quality actually requires.""",
  "https://cladlabs.ai")

e("CT-0035","FullSeam","Thomas Dowling","linkedin_message","https://www.linkedin.com/in/thomas-dowling-2a3aabb7/",
  "Accounting agents and reliable document workflows",
  """Hi Thomas,

FullSeam putting agents on corporate accounting is a domain where "mostly right" isn't good enough. A miscategorized invoice or a missed reconciliation has real cost. My relevant work: at MegaSVS I lead migration of 1,000+ HubSpot records into a Supabase-backed CRM with validation and exception reporting; and in GroundWorks at UIUC I studied how agents' claims drift from recorded evidence under perturbation (ICLR 2027 submission, fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would FullSeam consider a student engineer this summer?""",
  "https://fullseam.com")

# ============ BATCH 2: eval-niche + devtools + UIUC gap contacts ============
e("CT-0065","Multifactor","Vivek Nair","linkedin_message","https://linkedin.com/in/nair",
  "Agent credentials and the Meter proxy I built",
  """Hi Vivek,

Multifactor's bet that agents need real credential infrastructure, not shared passwords, is the layer I keep running into. I built Meter, a FastAPI LLM cost-governance proxy with a reservation/ledger system under concurrency, dual-protocol SSE usage parsing, circuit breaker, and security audit. Your framing of revocable one-click access for agents is the auth-side version of the same problem.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Multifactor consider a student engineer this summer?""",
  "https://nair.me/")

e("CT-0066","Nori","Harish Agarwal","linkedin_message","https://linkedin.com/in/harish-p-agarwal",
  "Nori's health agent and the adaptive platform I built",
  """Hi Harish,

Nori 2.0 as a personal health agent is a nice step from dashboard to agent. My closest build is an adaptive learning platform with a seven-agent FastAPI backend (Bayesian Knowledge Tracing, OpenAI API, Supabase/Postgres, deployed on Cloud Run + Vercel). Orchestrating agents that each own a slice of state and have to stay consistent is the same pattern your health agent needs across wearables, labs, and nutrition.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Nori consider a student engineer this summer?""",
  "https://www.linkedin.com/posts/harish-p-agarwal_nearly-a-year-ago-dave-zohrob-and-i-set-activity-7458495102429245440-1K4S")

e("CT-0067","Sava Trust Company","Nimit Maru","linkedin_message","https://linkedin.com/in/nimit",
  "Agentic trust administration and reliable document workflows",
  """Hi Nimit,

Sava's pitch that trust administration runs on paper, phone calls, and PDFs an engineer would rebuild is a great wedge. My relevant work is Python data pipelines at MegaSVS: migrating 1,000+ HubSpot CRM records into a Supabase-backed CRM with field mappings, validation, and exception reporting. Document-heavy regulated workflows are where that discipline matters most.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Sava consider a student engineer this summer?""",
  "https://www.linkedin.com/posts/nimit_sava-trust-company-launch-activity-7521223559021498369-nUqz")

e("CT-0068","Helonic","Milind Sagaram","email","founders@helonic.com",
  "Helonic's drawing analysis and a Summer 2027 internship",
  """Hi Milind,

The 193-pages-444-issues demo is a compelling way to show what drawing review actually costs teams. My relevant background is document-understanding pipelines: at MegaSVS I lead Python pipelines migrating 1,000+ CRM records with validation and exception reporting, and in GroundWorks at UIUC I studied how AI systems' claims drift from recorded evidence under perturbation (ICLR 2027 submission, fourth author). Cross-discipline consistency checking is exactly the kind of problem where silent errors are expensive.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Helonic consider a student engineer this summer?""",
  "https://www.linkedin.com/posts/milind-sagaram_193-pages-444-issues-this-was-the-result-activity-7420170894775398401-LbEg")

e("CT-0069","LangChain","Harrison Chase","linkedin_message","https://www.linkedin.com/in/harrison-chase-961287118",
  "LangSmith and perturbation-based agent evals",
  """Hi Harrison,

Congrats on the $300M raise. LangSmith owning the observe-eval loop for agents is the right layer, and it's where my research sits: GroundWorks at UIUC is a perturbation-based agent evaluation study. We built 30 operators that mutate requirements and tool outcomes mid-task, ran 1,040 paired evaluations across five agents, and found ~47% failure on perturbed scenarios. ICLR 2027 submission, fourth author.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would LangChain/LangSmith consider a student engineer this summer?""",
  "https://www.linkedin.com/posts/harrison-chase-961287118_today-we-announced-that-langchain-raised-activity-7527045099000594432-wDjd")

e("CT-0070","Poolside","Jason Warner","linkedin_message","https://linkedin.com/in/jcw148",
  "Laguna models and the retrieval layer I built",
  """Hi Jason,

Poolside's Laguna S 2.1 as an open-weight model for agentic coding and 1M-token context is a serious bet on model quality mattering more than scale alone. My adjacent work is Mnemostack: dependency-aware code retrieval using tree-sitter, FAISS HNSW, SQLite FTS5/BM25, reciprocal-rank fusion, and two-hop call-graph BFS, exposed as eight MCP tools with 150+ tests.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Poolside consider a student engineer this summer?""",
  "https://poolside.ai")

e("CT-0071","Magic","Eric Steinberger","linkedin_message","https://linkedin.com/in/ericsteinb",
  "Computer-use agents and eval environments",
  """Hi Eric,

Your computer-use team's goal of training models to interact with software tools the way people do is the long-horizon problem I find most interesting. My closest experience is GroundWorks at UIUC: we built perturbation operators that change requirements and tool outcomes mid-task, then ran 1,040 paired evaluations across five agents to check whether agents' claims still matched the recorded evidence (~47% failure on perturbed scenarios, ICLR 2027 submission, fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Magic consider a student engineer this summer?""",
  "https://magic.dev")

e("CT-0072","Augment Code by Harness","Matt McClernan","linkedin_message","https://linkedin.com/in/mattmcclernan",
  "Context Engine and the retrieval layer I built",
  """Hi Matt,

Augment's Context Engine was the product I kept comparing my own work to: a neural context system for large codebases is exactly what Mnemostack approximates differently, with tree-sitter parsing, FAISS HNSW + BM25 fusion, call-graph BFS, and eight MCP tools with 150+ tests. Post-Harness, I'm curious how the agentic coding roadmap looks for the Augment team.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would the Augment/Harness org consider a student engineer this summer?""",
  "https://www.augmentcode.com")

e("CT-0073","Tessl","Guy Podjarny","linkedin_message","https://linkedin.com/in/guypo",
  "AI-native specs and agent skills",
  """Hi Guy,

Tessl's spec-centric development and the new agent-skills platform are bets on structure beating prompt cleverness, which matches how I work: my Mnemostack project encodes repo structure (tree-sitter AST chunking, call-graph BFS) so an agent retrieves grounded context instead of guessing. Specs plus retrieval is a stronger pair than either alone.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Tessl consider a student engineer this summer?""",
  "https://tessl.io")

e("CT-0074","Fireworks AI","Lin Qiao","linkedin_message","https://linkedin.com/in/lin-qiao-22248b4",
  "Specialized inference and the research engine I built",
  """Hi Lin,

Fireworks' conviction that intelligence will be specialized and served on open models is the infrastructure bet I respect most. My relevant work is Alpha Engine at QuantHQ: a deterministic multi-asset research engine (22 analyzers, 25+ data sources, no-lookahead backtesting, CLI/HTTP/MCP surfaces, 1,009 tests). Serving reliable, fast inference for specialized workloads is the same discipline at a different layer.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Fireworks consider a student engineer this summer?""",
  "https://fireworks.ai/about")

e("CT-0075","Baseten","Tuhin Srivastava","linkedin_message","https://linkedin.com/in/tuhin-srivastava",
  "Production inference and Meter's usage accounting",
  """Hi Tuhin,

Baseten making dedicated deployments and runtime performance the product is the unglamorous layer that decides whether AI ships. My adjacent build is Meter, a FastAPI LLM cost-governance proxy: reservation/ledger accounting under concurrency, dual-protocol SSE usage parsing, circuit breaker, security audit. Usage metering and reliability under load are the same problems you solve for customers.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Baseten consider a student engineer this summer?""",
  "https://www.baseten.co")

e("CT-0076","DeepInfra","Nikola Borisov","linkedin_message","https://linkedin.com/in/nikola-borisov",
  "Owning the inference stack and Alpha Engine's data pipelines",
  """Hi Nikola,

DeepInfra owning the stack from GPU hardware to API layer is the kind of vertical integration that pays off at scale. My relevant experience is building deterministic data pipelines: Alpha Engine at QuantHQ (22 analyzers, 25+ data sources with failover, 1,009 tests) and Python ETL at MegaSVS. Reliable inference is a pipeline problem before it's a model problem.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would DeepInfra consider a student engineer this summer?""",
  "https://deepinfra.com/about")

e("CT-0077","Comet (Opik)","Gideon Mendels","email","gideon.mendels@comet.ml",
  "Opik and GroundWorks agent evals",
  """Hi Gideon,

Opik becoming the default open-source LLM eval/tracing tool (150k+ builders) is a great outcome for the category. My closest work is GroundWorks at UIUC: perturbation-based agent evaluation, 30 operators mutating requirements and tool outcomes mid-task, 1,040 paired evaluations across five agents, ~47% failure on perturbed scenarios. ICLR 2027 submission, fourth author.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Comet consider a student engineer this summer?""",
  "https://www.linkedin.com/in/gideon-mendels")

e("CT-0078","Maxim AI (Bifrost)","Vaibhavi Gangwar","linkedin_message","https://linkedin.com/in/vaibhavi-gangwar",
  "Bifrost gateway and Meter's LLM proxy",
  """Hi Vaibhavi,

Bifrost as an open-source AI gateway for LLMs, MCPs, and agents is directly adjacent to a project I built: Meter, a FastAPI LLM cost-governance proxy with reservation/ledger accounting, SSE parsing, circuit breaker, and security audit. Routing, governance, and cost control at the gateway layer is exactly the problem space.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Maxim/Bifrost consider a student engineer this summer?""",
  "https://www.getmaxim.ai/llm-info")

e("CT-0079","HoneyHive","Mohak Sharma","linkedin_message","https://linkedin.com/in/mohaks",
  "Agent observability and GroundWorks evals",
  """Hi Mohak,

Congrats on the Elastic outcome. Your point that an agent can make the right decision and still fail because a tool returned bad data is the same failure mode we measured in GroundWorks at UIUC: agents finish the original task but fail after plausible mid-task perturbations. 30 operators, 1,040 paired evaluations across five agents, ~47% failure on perturbed scenarios, ICLR 2027 submission (fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering roles, including wherever the HoneyHive/Elastic agent-observability work lands. Would you be open to a short conversation?""",
  "https://www.linkedin.com/posts/mohaks_honeyhive-is-joining-elastic-four-years-activity-7529325151306481664-6BoK")

e("CT-0080","Future AGI","Nikhil Pareek","linkedin_message","https://linkedin.com/in/nikhil-pareek",
  "Agent simulations and GroundWorks perturbation evals",
  """Hi Nikhil,

Future AGI's focus on simulations and testing at scale for agents is the eval-infrastructure niche I know best. In GroundWorks at UIUC we built 30 perturbation operators that change requirements and tool outcomes mid-task, then ran 1,040 paired evaluations across five agents: ~47% failure on perturbed scenarios, ICLR 2027 submission (fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Future AGI consider a student engineer this summer?""",
  "https://www.linkedin.com/company/futureagi")

e("CT-0081","LangWatch","Manouk Draisma","linkedin_message","https://linkedin.com/in/manoukdraisma",
  "Scenario agent simulations and GroundWorks evals",
  """Hi Manouk,

LangWatch's Scenario framework for agent simulations is the testing layer agents actually need: multi-turn scenarios that catch the quiet wrong answers dashboards miss. My research sits right there: GroundWorks at UIUC, 30 perturbation operators mutating requirements and tool outcomes mid-task, 1,040 paired evaluations across five agents, ~47% failure on perturbed scenarios, ICLR 2027 submission (fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would LangWatch consider a student engineer this summer?""",
  "https://langwatch.ai/about-us")

e("CT-0082","Openlayer","Gabriel Bayomi Tinoco Kalejaiye","linkedin_message","https://linkedin.com/in/gbayomi",
  "AI governance and perturbation evals",
  """Hi Gabriel,

Openlayer's governance framing, testing before ship plus production monitoring plus audit-ready evidence, is the mature version of what evals need to become. My work is GroundWorks at UIUC: perturbation-based agent evaluation, 30 operators, 1,040 paired evaluations across five agents, ~47% failure on perturbed scenarios, ICLR 2027 submission (fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Openlayer consider a student engineer this summer?""",
  "https://www.openlayer.com/about")

e("CT-0083","Martian","Etan Ginsberg","linkedin_message","https://linkedin.com/in/etanginsberg",
  "Model routing and Meter's cost-governance proxy",
  """Hi Etan,

Martian's router plus the interpretability lab is a rare combination: you optimize which model handles a request and research why models behave as they do. My adjacent build is Meter, a FastAPI LLM cost-governance proxy with reservation/ledger accounting, dual-protocol SSE parsing, and a circuit breaker. Routing for cost/latency and understanding model behavior are the same stack.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Martian consider a student engineer this summer?""",
  "https://withmartian.com")

e("CT-0084","Unify","Daniel Lenton","linkedin_message","https://linkedin.com/in/daniellenton",
  "Continual learning for agents and eval-driven iteration",
  """Hi Daniel,

Unify's pivot to continual learning, where every user interaction trains the model driving the agent, is a compelling flywheel. The hard part is knowing whether each update actually helped, which is the eval problem I worked on in GroundWorks at UIUC: perturbation-based agent evaluation, 1,040 paired evaluations across five agents, ~47% failure on perturbed scenarios, ICLR 2027 submission (fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Unify consider a student engineer this summer?""",
  "https://www.ycombinator.com/companies/unify")

e("CT-0085","OpenAI","Ian Webster","linkedin_message","https://linkedin.com/in/ianww",
  "Promptfoo's eval work and OpenAI's agent evaluations",
  """Hi Ian,

Congrats on the OpenAI outcome. Promptfoo proving that 350k developers and half the Fortune 100 need systematic LLM evals and red teaming was a real validation of the category. My research is adjacent: GroundWorks at UIUC studies how agents' claims drift from recorded evidence under perturbation (1,040 paired evaluations, five agents, ICLR 2027 submission, fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 opportunities. If there's any path into OpenAI's evals or safety engineering as a student, I'd be grateful for a pointer. I'll also apply through formal channels.""",
  "https://www.linkedin.com/posts/ianww_2024-wrapped-for-promptfoo-started-the-activity-7282083813805961216-Fp5y")

# ============ EMAIL-CHANNEL VARIANTS (published inboxes) ============
e("CT-0067","Sava Trust Company","Nimit Maru","email","founders@savahq.com",
  "Agentic trust administration and reliable document workflows",
  """Hi Nimit,

Sava's pitch that trust administration runs on paper, phone calls, and PDFs an engineer would rebuild is a great wedge. My relevant work is Python data pipelines at MegaSVS: migrating 1,000+ HubSpot CRM records into a Supabase-backed CRM with field mappings, validation, and exception reporting. Document-heavy regulated workflows are where that discipline matters most.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Sava consider a student engineer this summer?""",
  "https://www.linkedin.com/posts/nimit_sava-trust-company-launch-activity-7521223559021498369-nUqz")

e("CT-0084","Unify","Daniel Lenton","email","hello@unify.ai",
  "Continual learning for agents and eval-driven iteration",
  """Hi Daniel,

Unify's pivot to continual learning, where every user interaction trains the model driving the agent, is a compelling flywheel. The hard part is knowing whether each update actually helped, which is the eval problem I worked on in GroundWorks at UIUC: perturbation-based agent evaluation, 1,040 paired evaluations across five agents, ~47% failure on perturbed scenarios, ICLR 2027 submission (fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Unify consider a student engineer this summer?""",
  "https://www.ycombinator.com/companies/unify")

e("CT-0102","Vals AI","Rayan Krishnan","email","contact@vals.ai",
  "Independent benchmarks and GroundWorks methodology",
  """Hi Rayan,

Vals' argument that model benchmarks must be independent and continuously evolving because public ones saturate and get gamed is exactly the problem space my research addresses. GroundWorks at UIUC is a perturbation-based agent evaluation study: 30 operators, 1,040 paired evaluations across five agents, ~47% failure on perturbed scenarios, ICLR 2027 submission (fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Vals consider a student engineer this summer?""",
  "https://www.vals.ai/")

# ============ BATCH 3: devtools / agent infra / data / product / security ============
e("CT-0086","Greptile","Daksh Gupta","linkedin_message","https://linkedin.com/in/dakshg",
  "Codebase context and Mnemostack's retrieval layer",
  """Hi Daksh,

Greptile reviewing 1%+ of all GitHub PRs daily with full codebase context is the validation layer AI-generated code actually needs. My adjacent build is Mnemostack: dependency-aware code retrieval with tree-sitter chunking, FAISS HNSW + BM25 fusion, call-graph BFS, exposed as eight MCP tools with 150+ tests.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Greptile consider a student engineer this summer?""",
  "https://www.linkedin.com/posts/y-combinator_greptile-yc-w24-has-raised-50-million-activity-7518030823040757760-pDhs")

e("CT-0087","Qodo","Itamar Friedman","linkedin_message","https://linkedin.com/in/itamarf",
  "Multi-agent code review and GroundWorks evals",
  """Hi Itamar,

Qodo's multi-agent approach to code integrity, review plus testing plus remediation across the SDLC, is where agent reliability gets solved in practice. My research is GroundWorks at UIUC: perturbation-based agent evaluation, 1,040 paired evaluations across five agents, ~47% failure on perturbed scenarios, ICLR 2027 submission (fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Qodo consider a student engineer this summer?""",
  "https://www.qodo.ai/about/")

e("CT-0088","Zed Industries","Nathan Sobo","linkedin_message","https://linkedin.com/in/nathan-sobo-92b46720",
  "Zed's AI agent and the retrieval context problem",
  """Hi Nathan,

Zed's bet that an editor should be fast, open, and multiplayer-native is rare discipline, and the built-in agent plus on-device next-edit model is a smart direction. My adjacent work is Mnemostack: dependency-aware code retrieval (tree-sitter, FAISS HNSW + BM25, call-graph BFS, eight MCP tools, 150+ tests).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Zed consider a student engineer this summer?""",
  "https://zed.dev/team")

e("CT-0089","Temporal Technologies","Samar Abbas","linkedin_message","https://linkedin.com/in/samar-abbas-381997",
  "Durable execution for agents and Meter's reliability design",
  """Hi Samar,

Durable execution is exactly the reliability primitive agents need: retries without duplicates, timers, and recovery as programming primitives. My adjacent build is Meter, a FastAPI LLM cost-governance proxy with reservation/ledger accounting, SSE usage parsing, a circuit breaker, and a security audit. I also studied agent failure modes in GroundWorks at UIUC (1,040 paired evaluations, ~47% failure under perturbation, ICLR 2027 submission).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Temporal consider a student engineer this summer?""",
  "https://temporal.io/about")

e("CT-0090","Inngest","Tony Holdstock-Brown","linkedin_message","https://linkedin.com/in/tonyhb",
  "Event-driven durable functions for agents",
  """Hi Tony,

Inngest making event-driven durable functions a building block is the right primitive for agent workflows that span retries, timers, and long-running tasks. My adjacent work is Meter, a FastAPI LLM cost-governance proxy with reservation/ledger accounting, SSE parsing, and a circuit breaker, plus GroundWorks at UIUC studying how agents fail mid-task (ICLR 2027 submission, fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Inngest consider a student engineer this summer?""",
  "https://www.inngest.com/about")

e("CT-0091","LiveKit","Russ d'Sa","linkedin_message","https://linkedin.com/in/russelldsa",
  "Agents in production and GroundWorks failure modes",
  """Hi Russ,

LiveKit owning the full stack for voice/video agents in production, framework plus observability plus testing, is the infrastructure layer this category needs. My research sits right on the failure modes: GroundWorks at UIUC, 30 perturbation operators, 1,040 paired evaluations across five agents, ~47% failure on perturbed scenarios, ICLR 2027 submission (fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would LiveKit consider a student engineer this summer?""",
  "https://livekit.io")

e("CT-0092","Supabase","Paul Copplestone","linkedin_message","https://www.linkedin.com/in/paulcopplestone",
  "Supabase backend and the adaptive platform I deployed",
  """Hi Paul,

Supabase making Postgres the default backend for a new generation of apps is a good bet, and the Turso acquisition extends that to the edge. My closest production work deployed exactly this stack: an adaptive learning platform on Supabase (Postgres, auth, realtime) plus a seven-agent FastAPI backend on Cloud Run and Vercel.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Supabase consider a student engineer this summer?""",
  "https://supabase.com/careers")

e("CT-0093","Convex","Jamie Turner","linkedin_message","https://linkedin.com/in/jamwt",
  "Reactive backend and 1M active backends",
  """Hi Jamie,

Convex hitting 1M active backends with 10x revenue growth says the reactive-backend thesis is working. My relevant build is an adaptive learning platform whose backend combined FastAPI agents, Supabase Postgres, and real-time updates, plus document pipelines at MegaSVS migrating 1,000+ records with validation.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Convex consider a student engineer this summer?""",
  "https://www.convex.dev/about-us")

e("CT-0094","Upstash","Enes Akar","linkedin_message","https://linkedin.com/in/enesakar",
  "Agent DB branching and Meter's isolation design",
  """Hi Enes,

Your Branching launch is the right answer to 'what happens when the agent gets it wrong': give the agent an isolated copy, keep production untouched. I built the same instinct into Meter, a FastAPI LLM cost-governance proxy with reservation/ledger accounting under concurrency, dual-protocol SSE parsing, circuit breaker, and security audit.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Upstash consider a student engineer this summer?""",
  "https://upstash.com/blog/story-of-upstash")

e("CT-0095","PlanetScale","Sam Lambert","linkedin_message","https://linkedin.com/in/isamlambert",
  "Vitess at scale and pipeline reliability",
  """Hi Sam,

PlanetScale being built by the Vitess creators means the hard scaling problems are home turf. My adjacent experience is building reliable data pipelines: Alpha Engine at QuantHQ (22 analyzers, 25+ sources, 1,009 tests) and CRM migration pipelines at MegaSVS.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would PlanetScale consider a student engineer this summer?""",
  "https://planetscale.com")

e("CT-0096","Drata","Adam Markowitz","linkedin_message","https://linkedin.com/in/markowitzadam",
  "Agentic trust management and document evidence pipelines",
  """Hi Adam,

Drata's agentic trust-management direction, AI mapping policies to controls with human approval, is compliance automation done right. My relevant background is document-heavy pipelines: at MegaSVS I lead Python pipelines migrating 1,000+ records with field mappings, validation, and exception reporting.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Drata consider a student engineer this summer?""",
  "https://drata.com/about")

e("CT-0097","Socket","Feross Aboukhadijeh","linkedin_message","https://linkedin.com/in/feross",
  "Supply-chain security for AI agents",
  """Hi Feross,

Socket blocking malicious packages before a developer, build server, or AI agent can install them is exactly the threat model the agent era creates. My adjacent work is dependency-aware analysis in Mnemostack (tree-sitter parsing, call-graph BFS over repo structure) and a security audit layer in Meter.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Socket consider a student engineer this summer?""",
  "https://socket.dev/about")

e("CT-0098","Apollo.io","Tim Zheng","linkedin_message","https://linkedin.com/in/tim-zheng",
  "Apollo's AI GTM system and agent workflows",
  """Hi Tim,

Apollo combining data, intelligence, and execution in one GTM loop is a strong systems bet. My relevant experience is orchestrating multi-agent backends: a seven-agent FastAPI system with Bayesian Knowledge Tracing for an adaptive learning platform, plus LLM cost-governance work in Meter.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. If there's a fit on the engineering side at Apollo, I'd be glad to talk. I'll also apply through formal channels.""",
  "https://www.apollo.io/newsroom/announcements/apollo-appoints-matt-curl-as-chief-executive-officer-co-founder-tim-zheng-to-continue-as-chairman")

e("CT-0099","Attio","Nicolas Sharp","linkedin_message","https://linkedin.com/in/nicolas-sharp-a92726b1",
  "Agentic CRM and the MCP dev platform",
  """Hi Nicolas,

Attio treating the CRM as a context layer plus agent orchestration, with MCP/API/SDK for builders, is the right architecture for agentic revenue. My adjacent work is Mnemostack: eight MCP tools over dependency-aware code retrieval, plus a seven-agent FastAPI backend.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Attio consider a student engineer this summer?""",
  "https://attio.com/about")

e("CT-0100","Gong","Amit Bendov","linkedin_message","https://linkedin.com/in/amitbendov",
  "Revenue agents and eval-driven AI quality",
  """Hi Amit,

Gong's revenue agents working alongside people, with context, permissions, and oversight, is applied agent design at enterprise scale. My research is GroundWorks at UIUC: perturbation-based agent evaluation showing where agents' accounts diverge from recorded evidence (1,040 paired evaluations, ICLR 2027 submission, fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. If there's a fit at Gong, I'd be glad to talk; I'll also apply through formal channels.""",
  "https://www.gong.io/about")

e("CT-0101","Cline","Saoud Rizwan","linkedin_message","https://linkedin.com/in/saoud-rizwan",
  "Open-source coding agent and MCP tools",
  """Hi Saoud,

Cline being open-source, model-agnostic, and MCP-native is why 11M+ developers trust it with real work. My adjacent build is Mnemostack: eight MCP tools exposing dependency-aware code retrieval (tree-sitter, FAISS + BM25 fusion, call-graph BFS, 150+ tests).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Cline consider a student engineer this summer?""",
  "https://cline.bot")

e("CT-0102","Vals AI","Rayan Krishnan","linkedin_message","https://linkedin.com/in/rayankrishnan",
  "Independent benchmarks and GroundWorks methodology",
  """Hi Rayan,

Vals' argument that model benchmarks must be independent and continuously evolving because public ones saturate and get gamed is exactly the problem space my research addresses. GroundWorks at UIUC is a perturbation-based agent evaluation study: 30 operators, 1,040 paired evaluations across five agents, ~47% failure on perturbed scenarios, ICLR 2027 submission (fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Vals consider a student engineer this summer?""",
  "https://www.vals.ai/")

e("CT-0103","TrueFoundry","Nikunj Bajaj","linkedin_message","https://linkedin.com/in/nikunj-bajaj-10476824",
  "MCP gateway and Meter's LLM proxy",
  """Hi Nikunj,

TrueFoundry's LLM + MCP + Agent gateway as a single governed control plane is the enterprise version of what I built small: Meter, a FastAPI LLM cost-governance proxy with reservation/ledger accounting, dual-protocol SSE parsing, circuit breaker, and security audit.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would TrueFoundry consider a student engineer this summer?""",
  "https://www.truefoundry.com")

e("CT-0104","Restate","Stephan Ewen","linkedin_message","https://linkedin.com/in/stephanewen",
  "Durable execution for agents and GroundWorks failure modes",
  """Hi Stephan,

Restate making durable execution a building block for every agent is the right call, and powering Replit Agent proves it in production. My research is GroundWorks at UIUC: agents fail mid-task when requirements or tool outcomes change plausibly; we measured it with 30 perturbation operators and 1,040 paired evaluations (~47% failure on perturbed scenarios, ICLR 2027 submission, fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Restate consider a student engineer this summer?""",
  "https://restate.dev/about")

e("CT-0105","Fivetran","George Fraser","linkedin_message","https://linkedin.com/in/george-fraser-a0219230",
  "Reliable data pipelines and Alpha Engine",
  """Hi George,

Fivetran making data movement invisible is the unglamorous infrastructure everything else depends on, and the dbt merger extends that to transformation. My relevant work is deterministic pipelines: Alpha Engine at QuantHQ (22 analyzers, 25+ sources with failover, no-lookahead backtesting, 1,009 tests) and CRM migration pipelines at MegaSVS.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Fivetran consider a student engineer this summer?""",
  "https://www.fivetran.com/careers")

e("CT-0106","Hightouch","Kashish Gupta","email","kashish@hightouch.com",
  "Agentic marketing platform and multi-agent backends",
  """Hi Kashish,

Hightouch's agentic marketing direction, AI agents planning and executing campaigns on real customer data, is applied agent work at scale. My closest build is a seven-agent FastAPI backend for an adaptive learning platform, plus LLM cost-governance work in Meter.

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Hightouch consider a student engineer this summer?""",
  "https://hightouch.com")

# ============ BATCH 4: YC startups / small tech ============
ASK = "I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships."
B4 = [
("CT-0109","Aemon","Richard Zhou","email","richardyifanzhou@gmail.com",
 "Aemon's autonomous research and a summer internship",
 "Hi Richard,\n\nAemon generating and evolving thousands of approaches at machine speed, and beating the AlphaEvolve circle-packing record with under $10 of compute, is a genuinely novel approach to R&D automation. My research is GroundWorks at UIUC: perturbation-based agent evaluation across five agents (1,040 paired evaluations, ~47% failure under perturbation, ICLR 2027 submission, fourth author).\n\n"+ASK+" Would Aemon consider a student engineer this summer?"),
("CT-0110","Parrot","Phillip Baek","linkedin_message","https://linkedin.com/in/phillip-baek",
 "Parrot's agentic OS for auto repair shops",
 "Hi Phillip,\n\nParrot understanding a shop's full context (estimates, parts, insurers, payments) so agents can call and coordinate with real humans is applied agent work in a messy real-world domain. My adjacent experience is orchestrating agents that must act correctly in multi-step workflows, plus evaluation work in GroundWorks at UIUC (ICLR 2027 submission, fourth author).\n\n"+ASK+" Would Parrot consider a student engineer this summer?"),
("CT-0114","Agentic Fabriq","Paulina Xu","linkedin_message","https://linkedin.com/in/paulina-xu-5bba0821b",
 "Agent identity and governance at Fabriq",
 "Hi Paulina,\n\nFabriq treating agent identity and governance as the missing layer, with 500+ integrations added in one prompt, addresses a real bottleneck as agents proliferate. My adjacent work is Mnemostack: eight MCP tools over dependency-aware code retrieval (tree-sitter, FAISS + BM25, call-graph BFS, 150+ tests).\n\n"+ASK+" Would Agentic Fabriq consider a student engineer this summer?"),
("CT-0115","Ressl AI","Abhishek Eswaran","linkedin_message","https://linkedin.com/in/abhishek-eswaran",
 "Custom agents for business processes at Ressl",
 "Hi Abhishek,\n\nRessl's approach of embedding with a business and shipping working agents in weeks rather than months is how vertical AI actually lands. My relevant background is production agent systems: a seven-agent FastAPI backend for an adaptive learning platform, plus GroundWorks research on where agents fail mid-task (ICLR 2027 submission).\n\n"+ASK+" Would Ressl consider a student engineer this summer?"),
("CT-0116","Sila","Mith Paresh Patel","linkedin_message","https://linkedin.com/in/mith-patel-_",
 "Human-AI collaboration in Sila's messaging layer",
 "Hi Mith,\n\nRebuilding messaging around human-AI collaboration, with agents living in channels alongside the team, is the right primitive for the next decade of work. My adjacent work is multi-agent orchestration and evaluation: GroundWorks at UIUC measured how agents' accounts diverge from recorded evidence (1,040 paired evaluations, ICLR 2027 submission).\n\n"+ASK+" Would Sila consider a student engineer this summer?"),
("CT-0118","Vela","Gobhanu Sasankar Korisepati","linkedin_message","https://linkedin.com/in/gobhanu",
 "Vela's scheduling agent and agent reliability",
 "Hi Gobhanu,\n\nVela acting like an executive assistant that learns preferences across email negotiation is a nice narrow wedge into a huge problem. The hard part is reliability: agents fail subtly when context shifts, which is what I studied in GroundWorks at UIUC (perturbation-based evaluation, 1,040 paired runs, ICLR 2027 submission, fourth author).\n\n"+ASK+" Would Vela consider a student engineer this summer?"),
("CT-0119","Fenrock AI","Charu Sharma","linkedin_message","https://linkedin.com/in/charusharma1",
 "Financial-crime agents and audit-ready AI",
 "Hi Charu,\n\nFenrock's focus on bullet-proof audit logs for agentic financial-crime detection is exactly where regulated AI needs to be. My relevant work includes building agents with verifiable behavior and studying failure modes in GroundWorks at UIUC (ICLR 2027 submission, fourth author).\n\n"+ASK+" Would Fenrock consider a student engineer this summer?"),
("CT-0120","Humwork","Yash Goenka","linkedin_message","https://linkedin.com/in/yashvg",
 "Humwork's MCP layer for human experts",
 "Hi Yash,\n\nHumwork exposing verified human experts to agents over MCP, connected in under 30 seconds, is a clever human-in-the-loop primitive. I build MCP tooling myself: Mnemostack ships eight MCP tools over dependency-aware code retrieval with 150+ tests.\n\n"+ASK+" Would Humwork consider a student engineer this summer?"),
("CT-0121","Hexa","Ishaan Makkar","linkedin_message","https://linkedin.com/in/ishaan-makkar",
 "Hexa's agents for industrial distribution",
 "Hi Ishaan,\n\nHexa handling RFQs, quoting, and order entry inside an industrial distributor's existing ERP is the unglamorous agent work that actually saves money. My relevant background is document-heavy pipelines and multi-agent backends, including CRM migration pipelines at MegaSVS and a seven-agent FastAPI system.\n\n"+ASK+" Would Hexa consider a student engineer this summer?"),
("CT-0124","ProjectX","Rounak Adhikary","linkedin_message","https://linkedin.com/in/rounakadhikary",
 "Infinity's agent-first compute model",
 "Hi Rounak,\n\nInfinity treating agents as first-class citizens with compute through conversation is a bold infra bet. My adjacent work is agent infrastructure and evaluation: Meter, a FastAPI LLM cost-governance proxy with reservation/ledger accounting, plus GroundWorks at UIUC (ICLR 2027 submission).\n\n"+ASK+" Would ProjectX consider a student engineer this summer?"),
("CT-0125","Whitespace","Alex Tung","linkedin_message","https://linkedin.com/in/alexytung",
 "Whitespace's agents for wholesale distributors",
 "Hi Alex,\n\nWhitespace giving distributors agents that work across their existing systems, from customer queries to inventory planning, targets a huge unsexy market. My relevant experience is vertical automation and document pipelines, including 1,000+ record CRM migrations at MegaSVS.\n\n"+ASK+" Would Whitespace consider a student engineer this summer?"),
("CT-0126","fAlpha.ai","Uttkarsh Singh","linkedin_message","https://linkedin.com/in/karsh-singh",
 "fAlpha's AI-native banking and a fellow UIUC founder",
 "Hi Uttkarsh,\n\nSaw you're building fAlpha/BAM.money while still at UIUC, same campus as me (CS, Class of 2028). Fintech infrastructure for a new generation of banking is a space I follow closely, and I'd love to hear how the technical side is going.\n\n"+ASK+" Would fAlpha consider a student engineer this summer? Happy to share my projects too."),
("CT-0127","Permute AI","Eric Mills","linkedin_message","https://linkedin.com/in/ericmills2",
 "Permute's data infrastructure and UIUC roots",
 "Hi Eric,\n\nPermute's data infrastructure work and your UIUC CS background caught my eye, fellow Illini here (CS, Class of 2028). I work on data pipelines and LLM infrastructure: Alpha Engine at QuantHQ (22 analyzers, 1,009 tests) and Meter, a FastAPI LLM cost-governance proxy.\n\n"+ASK+" Would Permute consider a student engineer this summer?"),
("CT-0128","Jvala","Yash Yardi","email","yyardi@illinois.edu",
 "Jvala's scientific data analytics from a fellow UIUC builder",
 "Hi Yash,\n\nFellow UIUC builder here (CS, Class of 2028). Jvala turning structured flare data into personalized treatment analytics is a great scientific-ML problem, and congrats on the 1517 Fund backing and iVenture Cohort 12 win.\n\nMy relevant work is scientific data pipelines and ML systems. "+ASK+" Would Jvala consider a student engineer this summer?"),
("CT-0129","Operator","Surya Sridharan","email","surya6@illinois.edu",
 "Privacy-focused AI and MCP tools from a fellow UIUC student",
 "Hi Surya,\n\nFellow UIUC CS student here (Class of 2028), and I saw you're building privacy-focused AI while interning on MCP tools at LatentForce. MCP tooling is exactly what I work on: Mnemostack ships eight MCP tools over dependency-aware code retrieval (tree-sitter, FAISS + BM25, call-graph BFS, 150+ tests).\n\n"+ASK+" Would Operator consider a student engineer this summer?"),
("CT-0130","Plyxl","Aarush Bhardwaj","email","aarush@plyxl.com",
 "Plyxl's dynamic business software from a fellow UIUC founder",
 "Hi Aarush,\n\nFellow UIUC founder here (Data Science vs my CS, Class of 2028). Congrats on the YC W27 acceptance. Dynamic business software that adapts per company is a meaty problem, and document pipelines are where I spend most of my time (1,000+ record CRM migrations at MegaSVS).\n\n"+ASK+" Would Plyxl consider a student engineer this summer?"),
("CT-0131","Plyxl","Mitchell Crevier","linkedin_message","https://linkedin.com/in/mitchellcrevier",
 "Plyxl's workspace for business software",
 "Hi Mitchell,\n\nSaw you and Aarush building Plyxl's cohesive workspace for business software, congrats on YC W27. I'm a UIUC CS student (Class of 2028) with document-pipeline and agent experience, and would love to hear if there's a fit for a summer intern.\n\n"+ASK+" Would Plyxl consider a student engineer this summer?"),
("CT-0132","Latent","Vedant Gaur","email","vedant@runlatent.ai",
 "Latent's wrong-answer detection and GroundWorks",
 "Hi Vedant,\n\nLatent catching wrong model answers from inside the model, at 660x cheaper than LLM-as-judge, is the eval problem done at the right layer. My research is GroundWorks at UIUC: perturbation-based agent evaluation, 1,040 paired evaluations across five agents, ~47% failure under perturbation, ICLR 2027 submission (fourth author).\n\n"+ASK+" Would Latent consider a student engineer this summer?"),
("CT-0133","Gandr","Sam Alghaithi","linkedin_message","https://linkedin.com/in/sam-alghaithi",
 "Gandr's speech layer for autonomous systems",
 "Hi Sam,\n\nGandr framing speech as the highest-bandwidth protocol for autonomous systems is a compelling thesis for robots and voice agents. My adjacent work is multimodal agent systems and evaluation: GroundWorks at UIUC (ICLR 2027 submission) and a seven-agent FastAPI backend.\n\n"+ASK+" Would Gandr consider a student engineer this summer?"),
("CT-0134","Invertix","Joseph Perrotta","linkedin_message","https://linkedin.com/in/joseph-perrottaa",
 "Invertix's energy agents and agent reliability",
 "Hi Joseph,\n\nInvertix Workers doing the operational work of energy companies, monitoring plants and triaging alarms inside existing software, is vertical agent deployment done right. My relevant research is where agents fail in production: GroundWorks at UIUC (1,040 paired evaluations, ICLR 2027 submission, fourth author).\n\n"+ASK+" Would Invertix consider a student engineer this summer?"),
("CT-0136","Dreamscale Labs","Chris Yoo","linkedin_message","https://linkedin.com/in/chris-yoo",
 "Dreamscale's cloud inference for robotics",
 "Hi Chris,\n\nDreamscale building the fastest cloud inference platform for robotics targets a real bottleneck as embodied AI scales. My adjacent work is ML infrastructure and systems: Meter, a FastAPI LLM cost-governance proxy, plus agent evaluation research in GroundWorks at UIUC.\n\n"+ASK+" Would Dreamscale consider a student engineer this summer?"),
("CT-0137","Opera","Cesar Dori","linkedin_message","https://linkedin.com/in/cesar-dori",
 "Opera's decision engine for physical operations",
 "Hi Cesar,\n\nOpera making thousands of daily operational decisions across factories and fleets is high-stakes agent work where errors are expensive. My relevant experience is reliable agent orchestration and evaluation: a seven-agent FastAPI backend plus GroundWorks at UIUC (ICLR 2027 submission, fourth author).\n\n"+ASK+" Would Opera consider a student engineer or intern this summer?"),
("CT-0138","Agnost AI","Shubham Palriwala","linkedin_message","https://linkedin.com/in/shubhampalriwala",
 "Agnost's self-improving agent infra and GroundWorks",
 "Hi Shubham,\n\nAgnost finding where agents silently fail and closing the loop is the observability-plus-improvement stack this category needs. My research is directly adjacent: GroundWorks at UIUC measured agent failures under perturbation (30 operators, 1,040 paired evaluations, ~47% failure, ICLR 2027 submission, fourth author).\n\n"+ASK+" Would Agnost consider a student engineer this summer?"),
("CT-0139","Almanac","Divit Sheth","linkedin_message","https://linkedin.com/in/divit-sheth",
 "Almanac's persistent context for agents",
 "Hi Divit,\n\nAlmanac giving agents persistent, self-updating context is the memory layer agent products keep missing. My adjacent build is Mnemostack: dependency-aware code retrieval with tree-sitter, FAISS HNSW + BM25 fusion, call-graph BFS, and eight MCP tools with 150+ tests.\n\n"+ASK+" Would Almanac consider a student engineer this summer?"),
("CT-0140","Sidekick","Justin So","linkedin_message","https://linkedin.com/in/justinso1",
 "Sidekick's frontline agents and knowledge that compounds",
 "Hi Justin,\n\nSidekick pulling scattered SOPs into a knowledge base that grows with every question is a smart wedge into frontline work. My relevant experience is retrieval-augmented systems: Mnemostack's hybrid retrieval pipeline and document pipelines at MegaSVS.\n\n"+ASK+" Would Sidekick consider a student engineer this summer?"),
("CT-0141","Alkera AI","Tony Li","linkedin_message","https://linkedin.com/in/tonyli4722",
 "Alkera's unified context for data agents",
 "Hi Tony,\n\nAlkera giving data agents unified context and lineage across the whole pipeline addresses the 'agents are clunky' problem at the right layer. I work on similar context problems: Mnemostack's dependency-aware code retrieval and document pipelines at MegaSVS.\n\n"+ASK+" Would Alkera consider a student engineer this summer?"),
("CT-0142","Osmaura","Jity Woldemichael","linkedin_message","https://linkedin.com/in/tselote",
 "Osmaura's agents for law firm business development",
 "Hi Jity,\n\nOsmaura's agents surfacing new client opportunities for law firm partners is a focused vertical use of web research agents. My adjacent work is research-agent evaluation: GroundWorks at UIUC (ICLR 2027 submission, fourth author) and document pipelines at MegaSVS.\n\n"+ASK+" Would Osmaura consider a student engineer this summer?"),
("CT-0143","LatentForce","Aravind Jayendran","linkedin_message","https://linkedin.com/in/aravind-jayendran",
 "LatentGraph and Mnemostack's shared problem",
 "Hi Aravind,\n\nLatentGraph mining runtime couplings and PR-history intent that static analysis misses is exactly the context problem I work on. My build is Mnemostack: dependency-aware code retrieval with tree-sitter chunking, FAISS HNSW + BM25 fusion, call-graph BFS, exposed as eight MCP tools with 150+ tests.\n\n"+ASK+" Would LatentForce consider a student engineer this summer?"),
("CT-0144","LatentForce","Vinay Kyatham","linkedin_message","https://linkedin.com/in/vinay-kyatham-3a3961a1",
 "LatentGraph's context mining and code retrieval",
 "Hi Vinay,\n\nLatentGraph's approach of mining explicit dependencies plus runtime couplings into a queryable company brain is the context layer coding agents need. My adjacent work is Mnemostack: tree-sitter parsing, hybrid FAISS+BM25 retrieval, call-graph BFS, eight MCP tools, 150+ tests.\n\n"+ASK+" Would LatentForce consider a student engineer this summer?"),
("CT-0146","Proprio Robotics","Anirudh Pai","linkedin_message","https://linkedin.com/in/apai25",
 "Proprio's datacenter robotics and reliable autonomy",
 "Hi Anirudh,\n\nProprio deploying robots for datacenter assembly and maintenance targets one of the biggest physical-AI markets. My relevant background is reliable ML systems and agent evaluation: Meter's concurrency-safe LLM proxy and GroundWorks at UIUC (ICLR 2027 submission).\n\n"+ASK+" Would Proprio consider a student engineer this summer?"),
("CT-0147","Rodeo Robotics","Michael Hazard","linkedin_message","https://linkedin.com/in/michael-hazard",
 "Rodeo's robots for vehicle maintenance",
 "Hi Michael,\n\nRodeo applying autonomy to vehicle maintenance is a great physical-AI wedge. My relevant experience is reliable software systems and ML infrastructure: Meter's cost-governance proxy and evaluation work in GroundWorks at UIUC.\n\n"+ASK+" Would Rodeo consider a student engineer this summer?"),
("CT-0148","InLoop Robotics","Zakariea Sharfeddine","linkedin_message","https://linkedin.com/in/zakariea-sharfeddine",
 "InLoop's day-one bimanual robots",
 "Hi Zakariea,\n\nInLoop's focus on robots that work from day one, with RL/VLA fine-tuning in Isaac, is the right reliability-first approach to manipulation. My adjacent work is ML systems and evaluation: GroundWorks at UIUC (ICLR 2027 submission) and production agent backends.\n\n"+ASK+" Would InLoop consider a student engineer this summer?"),
("CT-0149","Neuromorphic","Vatan Aksoy Tezer","linkedin_message","https://linkedin.com/in/vatanaksoytezer",
 "Neuromorphic's embodiment-agnostic robot brains",
 "Hi Vatan,\n\nNeuromorphic building embodiment-agnostic robot brains is the right abstraction for the robotics stack. My relevant background is ML systems and agent reliability: GroundWorks at UIUC (ICLR 2027 submission, fourth author) and LLM infrastructure work in Meter.\n\n"+ASK+" Would Neuromorphic consider a student engineer this summer?"),
("CT-0150","Enact","James Stevens","linkedin_message","https://linkedin.com/in/james-stevens-440362200",
 "Enact's post-training infra for robotics",
 "Hi James,\n\nEnact's post-training infrastructure for robotics models addresses the sim-to-real gap that kills most deployments. My relevant work is ML infrastructure and evaluation: GroundWorks at UIUC (1,040 paired evaluations, ICLR 2027 submission) and production LLM systems in Meter.\n\n"+ASK+" Would Enact consider a student engineer this summer?"),
("CT-0151","Prized","Marinos Eliades","email","marinos@prized.dev",
 "Prized's cloud devbox for agents",
 "Hi Marinos,\n\nPrized making cloud development feel local, with files syncing to a real folder and ports on localhost while agents keep working, is the right dev-environment primitive. My adjacent work is agent infrastructure: Mnemostack's MCP tools and Meter's LLM proxy.\n\n"+ASK+" Would Prized consider a student engineer this summer?"),
("CT-0152","machine0","Barnaby Malet","linkedin_message","https://linkedin.com/in/barnabymalet",
 "machine0's VMs for AI agents",
 "Hi Barnaby,\n\nmachine0 giving every agent its own persistent VM, billed by the minute and driven via CLI or MCP, is clean agent-infrastructure design. I build MCP tooling in Mnemostack (eight tools, 150+ tests) and work on agent reliability in GroundWorks at UIUC.\n\n"+ASK+" Would machine0 consider a student engineer this summer?"),
("CT-0154","herdr","Can Celik","linkedin_message","https://linkedin.com/in/ogulcancelik",
 "herdr's agent runtime and Rust",
 "Hi Can,\n\nherdr owning the runtime layer where coding agents live, in Rust with 25k stars and 340k downloads, is impressive traction for a runtime. My adjacent work is agent tooling and MCP: Mnemostack ships eight MCP tools over code retrieval, and I work in Rust-adjacent systems.\n\n"+ASK+" Would herdr consider a student engineer this summer?"),
("CT-0155","/dev/fast","Sidharth Menon","linkedin_message","https://linkedin.com/in/sidkmenon",
 "/dev/fast's AI-native code forge",
 "Hi Sidharth,\n\n/dev/fast rethinking the code forge for AI-native development, with Whiteboard for PRs, is a bold devtools direction. My relevant work is code intelligence: Mnemostack's dependency-aware retrieval and MCP tools, plus devtools experience.\n\n"+ASK+" Would /dev/fast consider a student engineer this summer?"),
("CT-0156","Ardent","Vikram C.","linkedin_message","https://linkedin.com/in/vikram-chennai",
 "Ardent's Postgres sandboxes for agents",
 "Hi Vikram,\n\nArdent cloning any Postgres DB in 6 seconds so agents can test safely is exactly the isolation primitive agents need. My adjacent work is reliable agent infrastructure: Meter's concurrency-safe LLM proxy and document pipelines at MegaSVS.\n\n"+ASK+" Would Ardent consider a student engineer this summer?"),
("CT-0157","Sponge","Eric Zhang","linkedin_message","https://linkedin.com/in/ericzhang98",
 "Sponge's payments infrastructure for agents",
 "Hi Eric,\n\nSponge giving agents the ability to hold and spend money, from your Stripe stablecoin payments background, is foundational fintech infra for the agent economy. My relevant work is reliable backend systems: Meter's reservation/ledger accounting under concurrency.\n\n"+ASK+" Would Sponge consider a student engineer this summer?"),
("CT-0158","Kira","Edrizio De La Cruz","linkedin_message","https://linkedin.com/in/edrizio-de-la-cruz",
 "Kira's AI banking infra for cross-border payments",
 "Hi Edrizio,\n\nKira building AI banking infrastructure for cross-border payments, from your Arcus-to-Mastercard and YC experience, is fintech infrastructure with real-world stakes. My relevant work is reliable payment-adjacent systems and document pipelines.\n\n"+ASK+" Would Kira consider a student engineer this summer?"),
("CT-0159","HEVN","Andrew Zhevlakov","linkedin_message","https://linkedin.com/in/azbang",
 "HEVN's stablecoin business banking",
 "Hi Andrew,\n\nHEVN's stablecoin-powered business banking across US/Swiss/UAE accounts is practical crypto-fintech infrastructure. My relevant work is fintech systems and reliable backends: Meter's ledger accounting and document pipelines at MegaSVS.\n\n"+ASK+" Would HEVN consider a student engineer this summer?"),
("CT-0160","Infinite","Raj Lad","linkedin_message","https://linkedin.com/in/rajlad",
 "Infinite's stablecoin payments orchestration",
 "Hi Raj,\n\nInfinite's turnkey stablecoin payments with embedded KYC/AML compliance is the boring-but-essential plumbing for global payments. My relevant work is fintech infrastructure and reliable data pipelines.\n\n"+ASK+" Would Infinite consider a student engineer this summer?"),
("CT-0161","End Close","David Newell","linkedin_message","https://uk.linkedin.com/in/dnewell1",
 "End Close's AI payment reconciliation",
 "Hi David,\n\nEnd Close's agents investigating and resolving payment exceptions in real time is applied agent work with clear ROI. My relevant experience is agent orchestration and evaluation: a seven-agent FastAPI backend and GroundWorks at UIUC (ICLR 2027 submission).\n\n"+ASK+" Would End Close consider a student engineer this summer?"),
("CT-0162","Aegis","Krishang Todi","linkedin_message","https://linkedin.com/in/krishang-todi-a6525b135",
 "Aegis's agents for denied insurance claims",
 "Hi Krishang,\n\nAegis turning denied health insurance claims into dollars with agents is a sharp vertical wedge into a huge administrative problem. My relevant work is document-heavy agents and evaluation: GroundWorks at UIUC (ICLR 2027 submission) and MegaSVS pipelines.\n\n"+ASK+" Would Aegis consider a student engineer this summer?"),
("CT-0163","Eigenomic","Ankit Gordhandas","linkedin_message","https://linkedin.com/in/agordhandas",
 "Eigenomic's end-to-end ops agents",
 "Hi Ankit,\n\nEigenomic shipping production agent systems in 4-6 weeks across legal, manufacturing, and healthcare is the vertical-AI model that works. My relevant work is multi-agent backends and document pipelines, including a seven-agent FastAPI system and 1,000+ record migrations at MegaSVS.\n\n"+ASK+" Would Eigenomic consider a student engineer this summer?"),
("CT-0164","Akomi","Shivam Sharma","linkedin_message","https://linkedin.com/in/shivam-sharma-akomi",
 "Akomi's healthcare agents across phone, fax, and browser",
 "Hi Shivam,\n\nAkomi automating referrals and prior authorizations across phone, fax, and browser is healthcare AI in the messy real world. My relevant work is multi-channel agents and document automation: a seven-agent FastAPI backend and MegaSVS pipelines.\n\n"+ASK+" Would Akomi consider a student engineer this summer?"),
("CT-0165","Experiential Labs","Silen Naihin","linkedin_message","https://linkedin.com/in/silen-naihin",
 "Experiential's gateway and continual learning",
 "Hi Silen,\n\nExperiential's open-source gateway turning traffic into better models, with continual learning as a service, is ambitious infra. My relevant work is LLM infrastructure: Meter's cost-governance proxy with SSE parsing and circuit breaker, plus agent evaluation in GroundWorks at UIUC.\n\n"+ASK+" Would Experiential Labs consider a student engineer this summer?"),
("CT-0166","Xulux","Joshua Chung","linkedin_message","https://linkedin.com/in/joshua-y-chung",
 "Xulux's evals SDK for agent failures",
 "Hi Joshua,\n\nXulux's evals SDK finding and fixing agent failures in devtools is directly in my research area. GroundWorks at UIUC is a perturbation-based agent evaluation study: 30 operators, 1,040 paired evaluations across five agents, ~47% failure on perturbed scenarios, ICLR 2027 submission (fourth author).\n\n"+ASK+" Would Xulux consider a student engineer this summer?"),
("CT-0167","AgentBlazo","Shashank Mishra","linkedin_message","https://linkedin.com/in/shashankmishrra",
 "AgentBlazo's open-source agent observability",
 "Hi Shashank,\n\nAgentBlazo's open-source observability for agent runs, traces, and MCP activity fills a real gap. My adjacent work is agent evaluation: GroundWorks at UIUC (ICLR 2027 submission) and Mnemostack's MCP tooling.\n\n"+ASK+" Would AgentBlazo consider a student engineer this summer?"),
("CT-0168","BaseFrame","Anshul Paul","linkedin_message","https://linkedin.com/in/anshulpaul30",
 "BaseFrame's automation discovery for small businesses",
 "Hi Anshul,\n\nBaseFrame finding the 5-10 repetitive tasks worth automating each week is a practical wedge for SMB AI adoption. My relevant work is automation and agent systems: a seven-agent FastAPI backend and document pipelines at MegaSVS.\n\n"+ASK+" Would BaseFrame consider a student engineer this summer?"),
("CT-0169","Autostep","Aidan Pratt","linkedin_message","https://linkedin.com/in/aidan-pratt",
 "Autostep's agents that build themselves",
 "Hi Aidan,\n\nAutostep finding repetitive tasks worth automating, with agents that build themselves, is a compelling automation-discovery model. My relevant work is agent orchestration and evaluation: GroundWorks at UIUC (ICLR 2027 submission) and production agent backends.\n\n"+ASK+" Would Autostep consider a student engineer this summer?"),
("CT-0170","Minicor","Faizaan Chishtie","linkedin_message","https://linkedin.com/in/fchishtie",
 "Minicor's desktop automations with computer-use agents",
 "Hi Faizaan,\n\nMinicor solving the legacy-desktop-app problem with computer-use agents addresses a huge integration pain. My relevant work is agent systems and browser/desktop automation experience, plus document pipelines at MegaSVS.\n\n"+ASK+" Would Minicor consider a student engineer this summer?"),
("CT-0171","Caddy","Connor Waslo","linkedin_message","https://linkedin.com/in/connor-waslo",
 "Caddy's voice-first productivity",
 "Hi Connor,\n\nCaddy making voice the interface for getting work done is a clean consumer productivity bet. My relevant work is voice-adjacent agent systems and backend infrastructure.\n\n"+ASK+" Would Caddy consider a student engineer this summer?"),
("CT-0172","RetroFix","Isaac T.","linkedin_message","https://linkedin.com/in/isaac-toscano-mina",
 "RetroFix's deterministic automations across agents and browser",
 "Hi Isaac,\n\nRetroFix's plain-English-to-deterministic-automation across 2800+ apps is the reliability-first approach to workflow agents. My relevant work is reliable agent orchestration: Meter's circuit breaker and reservation system, plus GroundWorks at UIUC.\n\n"+ASK+" Would RetroFix consider a student engineer this summer?"),
("CT-0173","Kairos Health","Aditya Jain","email","aditya@kairoshealthai.com",
 "Kairos Health's dental voice agents",
 "Hi Aditya,\n\nKairos Health automating patient engagement for dentists, handling phones and insurance, is a sharp vertical voice-AI wedge. My relevant work is voice-adjacent agent systems and healthcare-adjacent document pipelines.\n\n"+ASK+" Would Kairos Health consider a student engineer this summer?"),
("CT-0174","Duet Machines","Hans Ibarra","email","hans@dlgs.ai",
 "Duet's self-improving voice agents for enterprise",
 "Hi Hans,\n\nDuet's self-improving voice agents for enterprise, used by Fortune 500 companies, is applied agent work at scale. My relevant research is how agents fail and improve: GroundWorks at UIUC (1,040 paired evaluations, ICLR 2027 submission, fourth author).\n\n"+ASK+" Would Duet Machines consider a student engineer this summer?"),
("CT-0175","telli","Seb Hapte-Selassie","linkedin_message","https://linkedin.com/in/sebhs",
 "telli's voice agent platform and Duo agents",
 "Hi Seb,\n\nTelli's full-duplex Duo agents and the platform for consumer voice agents is solid voice-AI infrastructure. My relevant work is agent systems and evaluation: GroundWorks at UIUC (ICLR 2027 submission) and production agent backends.\n\n"+ASK+" Would telli consider a student engineer this summer?"),
("CT-0176","Talking Computers","Zayaan Mulla","email","zayaan@talkingcomputers.ai",
 "Talking Computers' low-latency voice interaction models",
 "Hi Zayaan,\n\nTalking Computers pushing the Pareto frontier of intelligence and interactivity for voice agents is exactly the low-latency agent problem. My relevant work is agent evaluation and multimodal systems: GroundWorks at UIUC (ICLR 2027 submission, fourth author).\n\n"+ASK+" Would Talking Computers consider a student engineer this summer?"),
("CT-0178","Alloovium","Zander Schweitzer","email","zander@alloovium.com",
 "Alloovium's voice AI for construction sites",
 "Hi Zander,\n\nAlloovium turning site conversations into records and actions is voice AI in a domain that badly needs it. My relevant work is voice-adjacent agent systems and document pipelines at MegaSVS.\n\n"+ASK+" Would Alloovium consider a student engineer this summer?"),
("CT-0180","Applied Kinetics","Adhik Durga","linkedin_message","https://linkedin.com/in/adhikdurga",
 "Applied Kinetics' AI-native power equipment",
 "Hi Adhik,\n\nApplied Kinetics using AI agents to compress transformer lead times from 65 weeks to 7 is hardware meets agentic operations. My relevant work is agent systems for complex workflows and document-heavy pipelines.\n\n"+ASK+" Would Applied Kinetics consider a student engineer this summer?"),
("CT-0182","Edviro","Hursh Shah","linkedin_message","https://linkedin.com/in/hursh-shah",
 "Edviro's AI operating energy infrastructure",
 "Hi Hursh,\n\nEdviro's AI operating energy infrastructure, starting with facilities under power pressure, is a sharp climate-tech wedge. My relevant work is agent systems and ML infrastructure.\n\n"+ASK+" Would Edviro consider a student engineer this summer?"),
("CT-0183","Sutrix","Ritvik Panuganti","linkedin_message","https://linkedin.com/in/ritvik-panuganti-739822273",
 "Sutrix's patient-records-to-datasets pipeline",
 "Hi Ritvik,\n\nSutrix turning patient records into study-ready datasets is healthcare data infrastructure with real research impact. My relevant work is document-heavy pipelines: 1,000+ record CRM migrations at MegaSVS and data infrastructure at QuantHQ.\n\n"+ASK+" Would Sutrix consider a student engineer this summer?"),
("CT-0184","Easydata","Remy Aleagha","linkedin_message","https://linkedin.com/in/remyale",
 "Easydata's human data for physical AI",
 "Hi Remy,\n\nEasydata providing real human data for physical and spatial AI addresses a bottleneck in embodied AI training. My relevant work is data pipelines and ML systems.\n\n"+ASK+" Would Easydata consider a student engineer this summer?"),
("CT-0185","pgrust","Michael Malis","linkedin_message","https://linkedin.com/in/michael-malis-270354150",
 "pgrust's data infrastructure after Freshpaint",
 "Hi Michael,\n\nSaw you founded pgrust after Freshpaint's acquisition, and your Heap database background. Data infrastructure for healthcare-adjacent use cases is a space I know: document pipelines at MegaSVS and data systems at QuantHQ.\n\n"+ASK+" Would pgrust consider a student engineer this summer?"),
("CT-0186","Daqstra","Darell Chua","linkedin_message","https://linkedin.com/in/darell-chua",
 "Daqstra's hardware test operations platform",
 "Hi Darell,\n\nDaqstra connecting to hardware test equipment and automating test execution is physical test infrastructure done right. My relevant work is automation and data pipelines for complex systems.\n\n"+ASK+" Would Daqstra consider a student engineer this summer?"),
("CT-0188","Compliance Everywhere","Ryan Cruz","email","ryan@complianceeverywhere.com",
 "Compliance Everywhere's automated SOC2/ISO",
 "Hi Ryan,\n\nCompliance Everywhere automating SOC2/ISO/HIPAA/GDPR compliance is a practical wedge into a painful mandatory process. My relevant work is document pipelines and automation: 1,000+ record migrations at MegaSVS.\n\n"+ASK+" Would Compliance Everywhere consider a student engineer this summer?"),
("CT-0189","Armorer Labs","Daniel Begimher","linkedin_message","https://linkedin.com/in/begimher",
 "Armorer's AI agent control and SIR-Bench",
 "Hi Daniel,\n\nArmorer controlling AI agents with science, and your SIR-Bench work on agentic security evaluation, is directly in my research area. GroundWorks at UIUC is a perturbation-based agent evaluation study: 1,040 paired evaluations across five agents, ~47% failure under perturbation, ICLR 2027 submission (fourth author).\n\n"+ASK+" Would Armorer Labs consider a student engineer this summer?"),
("CT-0190","0.security","Fabian Zbinden","linkedin_message","https://linkedin.com/in/fabian-zbinden",
 "0.security's security harness for AI-written code",
 "Hi Fabian,\n\n0.security's Zero harness letting software secure itself as it changes is the right answer to AI-speed code generation. My relevant work is security-aware agent systems: Meter's security audit layer and GroundWorks evaluation research at UIUC.\n\n"+ASK+" Would 0.security consider a student engineer this summer?"),
("CT-0192","Shiboleth.ai","Esty Scheiner","email","esty@shiboleth.ai",
 "Shiboleth's compliance automation for customer interactions",
 "Hi Esty,\n\nShiboleth automating compliance and QA for customer interactions is a focused vertical AI problem. My relevant work is conversation analysis and document pipelines, plus agent evaluation in GroundWorks at UIUC.\n\n"+ASK+" Would Shiboleth consider a student engineer this summer?"),
("CT-0193","Prism","Theo Kitsberg","linkedin_message","https://linkedin.com/in/theokitsberg",
 "Prism's AI-native recruiting agents",
 "Hi Theo,\n\nPrism's agents sourcing and screening candidates at a verified 89.6 benchmark is applied agent work with measurable quality. My relevant experience is agent systems and evaluation: GroundWorks at UIUC (ICLR 2027 submission) and production agent backends.\n\n"+ASK+" Would Prism consider a student engineer this summer?"),
("CT-0195","Bloomy","Alex Southmayd","linkedin_message","https://linkedin.com/in/alex-southmayd",
 "Bloomy's mastery learning for K-12",
 "Hi Alex,\n\nBloomy's real-time skill-gap diagnosis with Socratic AI scaffolding is personalized education done properly. My relevant work includes an adaptive learning platform I built with Bayesian Knowledge Tracing and a seven-agent FastAPI backend.\n\n"+ASK+" Would Bloomy consider a student engineer this summer?"),
("CT-0196","Covera","Tiphaine Venet","linkedin_message","https://linkedin.com/in/tiphaine-venet",
 "Covera's agents for insurance brokers",
 "Hi Tiphaine,\n\nCovera's agents handling submissions, quoting on carrier portals, and servicing for insurance brokers is vertical automation in a documentation-heavy domain. My relevant work is document pipelines and browser-based agents.\n\n"+ASK+" Would Covera consider a student engineer this summer?"),
]
for ct, comp, person, ch, to, subj, body in B4:
    e(ct, comp, person, ch, to, subj, body, "https://www.ycombinator.com/companies")

# ============ BATCH 5: small consulting / dev studios / AI agencies ============
B5 = [
("CT-0203","BroutonLab","Michael Yurushkin","email","hello@broutonlab.com",
 "BroutonLab's production-AI delivery model",
 "Hi Mikhail,\n\nBroutonLab's dedicated senior teams shipping production agents and voice AI for vertical founders is a model where a strong junior engineer can own real systems early. My relevant experience is agent backends, evals, and production delivery: GroundWorks at UIUC (ICLR 2027 submission) and a seven-agent FastAPI system.\n\n"+ASK+" Would BroutonLab consider a student engineer this summer?"),
("CT-0206","WE BUILD AI","Frederic Bauerfeind","email","frederic.bauerfeind@we-build-ai.de",
 "WE BUILD AI's 150+ AI projects for the Mittelstand",
 "Hi Frederic,\n\n150+ AI projects for Mittelstand clients says your engagements run on repeatable delivery, which is exactly where a student engineer can contribute end-to-end. My relevant work is AI implementation: agent backends, RAG pipelines, and workflow automation.\n\n"+ASK+" Would WE BUILD AI consider a student engineer this summer?"),
("CT-0213","AI Guy / MetaTechAi","James Hill","email","hello@aiguyofficial.com",
 "MetaTechAi's practical AI implementations",
 "Hi James,\n\nYour focus on practical AI education plus done-for-you implementation through MetaTechAi is a useful pairing — implementation work needs engineers who can both build and explain. My relevant experience is applied LLM systems: agent backends, RAG, and workflow automation.\n\n"+ASK+" Would you or MetaTechAi consider a student engineer this summer?"),
("CT-0214","MTB Media","Robert DeVivo","email","hello@robertdevivo.com",
 "MTB Media's AI integration work",
 "Hi Rob,\n\nYour AI integration and agent work through MTB Media sits right at the applied-AI layer I enjoy most. My relevant experience is building agent systems and automation: GroundWorks at UIUC (ICLR 2027 submission) and production agent backends.\n\n"+ASK+" Would MTB Media consider a student engineer this summer?"),
("CT-0215","andrelutter.com","André Lutter","email","hi@andrelutter.com",
 "André's AI workshops and agent builds",
 "Hi André,\n\nYour combination of AI workshops and hands-on agent/automation builds for companies is rare — most consultants do one or the other. My relevant experience is applied AI systems: agent backends, RAG pipelines, and workflow automation.\n\n"+ASK+" Would you consider a student engineer this summer?"),
("CT-0216","Expand AI Agency","Tameshia Weaver","email","hello@tameshiaweaver.com",
 "Expand AI's strategy + automation engagements",
 "Hi Tameshia,\n\nYour strategy-to-automation arc for hospitality, retail, and professional services teams is a clean model for applied AI delivery. My relevant experience is building the systems behind that work: agent backends, workflow automation, and LLM integrations.\n\n"+ASK+" Would Expand AI consider a student engineer this summer?"),
("CT-0217","AVIZ","Aviz Maeir","email","hi@aviz.pro",
 "AVIZ's production-grade agent systems",
 "Hi Aviz,\n\nYour focus on production-grade agent systems with human-in-the-loop workflows across legal, insurance, and manufacturing is applied agent work at its most practical. My relevant experience is agent backends, evals, and system integrations — including GroundWorks at UIUC (ICLR 2027 submission).\n\n"+ASK+" Would AVIZ consider a student engineer this summer?"),
("CT-0222","Scale me AI","Paul Bendzik","email","scalemeai@gmail.com",
 "Scale me AI's voice agents and n8n workflows",
 "Hi Paul,\n\nYour voice agents and n8n/Make back-office workflows for SMBs is exactly the kind of applied automation I build. My relevant experience is LLM-powered systems: agent backends, workflow automation, and voice-adjacent integrations.\n\n"+ASK+" Would Scale me AI consider a student engineer this summer?"),
("CT-0223","AvlokAI","Sushanth Kasturi","email","sushanth@avlokai.com",
 "AvlokAI's autonomous workflows for SMBs",
 "Hi Sushanth,\n\nYour autonomous workflows and AI agents for SMBs, built hands-on with evals and logging at handover, is the right delivery bar. My relevant experience is agent systems and automation: GroundWorks at UIUC (ICLR 2027 submission) and production agent backends.\n\n"+ASK+" Would AvlokAI consider a student engineer this summer?"),
("CT-0225","Autometa","Naveed Bin Shoaib","email","autometa.agency@gmail.com",
 "Autometa's enterprise voice and chat agents",
 "Hi Naveed,\n\nYour enterprise voice agents and custom AI systems for operations teams is high-scale applied AI. My relevant experience is agent backends, voice-adjacent integrations, and workflow automation.\n\n"+ASK+" Would Autometa consider a student engineer this summer?"),
("CT-0227","In-Line Studio","Scott-David Jones","email","hi@in-line.studio",
 "In-Line Studio's fixed-price automation builds",
 "Hi Scott,\n\nYour fixed-price guaranteed model for automation and AI integrations is a delivery structure where a student engineer can own scoped work end-to-end. My relevant experience is custom software and AI integrations: agent backends and workflow automation.\n\n"+ASK+" Would In-Line Studio consider a student engineer this summer?"),
("CT-0228","MIT-DEV","Mihai Tugui","email","mihai.tugui@mit-dev.com",
 "MIT-DEV's production AI and custom software",
 "Hi Mihai,\n\nMIT-DEV's mix of custom software and production AI for US/EU clients, with a senior-heavy team, is a strong fit for a student who wants real systems work. My relevant experience is AI systems and full-stack delivery: agent backends, RAG, and automation.\n\n"+ASK+" Would MIT-DEV consider a student engineer this summer?"),
("CT-0229","OpenDev","Joshua Todes","email","hello@joshuatodes.com",
 "OpenDev's agentic AI product builds",
 "Hi Joshua,\n\nYour product-engineering approach at OpenDev — bespoke solutions validated then productized, with agentic AI systems — is the kind of end-to-end ownership I want more of. My relevant experience is agent backends, LLM integrations, and shipped products.\n\n"+ASK+" Would OpenDev consider a student engineer this summer?"),
("CT-0232","n8n Lab","Nemanja Stojisavljevic","email","team@n8nlab.io",
 "n8n Lab's enterprise workflow engineering",
 "Hi Nemanja,\n\nYour enterprise-grade n8n workflows and AI agents for scaling companies is deep automation work. My relevant experience is workflow automation and agent backends — including n8n-style orchestration and LLM integrations.\n\n"+ASK+" Would n8n Lab consider a student engineer this summer?"),
("CT-0233","AutomationNex","Michał Kozak","email","hello@kozakmichal.pl",
 "AutomationNex's n8n + Flowise SME automation",
 "Hi Michał,\n\nAs Poland's official n8n ambassador building process automation for SMEs, your work sits exactly on the tooling I use most. My relevant experience is n8n-style workflow automation, LLM integration (OpenAI/Claude/Gemini), and process redesign.\n\n"+ASK+" Would AutomationNex consider a student engineer this summer?"),
("CT-0234","Abhiman Labs","Abhiman Sundararajan","email","abhi@abhiman.io",
 "Abhiman Labs' eval'd agent systems",
 "Hi Abhiman,\n\nYour insistence on evals, spend caps, and audit logs for every agent is the engineering rigor I care about. My relevant experience is agent systems with evaluation: GroundWorks at UIUC (ICLR 2027 submission) and production agent backends.\n\n"+ASK+" Would Abhiman Labs consider a student engineer this summer?"),
("CT-0235","THworks","Selvaraj Kalimuthu","email","ksraj.odc@gmail.com",
 "THworks' AI automation for UK/US SMBs",
 "Hi Selvaraj,\n\nYour AI agents, n8n pipelines, and RAG systems for UK/US/Canada SMBs is applied automation at real scale. My relevant experience is agent backends, RAG, and workflow automation — plus 15 years of production systems on your side of the table makes the fit obvious.\n\n"+ASK+" Would THworks consider a student engineer this summer?"),
("CT-0238","Forthwith AI","Mika Weissenberger","email","mika@forthwithai.com",
 "Forthwith's operated agent engagements",
 "Hi Mika,\n\nYour model of embedding agents into existing systems and staying on to operate them is the most honest version of agent consulting I've seen. My relevant experience is agent backends, evals, and production reliability.\n\n"+ASK+" Would Forthwith AI consider a student engineer this summer?"),
("CT-0242","Cake Studio AI","Kevin Gilbert","email","kevin@cakestudio.ai",
 "Cake Studio's healthcare AI modernization",
 "Hi Kevin,\n\nYour clinical-trial document automation and civic-tech work (MeetingBriefs) is AI applied to domains that matter. My relevant experience is LLM extraction pipelines, document processing, and agent backends.\n\n"+ASK+" Would Cake Studio AI consider a student engineer this summer?"),
("CT-0244","Ali Fouad Kwika","Ali Fouad Kwika","email","eng.alifouad91@gmail.com",
 "Fractional CTO + LLM strategy work",
 "Hi Ali,\n\nYour fractional CTO practice across LLM strategy, platform architecture, and delivery is a rare full-stack view of AI adoption. My relevant experience is LLM systems and agent backends — happy to contribute as a student engineer on a scoped engagement.\n\n"+ASK+" Would you consider a student engineer this summer?"),
("CT-0245","Macleod Labs","Steve Messina","email","steve@macleodlabs.ai",
 "Macleod Labs' agentic AI products",
 "Hi Steve,\n\nYour agentic AI product work (TeamFlow, DevOps harness) after decades of regulated-industry architecture is exactly the seniority-to-shipping ratio I want to learn from. My relevant experience is agent backends, LLM systems, and evals.\n\n"+ASK+" Would Macleod Labs consider a student engineer this summer?"),
("CT-0250","SEVENEDGE","Adrian Hunia","email","contact@sevenedge.pl",
 "SEVENEDGE's fixed-price web delivery",
 "Hi Adrian,\n\nYour two-person fixed-price Next.js boutique delivering in days is a model where a student engineer can own real shipped work fast. My relevant experience is full-stack TypeScript/React and modern web delivery.\n\n"+ASK+" Would SEVENEDGE consider a student engineer this summer?"),
("CT-0252","Automatik IT","Jimmy Ehrenhave","email","info@automatikit.com",
 "Automatik IT's automation and ESG systems",
 "Hi Jimmy,\n\nYour custom automation and ESG/regulatory reporting systems for critical environments is unglamorous, high-value engineering. My relevant experience is workflow automation, integrations, and reliable backend systems.\n\n"+ASK+" Would Automatik IT consider a student engineer this summer?"),
("CT-0254","NextLayer Studio","Ishan chauhan","email","ishanokn@gmail.com",
 "NextLayer's AI automation and outreach systems",
 "Hi Ishan,\n\nYour AI automation systems — including lead gen and cold email infrastructure — is the applied layer I work in. My relevant experience is agent backends, n8n-style workflows, and CRM outreach automation.\n\n"+ASK+" Would NextLayer Studio consider a student engineer this summer?"),
("CT-0255","NOVA LOGIC","alejandro vega","email","novalogics.ia@gmail.com",
 "NOVA LOGIC's n8n + data architecture",
 "Hi Alejandro,\n\nYour n8n/Codex automation plus Airtable data architecture for Latin American businesses is practical AI delivery. My relevant experience is workflow automation, integrations, and data pipelines.\n\n"+ASK+" Would NOVA LOGIC consider a student engineer this summer?"),
("CT-0258","Safock","Hafiz Ali Ahmed","email","hafizaliahmed2004@gmail.com",
 "Safock's agentic systems + AI-native product",
 "Hi Hafiz,\n\nYour dual focus at Safock — client agentic systems plus your own AI-native product — is a great environment for a student engineer. My relevant experience is agent backends, evals, and workflow automation.\n\n"+ASK+" Would Safock consider a student engineer this summer?"),
("CT-0259","AutoRunX","U Vishnu","email","vishnu.uppara20@gmail.com",
 "AutoRunX's agents for e-commerce/SaaS ops",
 "Hi Vishnu,\n\nYour custom AI agents integrated into CRMs/ERPs for e-commerce and SaaS operations is applied automation that saves real hours. My relevant experience is agent backends, integrations, and workflow automation.\n\n"+ASK+" Would AutoRunX consider a student engineer this summer?"),
("CT-0260","VEXA","Jahanzeb Junaid","email","vexa.agencyhq@gmail.com",
 "VEXA's multi-agent enterprise automation",
 "Hi Jahanzeb,\n\nYour multi-agent workflows across n8n/Make and custom database infrastructure for mid-market enterprises is serious agent engineering. My relevant experience is agent backends, orchestration, and CRM-integrated automation.\n\n"+ASK+" Would VEXA consider a student engineer this summer?"),
("CT-0261","NoCode Digital","Ognjen Maksimovic","email","hello@nocodedigital.com",
 "NoCode Digital's prototype-first product delivery",
 "Hi Ognjen,\n\nYour prototype-first, fixed-price delivery for custom software + AI features is a structure where a student can own scoped, shippable work. My relevant experience is full-stack development and AI feature integration.\n\n"+ASK+" Would NoCode Digital consider a student engineer this summer?"),
("CT-0263","Middly","Michał Kukiełka","email","hello@middly.dev",
 "Middly's web/mobile product studio",
 "Hi Michał,\n\nYour Gdansk product studio's discovery-to-launch process for startup apps is a clean environment for a student engineer. My relevant experience is React/Next.js, NestJS, and mobile product work.\n\n"+ASK+" Would Middly consider a student engineer this summer?"),
("CT-0264","DevPulse","Dev Sundar","linkedin_message","https://nz.linkedin.com/in/kumarnz",
 "DevPulse's NZ business AI solutions",
 "Hi Dev,\n\nYour direct client model for web, cloud, data, and AI solutions for NZ businesses is the kind of ownership-oriented work I want. My relevant experience is full-stack development and AI integrations.\n\n"+ASK+" Would DevPulse consider a student engineer this summer?"),
("CT-0266","Jyosa Labs","Vipul Maheshwari","email","hello@jyosalabs.ai",
 "Jyosa Labs' production LLM infrastructure",
 "Hi Vipul,\n\nYour engineer-led practice — vLLM/GPU optimization, multi-agent RAG, voice AI, fine-tuning — is the deepest applied-AI consulting profile I've come across. My relevant experience is LLM systems and agent backends.\n\n"+ASK+" Would Jyosa Labs consider a student engineer this summer?"),
("CT-0270","Azan Akram","Azan Akram","email","contact@azanakram.com",
 "Azan's agentic AI systems practice",
 "Hi Azan,\n\nYour multi-agent systems, RAG pipelines, MCP servers, and voice agents work is squarely in my interest area. My relevant experience is agent backends, MCP-style tool use, and LLM integrations.\n\n"+ASK+" Would you consider a student engineer for a scoped engagement this summer?"),
("CT-0271","Pavo Labs","Juan Rojas","email","juan@pavolabs.dev",
 "Pavo Labs' AI systems for founders",
 "Hi Juan,\n\nYour consulting-plus-building model for founders — AI systems, technical advisory, and product design — fits how I want to spend a summer. My relevant experience is AI systems, custom tools, and agent backends.\n\n"+ASK+" Would Pavo Labs consider a student engineer this summer?"),
("CT-0274","Creatiosoft","Rishabhh Agrawal","email","rishabh@creatiosoft.com",
 "Creatiosoft's engineering team growth",
 "Hi Rishabhh,\n\nYour note about hiring a hands-on principal engineer caught my eye — and a summer 2027 internship is a natural pipeline into exactly that kind of role. My relevant experience is full-stack TypeScript and backend systems.\n\n"+ASK+" Would Creatiosoft consider a student engineer this summer?"),
("CT-0275","MARAKOR","Ahsan Raza","email","ahsan@marakor.com",
 "MARAKOR's remote-first delivery",
 "Hi Ahsan,\n\nYour remote-first studio with direct team access is a delivery model where a student engineer gets real responsibility fast. My relevant experience is custom software development and full-stack systems.\n\n"+ASK+" Would MARAKOR consider a student engineer this summer?"),
("CT-0277","Workflow Alpha","Workflow Alpha team","email","hello@workflowalpha.co",
 "Workflow Alpha's applied-AI studio",
 "Hi Workflow Alpha team,\n\nYour applied-AI studio shipping agentic systems with 2-week sprints is exactly the delivery cadence I want exposure to. My relevant experience is agent backends, workflow automation, and LLM integrations.\n\n"+ASK+" Would Workflow Alpha consider a student engineer this summer?"),
("CT-0278","Smart AI Workspace","Tariq Osmani","email","tosmani@smartaiworkspace.tech",
 "Smart AI Workspace's agentic workflows",
 "Hi Tariq,\n\nYour founder-led model building Claude/OpenAI agents and n8n agentic workflows for B2B teams is precisely my area. My relevant experience is agent backends, n8n-style orchestration, and RAG pipelines.\n\n"+ASK+" Would Smart AI Workspace consider a student engineer this summer?"),
("CT-0279","Sudo Sapient","Sabari K","linkedin_message","https://in.linkedin.com/in/sabari8956",
 "Sudo Sapient's audit-first agent builds",
 "Hi Sabari,\n\nYour audit-first approach — watch the work, find the hours, build one AI fix — is honest applied AI consulting. My relevant experience is agent backends, workflow automation, and production reliability.\n\n"+ASK+" Would Sudo Sapient consider a student engineer this summer?"),
("CT-0281","Paradoqx","Kedar Gaikwad","email","connect@paradoqx.com",
 "Paradoqx's few-clients custom software",
 "Hi Kedar,\n\nYour deliberate few-clients model — the person writing the code answers the phone — is the ideal environment for a student engineer. My relevant experience is AI agents, RAG, and full-stack custom software.\n\n"+ASK+" Would Paradoqx consider a student engineer this summer?"),
("CT-0283","Arkturus Media","Kolo Bell","email","kolo@arkturus-media.com",
 "Arkturus Media's SMB AI implementations",
 "Hi Kolo,\n\nYour AI audits and implementations for $100k-$5M businesses is applied AI where the buyer is a real operator. My relevant experience is AI systems, workflow automation, and LLM integrations.\n\n"+ASK+" Would Arkturus Media consider a student engineer this summer?"),
("CT-0284","Descry Labs","Don Fournier","email","don@descrylabs.com",
 "Descry Labs' fixed-scope AI builds",
 "Hi Don,\n\nYour fixed-scope/fixed-fee solo practice — including a full ERP shipped alone and a 1M-record zero-downtime migration — shows the depth of engineering I want to learn. My relevant experience is backend systems, integrations, and AI automation.\n\n"+ASK+" Would Descry Labs consider a student engineer this summer?"),
("CT-0286","2seconds.ai","Adam Wayne","email","adam@adamwayne.com",
 "2seconds.ai's business-in-one-place AI",
 "Hi Adam,\n\nYour 'write the business down in one place the team can ask' model is a clean architecture for organizational AI. My relevant experience is LLM systems, knowledge bases, and automation on GPT/Zapier/Airtable stacks.\n\n"+ASK+" Would 2seconds.ai consider a student engineer this summer?"),
("CT-0287","AI Systems Integration","Dean Arciero","email","dean@aisystemsintegration.tech",
 "AISI's AI operational platforms",
 "Hi Dean,\n\nYour integrated AI platforms — training systems, request management, agents, admin controls for non-technical teams — is applied AI product work. My relevant experience is agent backends, LLM integrations, and operational tooling.\n\n"+ASK+" Would AI Systems Integration consider a student engineer this summer?"),
("CT-0288","Kamaan AI","Akhil L Chandna","email","akhil@kamaan.ai",
 "Kamaan AI's AI-native operating systems",
 "Hi Akhil,\n\nYour AI-native OS approach for mid-sized companies — agents inside how work runs, human-approved decisions — is the architecture I find most interesting. My relevant experience is agent backends, orchestration, and workflow automation.\n\n"+ASK+" Would Kamaan AI consider a student engineer this summer?"),
("CT-0289","AGI Automations","Benjamin Van Dyke","email","benvandyke@agi-automations.com",
 "AGI Automations' agentic operating systems",
 "Hi Benjamin,\n\nYour Agentic Operating Systems for real estate and marketing agencies — connecting workflows, data pipelines, and autonomous agents — is applied agent infrastructure. My relevant experience is agent backends, integrations, and workflow automation.\n\n"+ASK+" Would AGI Automations consider a student engineer this summer?"),
("CT-0292","AI Infinity","AI Infinity team","email","aiinfiniity@gmail.com",
 "AI Infinity's RPA + AI practice",
 "Hi AI Infinity team,\n\nYour 11 years of RPA+AI delivery — UiPath, ML/NLP, deep learning — is a mature practice where a student engineer can contribute to real client systems. My relevant experience is automation, LLM integrations, and backend development.\n\n"+ASK+" Would AI Infinity consider a student engineer this summer?"),
# LinkedIn-only drafts for high-fit consulting contacts
("CT-0201","Peak AI","Dan Stinga","linkedin_message","https://ro.linkedin.com/in/dan-stinga",
 "Peak AI's production AI delivery",
 "Hi Dan,\n\nPeak AI's discovery-sprint-to-production model for agents and retrieval systems is a delivery structure where a student engineer can own real systems. My relevant experience is agent backends, evals, and MLOps-style reliability work.\n\n"+ASK+" Would Peak AI consider a student engineer this summer?"),
("CT-0212","eMediaAI","Lee Pomerantz","linkedin_message","https://www.linkedin.com/in/leepomerantz",
 "eMediaAI's AI Opportunity Blueprint",
 "Hi Lee,\n\nYour AI Opportunity Blueprint as a fixed-price entry point is a smart wedge — and the implementations behind it need engineers who can build what the blueprint describes. My relevant experience is AI systems, agent backends, and workflow automation.\n\n"+ASK+" Would eMediaAI consider a student engineer this summer?"),
("CT-0219","ACME AI Consulting","Ben Kruger","linkedin_message","https://linkedin.com/in/benkruger",
 "ACME's agentic coding adoption practice",
 "Hi Ben,\n\nYour work helping engineering teams adopt agentic coding and autonomous SWE is the frontier of how I'll be working soon anyway. My relevant experience is agent backends and devtools-adjacent systems — GroundWorks at UIUC (ICLR 2027 submission).\n\n"+ASK+" Would ACME AI Consulting consider a student engineer this summer?"),
("CT-0220","PixelForge Labs","John Akhilomen","linkedin_message","https://linkedin.com/in/johnakhilomen",
 "PixelForge's multi-agent client systems",
 "Hi John,\n\nYour multi-agent systems, RAG pipelines, and CRM automation for business clients is applied AI delivery. My relevant experience is agent backends, RAG, and workflow automation.\n\n"+ASK+" Would PixelForge Labs consider a student engineer this summer?"),
("CT-0221","Uptick Systems","Vaughn DiMarco","linkedin_message","https://ca.linkedin.com/in/vaughndimarco",
 "Uptick's productized AI audits",
 "Hi Vaughn,\n\nYour productized audit-to-build arc for founders and operators is a clean consulting model. My relevant experience is agent backends and workflow automation — happy to contribute on a scoped build.\n\n"+ASK+" Would Uptick Systems consider a student engineer this summer?"),
("CT-0224","NexoSync AI","Rahat Antu","linkedin_message","https://linkedin.com/in/rahatantu-ai-automation",
 "NexoSync's production AI systems",
 "Hi Rahat,\n\nYour production-ready n8n systems, AI agents, and CRM integrations for businesses is applied automation done properly. My relevant experience is agent backends, n8n-style workflows, and RAG support agents.\n\n"+ASK+" Would NexoSync AI consider a student engineer this summer?"),
("CT-0231","PMX Tech Studio","Prakhar Mishra","linkedin_message","https://linkedin.com/in/prakharmishrapmx",
 "PMX's fixed-price agent builds",
 "Hi Prakhar,\n\nYour fixed-price studio model for web apps, AI agents, and RAG systems — with you as the engineer — is ideal for a student who wants direct build ownership. My relevant experience is agent backends, RAG, and workflow automation.\n\n"+ASK+" Would PMX Tech Studio consider a student engineer this summer?"),
("CT-0236","Zmachina","Guillaume Trotignon","linkedin_message","https://linkedin.com/in/guillaume-trotignon",
 "Zmachina's business automation systems",
 "Hi Guillaume,\n\nYour systems-first approach to AI automation for entrepreneurs — process redesign before tooling — is the right consulting posture. My relevant experience is automation, integrations, and AI workflows.\n\n"+ASK+" Would Zmachina consider a student engineer this summer?"),
("CT-0237","Two Dot AI","Grant Moyle","linkedin_message","https://linkedin.com/in/grantmoyle",
 "Two Dot AI's business-process agents",
 "Hi Grant,\n\nYour agents plugged into existing business processes — supply chain, AR, legal docs — without new platforms is pragmatic agent deployment. My relevant experience is agent backends and workflow automation.\n\n"+ASK+" Would Two Dot AI consider a student engineer this summer?"),
("CT-0239","Arcken","Julius Peter","linkedin_message","https://linkedin.com/in/julius-peter-b4894a184",
 "Arcken's EU-hosted agent builds",
 "Hi Julius,\n\nYour EU-hosted, AI Act-ready agent builds for European SMEs is a niche with real compliance constraints — good engineering territory. My relevant experience is agent backends, n8n-style workflows, and integrations.\n\n"+ASK+" Would Arcken consider a student engineer this summer?"),
("CT-0240","Aiu Agency","Isaac Martinez","linkedin_message","https://linkedin.com/in/isaac-martinez911",
 "Aiu Agency's 48-hour agent implementations",
 "Hi Isaac,\n\nYour 48-hour AI agent implementations for agencies and local businesses is fast-cycle applied AI. My relevant experience is agent backends, CRM integrations, and lead-qualification workflows.\n\n"+ASK+" Would Aiu Agency consider a student engineer this summer?"),
("CT-0241","Xerad","Farzin Golkhosh","linkedin_message","https://linkedin.com/in/farzingolkhosh",
 "Xerad's WhatsApp lead agents",
 "Hi Farzin,\n\nYour WhatsApp lead-qualification agents and admin automation for Metro Vancouver SMBs is vertical agent work with real budgets. My relevant experience is agent backends, messaging integrations, and workflow automation.\n\n"+ASK+" Would Xerad consider a student engineer this summer?"),
("CT-0243","Qylogix","Jason Morris","linkedin_message","https://linkedin.com/in/jasmor",
 "Qylogix's edge AI and async agents",
 "Hi Jason,\n\nYour fractional CTO work on local models, edge hardware, and fault-tolerant async agent workflows is the infrastructure layer I find most interesting. My relevant experience is distributed systems and agent backends.\n\n"+ASK+" Would Qylogix consider a student engineer this summer?"),
("CT-0246","Cloudburst Studio","Zack Steven","linkedin_message","https://www.linkedin.com/in/zacksteven",
 "Cloudburst's people+agents delivery",
 "Hi Zack,\n\nYour people-plus-agents delivery model for custom software is a realistic take on AI-assisted dev shops. My relevant experience is full-stack development and AI-assisted workflows — I'd be a good test case for the model.\n\n"+ASK+" Would Cloudburst Studio consider a student engineer this summer?"),
("CT-0265","Yunque Dev Studio","Kevin E. Sánchez","linkedin_message","https://www.linkedin.com/in/kevin-e-sanchez",
 "Yunque's reliability-first software",
 "Hi Kevin,\n\nYour Signal Corps discipline applied to business software — reliability as a feature, AI assists but people decide — is the engineering culture I want. My relevant experience is backend systems and AI automation.\n\n"+ASK+" Would Yunque Dev Studio consider a student engineer this summer?"),
("CT-0267","Evergrow","Soumya Swaraj","linkedin_message","https://in.linkedin.com/in/isoumyaswaraj",
 "Evergrow's agentic content OS",
 "Hi Soumya,\n\nYour agentic workflows for AI-search content on AWS, from a JPMorgan-scale engineering background, is exactly the profile-to-work match I admire. My relevant experience is LLM agents, RAG, and AWS-native systems.\n\n"+ASK+" Would Evergrow consider a student engineer this summer?"),
("CT-0268","4Loop Studio","Robert Barrueco","linkedin_message","https://www.linkedin.com/in/robertbarrueco",
 "4Loop's production agent systems",
 "Hi Robert,\n\nYour five agent systems in production since 2023 for a 150-location business is real operational AI. My relevant experience is agent backends, LLM integration, and observability.\n\n"+ASK+" Would 4Loop Studio consider a student engineer this summer?"),
("CT-0280","Fullspec Studio","Brandon Johnson","linkedin_message","https://linkedin.com/in/brandonbjohnson",
 "Fullspec's AI-native products",
 "Hi Brandon,\n\nYour dual studio model — shipping AI-native products (JobMap, Cue, AnswerEng) plus small agent builds — is a rare combo. My relevant experience is agent backends, LLM integrations, and product engineering.\n\n"+ASK+" Would Fullspec Studio consider a student engineer this summer?"),
("CT-0282","DevCore Studio","Ali Hamza","linkedin_message","https://linkedin.com/in/ali-hamza80",
 "DevCore's software + AI delivery",
 "Hi Ali,\n\nYour UK studio's mix of custom software, AI solutions, and mobile/game dev is a broad delivery surface. My relevant experience is full-stack development and AI integrations.\n\n"+ASK+" Would DevCore Studio consider a student engineer this summer?"),
("CT-0285","GoodAil Consulting","Benjamin Goodall","linkedin_message","https://linkedin.com/in/benjamin-goodall",
 "GoodAil's agentic workflow enablement",
 "Hi Benjamin,\n\nYour agentic workflows, MCP integrations, and role-specific AI enablement for teams is applied AI adoption work. My relevant experience is agent backends, MCP-style tool use, and workflow automation.\n\n"+ASK+" Would GoodAil Consulting consider a student engineer this summer?"),
("CT-0290","Unity Impact Solutions","Charles Shumate","linkedin_message","https://linkedin.com/in/charles-shumate",
 "Unity Impact's voice agents for local services",
 "Hi Charles,\n\nYour voice/chat/SMS agents on GoHighLevel for local service businesses is vertical agent deployment with immediate ROI. My relevant experience is agent backends, voice-adjacent integrations, and CRM automation.\n\n"+ASK+" Would Unity Impact Solutions consider a student engineer this summer?"),
("CT-0291","AGE AI","Luke Ijebor","linkedin_message","https://linkedin.com/in/lukeijebor",
 "AGE AI's agentic systems practice",
 "Hi Luke,\n\nYour founding-partner work on agentic systems and semantic technologies for complex organizations is deep applied AI. My relevant experience is agent backends, knowledge systems, and workflow automation.\n\n"+ASK+" Would AGE AI consider a student engineer this summer?"),
("CT-0293","CodeByFlo","Sebastian Flores","linkedin_message","https://www.linkedin.com/in/sebastian-flores-996a075b",
 "CodeByFlo's engineering + AI integrations",
 "Hi Sebastian,\n\nYour engineering practice across automotive analytics, edtech, and AI integrations — plus the teaching side — is a well-rounded background. My relevant experience is full-stack development and LLM integrations.\n\n"+ASK+" Would CodeByFlo consider a student engineer this summer?"),
("CT-0294","Harpreet Singh","Harpreet Singh","linkedin_message","https://linkedin.com/in/harpreet-singh-74884b166",
 "Automation systems for marketing ops",
 "Hi Harpreet,\n\nYour n8n, AI agent, and LLM workflow work for marketing systems — with a creative-industry background most automation engineers lack — is an interesting combo. My relevant experience is workflow automation and agent backends.\n\n"+ASK+" Would you consider a student engineer this summer?"),
]
for ct, comp, person, ch, to, subj, body in B5:
    src = "https://www.ycombinator.com/companies" if False else {"email":"https://www.linkedin.com/company"}
    e(ct, comp, person, ch, to, subj, body, "https://www.linkedin.com/company")

# ============ FOLLOW-UP TEMPLATE (stored as reference, not per-contact) ============
FOLLOWUP = """Hi {first_name},

Following up on my note about {hook}. I know things get busy, so I'll keep this short. I'm still very interested in {company}'s Summer 2027 engineering opportunities, and happy to share more about my work (GroundWorks agent evals, Meter LLM proxy, Mnemostack code retrieval) if useful.

No worries either way. Thanks for your time."""

FIELDS = ["email_id","contact_id","company_id","company_name","person_name","to_email_or_channel",
          "subject_line","complete_email","personalization_source_url","company_hook",
          "project_connection","opportunity_type","recommended_send_date","follow_up_date",
          "follow_up_template","status","notes","email_quality_status",
          "send_readiness","review_notes"]

def main():
    # company_id lookup from companies.csv
    comp = {}
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here,"outreach_emails.csv")
    try:
        with open(out, newline="", encoding="utf-8") as f:
            previous = {}
            for r in csv.DictReader(f):
                previous.setdefault(r["contact_id"], r)
    except FileNotFoundError:
        previous = {}
    with open(os.path.join(here, "email_rewrites.csv"), newline="", encoding="utf-8") as f:
        rewrites = {r["contact_id"]: r for r in csv.DictReader(f)}
    with open(os.path.join(here,"companies.csv"), newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            comp[r["company_name"].lower()] = r
    # contact_id -> company_name map from contacts.csv
    contacts = {}
    with open(os.path.join(here,"contacts.csv"), newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            contacts[r["contact_id"]] = r

    next_id = max((int(r["email_id"].split("-")[1]) for r in previous.values()), default=0) + 1
    rows = []
    seen_contacts = set()
    for m in E:
        if m["contact_id"] in seen_contacts:
            continue
        seen_contacts.add(m["contact_id"])
        contact = contacts.get(m["contact_id"], {})
        company = contact.get("company_name", m["company_name"])
        crow = comp.get(company.lower(), {})
        old = previous.get(m["contact_id"])
        rows.append({
            "email_id": old["email_id"] if old else f"EM-{next_id:04d}",
            "contact_id": m["contact_id"],
            "company_id": contact.get("company_id") or crow.get("company_id",""),
            "company_name": company,
            "person_name": m["person_name"],
            "to_email_or_channel": m["to"],
            "subject_line": m["subject"],
            "complete_email": m["complete_email"],
            "personalization_source_url": m["personalization_source_url"],
            "company_hook": crow.get("company_description","")[:160],
            "project_connection": crow.get("relevant_project",""),
            "opportunity_type": m["opportunity_type"],
            "recommended_send_date": "",
            "follow_up_date": "",
            "follow_up_template": FOLLOWUP,
            "status": "not_sent",
            "notes": "linkedin_message channel: paste into LinkedIn DM, not email" if m["channel"]=="linkedin_message" else ("x_dm channel: public post or DM on X" if m["channel"]=="x_dm" else ""),
            "email_quality_status": "needs_review",
            "send_readiness": "needs_review",
            "review_notes": "",
        })
        if not old:
            next_id += 1
        if old:
            rows[-1]["status"] = old["status"]
            if old["status"] != "not_sent":
                rows[-1]["subject_line"] = old["subject_line"]
                rows[-1]["complete_email"] = old["complete_email"]
                rows[-1]["recommended_send_date"] = old["recommended_send_date"]
                rows[-1]["follow_up_date"] = old["follow_up_date"]
                rows[-1]["notes"] = old["notes"]
                rows[-1]["email_quality_status"] = old.get("email_quality_status", "needs_review")
                rows[-1]["send_readiness"] = old.get("send_readiness", "needs_review")
                rows[-1]["review_notes"] = old.get("review_notes", "")
        rewrite = rewrites.get(m["contact_id"])
        if rewrite and rows[-1]["status"] == "not_sent":
            rows[-1].update({k: rewrite[k] for k in ("subject_line", "complete_email", "personalization_source_url")})
            if rewrite.get("recipient"):
                rows[-1]["to_email_or_channel"] = rewrite["recipient"]
                if rewrite.get("outreach_channel") == "linkedin_message":
                    rows[-1]["notes"] = "linkedin_message channel: paste into LinkedIn DM, not email"
                elif rewrite.get("outreach_channel") == "email":
                    rows[-1]["notes"] = ""
            rows[-1]["email_quality_status"] = "copy_reviewed"
            rows[-1]["send_readiness"] = rewrite.get("send_readiness", "needs_review")
            rows[-1]["review_notes"] = rewrite.get("review_notes", "")
    with open(out,"w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=FIELDS)
        w.writeheader(); w.writerows(rows)
    print("wrote",len(rows),"emails ->",out)

if __name__ == "__main__":
    main()
