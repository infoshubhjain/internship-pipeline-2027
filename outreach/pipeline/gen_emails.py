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

e("CT-0084","Unify","Daniel Lenton","email","daniel.lenton@unify.ai",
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

e("CT-0102","Vals AI","Rayan Krishnan","email","contact@vals.ai",
  "Independent benchmarks and GroundWorks methodology",
  """Hi Rayan,

Vals' argument that model benchmarks must be independent and continuously evolving because public ones saturate and get gamed is exactly the problem space my research addresses. GroundWorks at UIUC is a perturbation-based agent evaluation study: 30 operators, 1,040 paired evaluations across five agents, ~47% failure on perturbed scenarios, ICLR 2027 submission (fourth author).

I'm a UIUC CS student (Class of 2028) exploring Summer 2027 engineering internships. Would Vals consider a student engineer this summer?""",
  "https://www.vals.ai/")

# ============ BATCH 3: devtools / agent infra / data / product / security ============
e("CT-0086","Greptile","Daksh Gupta","email","daksh@greptile.com",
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


# Batch 7: recent YC AI and developer-infrastructure companies (2026-12-06).
e("CT-0295","Lemma","Jerry Zhang","email","jerry@uselemma.ai",
  "Trace audits and the GroundWorks failure data",
  """Hi Jerry,

Lemma's loop, auditing each trace against the agent's instructions, clustering recurring failures into issues, then creating an online eval after a fix, is the part of agent observability I care about. In GroundWorks at UIUC I worked on perturbation-based evaluations: 30 operators that rewrite requirements and tool outcomes mid-task, 1,040 paired runs across five agents, and roughly 47% average failure on the perturbed versions. The result that stuck with me was that agents usually reported success anyway, which is exactly the gap a trace audit has to catch.

I'm a CS sophomore at UIUC (May 2028) looking for a Summer 2027 engineering internship. I also built Meter, a FastAPI proxy for LLM cost control, and Mnemostack, a code-retrieval service exposed as MCP tools. Would Lemma consider an intern on the engineering team this summer?""",
  "https://www.uselemma.ai/")

e("CT-0296","Lemma","Cole Gawin","linkedin_message","https://www.linkedin.com/in/colegawin",
  "Silent agent failures and the Lemma audit loop",
  """Hi Cole,

The example on Lemma's site, where an agent invents placeholder customer IDs and still returns success, is a good illustration of why trace-level auditing beats pass/fail tests. My closest work is GroundWorks at UIUC, where we ran 1,040 paired agent evaluations under 30 perturbation operators and found about 47% average failure, often with the agent reporting success. I also built Mnemostack, a code-retrieval system exposed as eight MCP tools, so I have spent time on both the failure and the retrieval side of agents.

I'm a UIUC CS sophomore (May 2028) interested in a Summer 2027 engineering internship. With a team of two, I imagine interns get real ownership. Would you be open to a short conversation about what Lemma needs this summer?""",
  "https://www.uselemma.ai/")

e("CT-0297","Promptless","Prithvi Ramakrishnan","email","prithvi@gopromptless.ai",
  "Session traces into better agent instructions",
  """Hi Prithvi,

Promptless for agent instructions is the idea I keep coming back to: every session trace should leave the whole fleet a little smarter. In GroundWorks at UIUC we ran 1,040 paired evaluations on five agents under 30 perturbation operators that change requirements and tool outcomes mid-task, and about 47% of perturbed runs failed even though the agents reported success. Those failures cluster into repeatable patterns, which is the raw material an instruction-updating system needs.

I'm a CS sophomore at UIUC (May 2028) applying for Summer 2027 engineering internships. I built Meter, a FastAPI LLM cost-governance proxy with a reservation ledger, and Mnemostack, a code-retrieval service with eight MCP tools. Would Promptless consider a student engineer this summer?""",
  "https://promptless.ai/")

e("CT-0298","Promptless","Frances Liu","linkedin_message","https://linkedin.com/in/frances-liu-1a426057",
  "Promptless triggers and the integration surface",
  """Hi Frances,

Promptless being triggerable from a new PR, a support ticket, or a Slack tag is a smart way to meet teams where work already happens. I have built in that direction: Meter is a FastAPI LLM cost-governance proxy with reservation accounting, streaming SSE parsing, and a circuit breaker, and Mnemostack exposes code retrieval as eight MCP tools so an agent can call it mid-task. Both taught me how much product quality depends on where the integration point sits.

I'm a UIUC CS sophomore (May 2028) looking for a Summer 2027 engineering internship. Would you be open to a short conversation about the engineering work at Promptless this summer?""",
  "https://promptless.ai/jobs")

e("CT-0299","Mirrors","Aryan Singhal","linkedin_message","https://www.linkedin.com/in/aisinghal",
  "Runtime rules and our 1,040 perturbation evals",
  """Hi Aryan,

Mirrors' framing, that a rule can be written but you cannot control whether the agent sees it when it matters, matches what I saw in evaluation work. At UIUC's GroundWorks I helped run 1,040 paired agent evaluations under 30 perturbation operators, and about 47% failed after plausible mid-task changes, usually while reporting success. That pushed me toward retrieval and context delivery: I built Mnemostack, which parses a repo with tree-sitter and serves hybrid search through eight MCP tools.

I'm a CS sophomore at UIUC (May 2028) interested in a Summer 2027 engineering internship. Mirrors is early, so I would expect broad ownership. Would you be open to a short conversation?""",
  "https://www.runmirrors.com/")

e("CT-0300","Mirrors","Aditya Gupta","linkedin_message","https://www.linkedin.com/in/aditya-gupta-6a771a231/",
  "Held-out comparisons and no-lookahead measurement",
  """Hi Aditya,

The held-out comparison in Mirrors is the part I find most convincing: a rule is only worth shipping if outcomes move on conversations it was not tuned on. I worked on that measurement problem in GroundWorks at UIUC, running 1,040 paired evaluations across five agents with 30 perturbation operators. I also built Alpha Engine, a deterministic research engine with 22 analyzers and no-lookahead backtesting across 25+ data sources, which is where I learned to keep future information out of a measurement loop.

I'm a UIUC CS sophomore (May 2028) looking for a Summer 2027 engineering internship. Would you be open to a short conversation about what the Mirrors team needs this summer?""",
  "https://www.runmirrors.com/")

e("CT-0301","Autosana","Yuvan Sundrani","email","founders@autosana.ai",
  "Sentence-level test flows and mobile brittleness",
  """Hi Yuvan,

Autosana's pitch, that a flow written in a sentence runs on every PR with the coding agent executing it locally through the CLI or MCP, solves a real maintenance problem. I have built on both sides of that: ScrollEat is a React Native and Expo app with a FastAPI and PostgreSQL backend, so I know how brittle mobile test scripts get, and Mnemostack exposes repository tools over MCP so agents can act on code rather than guess.

I'm a CS sophomore at UIUC (May 2028) applying for Summer 2027 engineering internships. Would Autosana consider a student engineer this summer?""",
  "https://autosana.ai")

e("CT-0302","Autosana","Jason Steinberg","linkedin_message","https://www.linkedin.com/in/jason-steinberg-6018261b6/",
  "One test layer across five app surfaces",
  """Hi Jason,

One testing layer across iOS, Android, web, extensions, and App Clips is the right abstraction, because the hard part is not recording a flow, it is keeping it valid as the app changes. I have shipped mobile and web surfaces: ScrollEat on React Native and Expo with a FastAPI and PostgreSQL backend, and RecallRush on Next.js, TypeScript, and Supabase, where I also coordinated five student developers. Keeping shared test flows valid across those platforms is the work I would want to do.

I'm a UIUC CS sophomore (May 2028) interested in a Summer 2027 engineering internship. Would you be open to a short conversation about Autosana's engineering work?""",
  "https://autosana.ai")

e("CT-0303","Hyperspell","Conor Brennan-Burke","linkedin_message","https://www.linkedin.com/in/conorbrennanburke/",
  "Company context as an agent-readable filesystem",
  """Hi Conor,

Hyperspell surfacing company context as a filesystem any agent can read is a clean interface choice, and the permission-aware part is what makes it usable in practice. I built something smaller in the same direction: Mnemostack parses a codebase with tree-sitter and serves hybrid retrieval, FAISS HNSW plus BM25 with call-graph expansion, through eight MCP tools and 150+ tests. The lesson was that retrieval quality depends more on structure than on the embedding model.

I'm a UIUC CS sophomore (May 2028) looking for a Summer 2027 engineering internship. Would you be open to a short conversation about what Hyperspell needs this summer?""",
  "https://hyperspell.com/")

e("CT-0304","Hyperspell","Manu Ebert","linkedin_message","https://linkedin.com/in/maebert",
  "Continuous context and retrieval quality",
  """Hi Manu,

Hyperspell's continuous learning idea, where relevant answers reinforce the context of future queries, is the difference between a search index and something that behaves like memory. My closest build is Mnemostack: tree-sitter parsing, FAISS HNSW and BM25 fusion, call-graph BFS for retrieval, exposed as eight MCP tools with 150+ tests. Getting recall right without drifting into noise was most of the work, and that tradeoff is the one your product has to manage at company scale.

I'm a UIUC CS sophomore (May 2028) interested in a Summer 2027 engineering internship. Would you be open to a short conversation about the engineering work at Hyperspell?""",
  "https://hyperspell.com/")

e("CT-0305","traceroot","Xinwei He","linkedin_message","https://www.linkedin.com/in/xinwei-he-586512134/",
  "Trace to detector to verified patch",
  """Hi Xinwei,

traceroot closing the loop from trace to detector to a coding agent that reproduces the failure in a sandbox and verifies a patch against evals is the version of agent observability that actually changes behavior. In GroundWorks at UIUC I worked on the failure side: 30 perturbation operators, 1,040 paired evaluations across five agents, about 47% failure after mid-task changes. I also built Meter, a FastAPI LLM proxy with per-run token and cost accounting, which is the kind of data your traces surface.

I'm a CS sophomore at UIUC (May 2028) looking for a Summer 2027 engineering internship. Would you be open to a short conversation about contributing this summer?""",
  "https://traceroot.ai/")

e("CT-0306","Dedalus Labs","Cathy Di","linkedin_message","https://www.linkedin.com/in/cathydi",
  "50ms agent VMs and service-layer correctness",
  """Hi Cathy,

Dedalus Machines booting a full Linux VM in 50ms with persistent storage and VM-level isolation is a systems problem I would enjoy. My relevant work is heavier on the service layer: Meter is a FastAPI LLM cost-governance proxy with reservation and ledger accounting, SSE parsing, a circuit breaker, and Docker plus GitHub Actions deployment. Alpha Engine is a deterministic research engine with CLI, HTTP, and MCP interfaces and 1,009 tests. I like infrastructure where correctness and latency are both visible.

I'm a UIUC CS sophomore (May 2028) applying for Summer 2027 engineering internships. Would Dedalus consider a student engineer this summer?""",
  "https://www.dedaluslabs.ai/")

e("CT-0307","Dedalus Labs","Windsor Nguyen","linkedin_message","https://linkedin.com/in/windsornguyen",
  "Snapshot, restore, and explicit failure states",
  """Hi Windsor,

Scale to zero with free sleep and instant wake sounds simple until you own the snapshot and restore path. I have not built a hypervisor, but I have built systems where state transitions had to be exact: Meter, a FastAPI LLM cost-governance proxy with reservation and ledger accounting, and Alpha Engine, a deterministic research engine with no-lookahead backtesting and 1,009 tests. Both were exercises in making failure states explicit rather than hoping they do not happen.

I'm a UIUC CS sophomore (May 2028) interested in a Summer 2027 engineering internship. Would you be open to a short conversation about what Dedalus needs this summer?""",
  "https://www.dedaluslabs.ai/")

e("CT-0308","Ambral","Sam Brickman","linkedin_message","https://www.linkedin.com/in/sam-brickman-086341136/",
  "Production traces into evals and model choice",
  """Hi Sam,

Ambral turning production traffic into evals and then using them to decide when a cheaper model clears the quality bar is the cost problem I have been working on from the other side. I built Meter, a FastAPI LLM cost-governance proxy with reservation and ledger accounting, streaming SSE handling, a circuit breaker, and per-run cost tracking. Ambral's version is harder, because quality rather than just budget decides the routing.

I'm a CS sophomore at UIUC (May 2028) looking for a Summer 2027 engineering internship. Would you be open to a short conversation about the engineering work at Ambral this summer?""",
  "https://www.ambral.com/")

e("CT-0309","Ambral","Jack Stettner","linkedin_message","https://www.linkedin.com/in/jackstettner/",
  "An OpenAI-compatible endpoint is harder than it looks",
  """Hi Jack,

Ambral's integration story, change the base URL and keep everything else, is the right constraint for adoption, and capturing every call, tool invocation, and outcome as a trace is what makes the evals possible later. I built Meter as an OpenAI-compatible FastAPI proxy, so I know the work behind that promise: reservation and ledger accounting, SSE streaming, timeouts, and a circuit breaker. I also ran 1,040 paired agent evaluations in GroundWorks at UIUC.

I'm a UIUC CS sophomore (May 2028) interested in a Summer 2027 engineering internship. Would you be open to a short conversation about Ambral this summer?""",
  "https://www.ambral.com/")

e("CT-0310","Attune","Xin Ding","email","team@attunehq.com",
  "API budget enforcement and the Meter proxy",
  """Hi Xin,

Tidegate enforcing a budget on every API call is almost exactly the problem I built Meter for: a FastAPI LLM cost-governance proxy with reservation and ledger accounting, per-run token and cost tracking, streaming SSE parsing, and a circuit breaker for upstream failures. Mine was scoped to model calls inside one product. Tidegate has to do it across whatever a customer's stack calls, which is a harder audit and enforcement problem. A budget check that can be bypassed is worse than none, and that is the constraint I would want to work on.

I'm a CS sophomore at UIUC (May 2028) applying for Summer 2027 engineering internships. Would Attune consider a student engineer this summer, on Tidegate or elsewhere?""",
  "https://attunehq.com")



# Batch 8: harvested company emails (2026-12-06). needs_review.
e("CT-0311","1stCollab","1stCollab team","email","hello@1stcollab.com",
  "ScrollEat and RecallRush at 1stCollab",
  """Hi 1stCollab team,

I have been looking at 1stCollab: Performance-Optimized Influencer Marketing at Scale. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://www.1stcollab.com/")

e("CT-0312","Adapted","Adapted team","email","hello@adapted.app",
  "ScrollEat and RecallRush at Adapted",
  """Hi Adapted team,

Your team at Adapted is working on this: AI physical therapy for athletes. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://adapted.app/")

e("CT-0313","Adri AI","Adri AI team","email","founders@getadri.ai",
  "ScrollEat and RecallRush at Adri AI",
  """Hi Adri AI team,

Adri AI keeps coming up for me: Your AI Partner for SAP Development. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://www.getadri.ai/")

e("CT-0314","Alai","Alai team","email","founders@getalai.com",
  "ScrollEat and RecallRush at Alai",
  """Hi Alai team,

The problem Alai is taking on is this: Create high quality presentations quickly using AI. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://getalai.com/")

e("CT-0315","Andy AI","Andy AI team","email","hello@with-andy.com",
  "Mnemostack code retrieval at Andy AI",
  """Hi Andy AI team,

I have been looking at Andy AI: Faster clinical documentation for home health nurses. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://with-andy.com/")

e("CT-0316","Arcimus","Hussein Syed","email","hussein@arcimus.com",
  "ScrollEat and RecallRush at Arcimus",
  """Hi Hussein,

Your team at Arcimus is working on this: A stream of engineering candidates who ship. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://www.arcimus.com/")

e("CT-0317","Artie","Artie team","email","hi@artie.com",
  "Meter LLM gateway at Artie",
  """Hi Artie team,

Artie keeps coming up for me: Software that streams data from databases to warehouses in real-time. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://www.artie.com/")

e("CT-0318","Artisan","Artisan team","email","hello@artisan.co",
  "Alpha Engine at Artisan",
  """Hi Artisan team,

The problem Artisan is taking on is this: AI employees that take on real work, starting with sales. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://www.artisan.co/contact-us")

e("CT-0319","Attunement","Attunement team","email","partners@attunement.ai",
  "Mnemostack code retrieval at Attunement",
  """Hi Attunement team,

I have been looking at Attunement: Attunement turns fragmented behavioral health records into structured…. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://attunementclinical.com")

e("CT-0320","Automorphic","Automorphic team","email","founders@automorphic.ai",
  "Mnemostack code retrieval at Automorphic",
  """Hi Automorphic team,

Your team at Automorphic is working on this: Infuse knowledge into language models with just 10 samples. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://automorphic.ai/")

e("CT-0321","Backdrop","Backdrop team","email","hello@backdropagent.com",
  "ScrollEat and RecallRush at Backdrop",
  """Hi Backdrop team,

Backdrop keeps coming up for me: Building your AI coworkers for any team, workflow, or industry. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://www.backdropagent.com/")

e("CT-0322","Benchmark","Benchmark team","email","hello@withbenchmark.com",
  "Meter LLM gateway at Benchmark",
  """Hi Benchmark team,

The problem Benchmark is taking on is this: Decision infrastructure for investment firms. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://www.withbenchmark.com/")

e("CT-0323","Bilanc","Bilanc team","email","hello@bilanc.co",
  "ScrollEat and RecallRush at Bilanc",
  """Hi Bilanc team,

I have been looking at Bilanc: AI-Powered Engineering Productivity. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://bilanc.co/")

e("CT-0324","Bluedot","Bluedot team","email","info@thebluedot.co",
  "Alpha Engine at Bluedot",
  """Hi Bluedot team,

Your team at Bluedot is working on this: Bluedot is a single payment platform for EV drivers and fleets. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://www.thebluedot.co/")

e("CT-0325","Blyss","Blyss team","email","founders@blyss.dev",
  "ScrollEat and RecallRush at Blyss",
  """Hi Blyss team,

Blyss keeps coming up for me: End-to-end encrypted AI. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://blyss.dev/")

e("CT-0326","Bolto","Bolto team","email","info@bolto.com",
  "ScrollEat and RecallRush at Bolto",
  """Hi Bolto team,

The problem Bolto is taking on is this: AI Powered All-In-One Payroll, HR + Recruiting. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://www.bolto.com/")

e("CT-0327","Breez Labs","Breez Labs team","email","founders@breezlabs.com",
  "GroundWorks agent evals at Breez Labs",
  """Hi Breez Labs team,

I have been looking at Breez Labs: Helping Companies Deploy Email Agents in High Trust Domains. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://www.breezlabs.com/")

e("CT-0328","camfer","camfer team","email","founders@camfer.dev",
  "ScrollEat and RecallRush at camfer",
  """Hi camfer team,

Your team at camfer is working on this: Building the world’s first AI mechanical engineer. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://camfer.dev/")

e("CT-0329","Cardinal Gray","Muhammad Khattak","email","muhammad@cardinalgray.com",
  "ScrollEat and RecallRush at Cardinal Gray",
  """Hi Muhammad,

Cardinal Gray keeps coming up for me: Streamlined DMV lien filing for auto lenders. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://www.cardinalgray.com/")

e("CT-0330","Cedalio","Cedalio team","email","info@cedalio.com",
  "GroundWorks agent evals at Cedalio",
  """Hi Cedalio team,

The problem Cedalio is taking on is this: AI agents that automate AP, procurement, and finance. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://www.cedalio.com/")

e("CT-0331","Cedana","Cedana team","email","contact@cedana.ai",
  "ScrollEat and RecallRush at Cedana",
  """Hi Cedana team,

I have been looking at Cedana: Fast, reliable, reproducible AI with GPU live migration. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://cedana.com/")

e("CT-0332","Cembla","Cembla team","email","contact@cembla.com",
  "ScrollEat and RecallRush at Cembla",
  """Hi Cembla team,

Your team at Cembla is working on this: AI for legal & government. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://www.cembla.com/")

e("CT-0333","Centauri AI","Centauri AI team","email","contact@centauri-ai.tech",
  "GroundWorks agent evals at Centauri AI",
  """Hi Centauri AI team,

Centauri AI keeps coming up for me: Helps teams work effectively with AI coding agents. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://centauri-ai.tech/")

e("CT-0334","Chart","Chart team","email","info@trychart.com",
  "GroundWorks agent evals at Chart",
  """Hi Chart team,

The problem Chart is taking on is this: Realtime Access to Verified Tax Records. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://www.trychart.com/")

e("CT-0335","Cheers","Cheers team","email","info@cheers.tech",
  "ScrollEat and RecallRush at Cheers",
  """Hi Cheers team,

I have been looking at Cheers: Helping AI choose the best local business. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://www.cheers.tech/")

e("CT-0336","ClaimSorted","ClaimSorted team","email","info@claimsorted.com",
  "ScrollEat and RecallRush at ClaimSorted",
  """Hi ClaimSorted team,

Your team at ClaimSorted is working on this: Making it easy for insurance companies to process claims. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://claimsorted.com/")

e("CT-0337","Clarum","Anton Otaner","email","anton@clarum.ai",
  "Mnemostack code retrieval at Clarum",
  """Hi Anton,

Clarum keeps coming up for me: AI agents for private market diligence, monitoring, and reporting. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://clarum.ai/")

e("CT-0338","Cloudglue","Cloudglue team","email","hello@cloudglue.dev",
  "Mnemostack code retrieval at Cloudglue",
  """Hi Cloudglue team,

The problem Cloudglue is taking on is this: The video context layer for AI. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://cloudglue.dev/")

e("CT-0339","Cognitio Labs","Cognitio Labs team","email","hello@cognitioiq.com",
  "ScrollEat and RecallRush at Cognitio Labs",
  """Hi Cognitio Labs team,

I have been looking at Cognitio Labs: AI back office for food product quality and manufacturing teams. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://www.cognitioiq.com/")

e("CT-0340","Coldreach","Coldreach team","email","shen@coldreach.ai",
  "ScrollEat and RecallRush at Coldreach",
  """Hi Coldreach team,

Your team at Coldreach is working on this: Find the best leads with custom intent signals. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://coldreach.ai/")

e("CT-0341","CombineHealth","CombineHealth team","email","info@combinehealth.ai",
  "ScrollEat and RecallRush at CombineHealth",
  """Hi CombineHealth team,

CombineHealth keeps coming up for me: Automating Healthcare Revenue Cycle Management with AI Workforce. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://www.combinehealth.ai/")

e("CT-0342","Common Paper","Common Paper team","email","team@commonpaper.com",
  "ScrollEat and RecallRush at Common Paper",
  """Hi Common Paper team,

The problem Common Paper is taking on is this: The SAFE for commercial contracts. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://commonpaper.com/")

e("CT-0343","Constructable","Constructable team","email","info@constructable.ai",
  "ScrollEat and RecallRush at Constructable",
  """Hi Constructable team,

I have been looking at Constructable: Building the next Procore. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://constructable.ai/contact")

e("CT-0344","Consul","Consul team","email","hello@onconsul.com",
  "ScrollEat and RecallRush at Consul",
  """Hi Consul team,

Your team at Consul is working on this: The Stablecoin Payouts Platform. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://onconsul.com/")

e("CT-0346","Copper Health","Copper Health team","email","hello@copperhealth.co",
  "GroundWorks agent evals at Copper Health",
  """Hi Copper Health team,

The problem Copper Health is taking on is this: Modern patient engagement and remote therapeutic monitoring platform. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://copperhealth.co/")

e("CT-0347","Coval","Brooke Hopkins","email","brooke@coval.dev",
  "GroundWorks agent evals at Coval",
  """Hi Brooke,

I have been looking at Coval: Simulation & Evaluation that scales voice and chat AI agents. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://www.coval.ai/")

e("CT-0348","DigitalCarbon","DigitalCarbon team","email","founders@digitalcarbon.ai",
  "ScrollEat and RecallRush at DigitalCarbon",
  """Hi DigitalCarbon team,

Your team at DigitalCarbon is working on this: Transform Images And Videos Into Immersive 3D With AI. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://www.digitalcarbon.ai/")

e("CT-0349","Dodo","Dodo team","email","founders@dodo.ai",
  "GroundWorks agent evals at Dodo",
  """Hi Dodo team,

Dodo keeps coming up for me: AI agents that handle communications for clinics. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://dodo.ai/contact/")

e("CT-0350","Downlink","Downlink team","email","hello@downlink.dev",
  "Meter LLM gateway at Downlink",
  """Hi Downlink team,

The problem Downlink is taking on is this: Make your LLMs 3x faster. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://downlink.dev/")

e("CT-0351","Draftaid","Draftaid team","email","contactus@draftaid.io",
  "Meter LLM gateway at Draftaid",
  """Hi Draftaid team,

I have been looking at Draftaid: Go from 3D models to CAD drawings using AI. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://draftaid.io/")

e("CT-0352","DryMerge","DryMerge team","email","founders@drymerge.com",
  "Alpha Engine at DryMerge",
  """Hi DryMerge team,

Your team at DryMerge is working on this: AI that updates your CRM for you. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://drymerge.com/contact")

e("CT-0353","Duckie","Duckie team","email","hello@duckie.ai",
  "GroundWorks agent evals at Duckie",
  """Hi Duckie team,

Duckie keeps coming up for me: Build AI Support Agents in Minutes. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://duckie.ai/")

e("CT-0354","Educato","Educato team","email","hey@educato.com",
  "ScrollEat and RecallRush at Educato",
  """Hi Educato team,

The problem Educato is taking on is this: Worldwide exam-prep platform. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://www.educato.com/lang/en")

e("CT-0356","Ellipsis","Ellipsis team","email","team@ellipsis.dev",
  "GroundWorks agent evals at Ellipsis",
  """Hi Ellipsis team,

Your team at Ellipsis is working on this: Model Agnostic Managed Agent Platform. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://www.ellipsis.dev/support")

e("CT-0357","Empirical Health","Empirical Health team","email","hello@empirical.health",
  "ScrollEat and RecallRush at Empirical Health",
  """Hi Empirical Health team,

Empirical Health keeps coming up for me: Don't die of heart disease. Empirical is the first AI-native heart…. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://www.empirical.health/contact")

e("CT-0358","Fairway Health","Moses Im","email","moses@fairwayhealth.co",
  "ScrollEat and RecallRush at Fairway Health",
  """Hi Moses,

The problem Fairway Health is taking on is this: AI Co-Pilot for Health Insurers to Authorize Treatment Faster. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://www.fairwayhealth.co/contact-us")

e("CT-0359","Feldy","Zayne Sagar","email","zayne@feldy.ai",
  "ScrollEat and RecallRush at Feldy",
  """Hi Zayne,

I have been looking at Feldy: Field-First AI for home services. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://feldy.ai/about")

e("CT-0360","Fiber AI","Adi Agashe","email","adi@fiber.ai",
  "Meter LLM gateway at Fiber AI",
  """Hi Adi,

Your team at Fiber AI is working on this: The freshest data APIs for AI sales, recruiting, & growth products. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://www.fiber.ai/integrations#apis")

e("CT-0361","Flint","Flint team","email","trevor@flintk12.com",
  "ScrollEat and RecallRush at Flint",
  """Hi Flint team,

Flint keeps coming up for me: Personalized learning built for schools. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://flintk12.com/contact-us")

e("CT-0362","Forge","Forge team","email","hello@forgehq.com",
  "ScrollEat and RecallRush at Forge",
  """Hi Forge team,

The problem Forge is taking on is this: AI native freight forwarder and customs broker. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://www.forgehq.com/")

e("CT-0364","Gauge","Gauge team","email","company@withgauge.com",
  "ScrollEat and RecallRush at Gauge",
  """Hi Gauge team,

Your team at Gauge is working on this: Gauge helps you get recommended and implemented by AI. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://www.withgauge.com/")

e("CT-0365","Glide","Glide team","email","founders@buildwithglide.com",
  "Meter LLM gateway at Glide",
  """Hi Glide team,

Glide keeps coming up for me: Crypto Deposits, Wallet Funding, and Pay-with-crypto Infra. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://buildwithglide.com/")

e("CT-0366","GloGlo","GloGlo team","email","contact@gloglo.com",
  "ScrollEat and RecallRush at GloGlo",
  """Hi GloGlo team,

The problem GloGlo is taking on is this: Solving autoimmune diseases with AI, starting with type 1 diabetes. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://gloglo.com/")

e("CT-0367","Gooseworks","Gooseworks team","email","goose@gooseworks.ai",
  "ScrollEat and RecallRush at Gooseworks",
  """Hi Gooseworks team,

I have been looking at Gooseworks: Self-Improving Marketing Harness. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://gooseworks.ai/")

e("CT-0368","Guide Labs","Guide Labs team","email","info@guidelabs.ai",
  "GroundWorks agent evals at Guide Labs",
  """Hi Guide Labs team,

Your team at Guide Labs is working on this: Frontier models and agents you can learn from, audit, and steer. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://www.guidelabs.ai/")

e("CT-0369","Hadrius","Hadrius team","email","hello@hadrius.com",
  "ScrollEat and RecallRush at Hadrius",
  """Hi Hadrius team,

Hadrius keeps coming up for me: Automating Securities Compliance. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://www.hadrius.com/")

e("CT-0370","Healia","Healia team","email","info@healiahealth.com",
  "ScrollEat and RecallRush at Healia",
  """Hi Healia team,

The problem Healia is taking on is this: Modern health insurance for dual income families. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://healiahealth.com/")

e("CT-0371","Helicone","Helicone team","email","contact@helicone.ai",
  "GroundWorks agent evals at Helicone",
  """Hi Helicone team,

I have been looking at Helicone: LLM Observability for Developers. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://www.helicone.ai/")

e("CT-0372","Hexclave","Hexclave team","email","team@hexclave.com",
  "Meter LLM gateway at Hexclave",
  """Hi Hexclave team,

Your team at Hexclave is working on this: The user infrastructure platform. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://www.hexclave.com/")

e("CT-0373","Hippo Scribe","Hippo Scribe team","email","hello@gethipposcribe.com",
  "Mnemostack code retrieval at Hippo Scribe",
  """Hi Hippo Scribe team,

Hippo Scribe keeps coming up for me: AI assisted documentation for PT/OT/SLP. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://gethipposcribe.com/")

e("CT-0374","ideate.xyz","ideate.xyz team","email","founders@ideate.xyz",
  "ScrollEat and RecallRush at ideate.xyz",
  """Hi ideate.xyz team,

The problem ideate.xyz is taking on is this: ideate.xyz is an AI-powered 3D art suite on the web. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://ideate.xyz/")

e("CT-0375","Kino AI","Kino AI team","email","hello@kino.ai",
  "GroundWorks agent evals at Kino AI",
  """Hi Kino AI team,

I have been looking at Kino AI: A video editor your team and coding agents work in together. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://kino.ai/")

e("CT-0377","LaunchFlow","Josh Tanke","email","josh@launchflow.com",
  "GroundWorks agent evals at LaunchFlow",
  """Hi Josh,

LaunchFlow keeps coming up for me: Collaborative workspace for internal tools and agents. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://www.launchflow.com/")

e("CT-0378","Layup","Layup team","email","hello@layuplabs.ai",
  "ScrollEat and RecallRush at Layup",
  """Hi Layup team,

The problem Layup is taking on is this: Guide your users. Right in your product. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://layuplabs.ai/")

e("CT-0379","Letterbook","Letterbook team","email","hello@letterbook.ai",
  "ScrollEat and RecallRush at Letterbook",
  """Hi Letterbook team,

I have been looking at Letterbook: AI-native customer support platform. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://www.letterbook.ai/contact")

e("CT-0380","Lightski","Lightski team","email","founders@lightski.com",
  "Mnemostack code retrieval at Lightski",
  """Hi Lightski team,

Your team at Lightski is working on this: Transform Document Workflows with AI Agents. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://www.lightski.com/")

e("CT-0381","Linum","Linum team","email","hello@linum.ai",
  "ScrollEat and RecallRush at Linum",
  """Hi Linum team,

Linum keeps coming up for me: type text, dream video. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://www.linum.ai/contact")

e("CT-0382","Lucible","Lucible team","email","info@luciblefi.com",
  "ScrollEat and RecallRush at Lucible",
  """Hi Lucible team,

The problem Lucible is taking on is this: Combined checking and investment account. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://www.luciblefi.com/")

e("CT-0383","Lumetric","Lumetric team","email","founders@lumetric.ai",
  "ScrollEat and RecallRush at Lumetric",
  """Hi Lumetric team,

I have been looking at Lumetric: The AI Analyst For Deal Teams. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://www.lumetric.ai/")

e("CT-0384","Magic Loops","Magic Loops team","email","humans@magicloops.dev",
  "ScrollEat and RecallRush at Magic Loops",
  """Hi Magic Loops team,

Your team at Magic Loops is working on this: Program computers with natural language. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://magicloops.dev/")

e("CT-0385","Metalware","Metalware team","email","info@metalware.com",
  "Meter LLM gateway at Metalware",
  """Hi Metalware team,

Metalware keeps coming up for me: Firmware cybersecurity. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://www.metalware.com/")

e("CT-0386","Metofico","Metofico team","email","info@metofico.com",
  "Mnemostack code retrieval at Metofico",
  """Hi Metofico team,

The problem Metofico is taking on is this: No Code Data Analysis for Life Science Research. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://www.metofico.com/")

e("CT-0387","Middleware","Middleware team","email","hello@middleware.io",
  "GroundWorks agent evals at Middleware",
  """Hi Middleware team,

I have been looking at Middleware: AI-based full stack observability platform. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://middleware.io/contact-us/")

e("CT-0388","Miden","Miden team","email","info@miden.co",
  "Alpha Engine at Miden",
  """Hi Miden team,

Your team at Miden is working on this: Card issuer processor and banking stack for businesses in Sub-…. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://www.miden.co/")

e("CT-0389","Miracle","Miracle team","email","info@miracleml.com",
  "ScrollEat and RecallRush at Miracle",
  """Hi Miracle team,

Miracle keeps coming up for me: Accelerate clinical trials with real-time, actionable insights. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://www.miracleml.com/")

e("CT-0390","Morph","Morph team","email","info@morphllm.com",
  "GroundWorks agent evals at Morph",
  """Hi Morph team,

The problem Morph is taking on is this: Fast Models Optimized for Coding Agents. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://www.morphllm.com/")

e("CT-0391","NanoCorp","NanoCorp team","email","contact@nanocorp.so",
  "ScrollEat and RecallRush at NanoCorp",
  """Hi NanoCorp team,

I have been looking at NanoCorp: Autonomous Companies Run by AI Working While You Sleep. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://www.nanocorp.so/")

e("CT-0392","Navier AI","Navier AI team","email","careers@navier.ai",
  "GroundWorks agent evals at Navier AI",
  """Hi Navier AI team,

Your team at Navier AI is working on this: Agent-Driven Engineering. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://navier.ai:443/")

e("CT-0393","Nuanced","Ayman Nadeem","email","ayman@nuanced.dev",
  "ScrollEat and RecallRush at Nuanced",
  """Hi Ayman,

Nuanced keeps coming up for me: the AI coding app for thinking. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://www.nuanced.dev/")

e("CT-0394","OffDeal","OffDeal team","email","info@offdeal.io",
  "Alpha Engine at OffDeal",
  """Hi OffDeal team,

The problem OffDeal is taking on is this: AI-native investment bank for small businesses. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://offdeal.io/")

e("CT-0395","Ohm","Ohm team","email","hello@ohm.ai",
  "GroundWorks agent evals at Ohm",
  """Hi Ohm team,

I have been looking at Ohm: Ohm helps engineering teams accelerate hardware development & testing. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://www.ohm.ai/contact")

e("CT-0396","OneText","OneText team","email","hi@onetext.com",
  "Alpha Engine at OneText",
  """Hi OneText team,

Your team at OneText is working on this: Frictionless payments via SMS. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://home.onetext.com")

e("CT-0397","Onyx","Onyx team","email","hello@onyx.app",
  "ScrollEat and RecallRush at Onyx",
  """Hi Onyx team,

Onyx keeps coming up for me: Open Source AI Chat. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://onyx.app/contact")

e("CT-0398","Overheard","Overheard team","email","hello@withoverheard.com",
  "Mnemostack code retrieval at Overheard",
  """Hi Overheard team,

The problem Overheard is taking on is this: AI-run customer research at scale. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://withoverheard.com/")

e("CT-0399","Panelytic","Panelytic team","email","founders@panelytic.com",
  "Meter LLM gateway at Panelytic",
  """Hi Panelytic team,

I have been looking at Panelytic: Payment infrastructure for machines. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://panelytic.com/")

e("CT-0400","ParadeDB","ParadeDB team","email","hello@paradedb.com",
  "ScrollEat and RecallRush at ParadeDB",
  """Hi ParadeDB team,

Your team at ParadeDB is working on this: You should just use Postgres. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://www.paradedb.com/")

e("CT-0401","Persana AI","Persana AI team","email","contact@persana.ai",
  "GroundWorks agent evals at Persana AI",
  """Hi Persana AI team,

Persana AI keeps coming up for me: Sales Agents with 100+ data sources to close more deals. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://persana.ai/")

e("CT-0402","Persist AI","Persist AI team","email","info@persist-ai.com",
  "ScrollEat and RecallRush at Persist AI",
  """Hi Persist AI team,

The problem Persist AI is taking on is this: Developing long-lasting drug formulations 50% faster. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://www.persist.ai/")

e("CT-0403","Piramidal","Piramidal team","email","info@piramidal.ai",
  "Meter LLM gateway at Piramidal",
  """Hi Piramidal team,

I have been looking at Piramidal: Foundation Models for the Brain. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://piramidal.ai/contact-us/")

e("CT-0404","PointOne","PointOne team","email","team@pointone.com",
  "ScrollEat and RecallRush at PointOne",
  """Hi PointOne team,

Your team at PointOne is working on this: AI Time Platform for Law Firms. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://pointone.com/")

e("CT-0405","Portalform","Portalform team","email","team@portalform.com",
  "ScrollEat and RecallRush at Portalform",
  """Hi Portalform team,

Portalform keeps coming up for me: Build and host internal tools. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://portalform.com/")

e("CT-0406","refine","refine team","email","info@refine.dev",
  "ScrollEat and RecallRush at refine",
  """Hi refine team,

The problem refine is taking on is this: Open-source Retool for enterprise. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://refine.dev/")

e("CT-0407","Reform","Reform team","email","team@reformhq.com",
  "GroundWorks agent evals at Reform",
  """Hi Reform team,

I have been looking at Reform: AI Agents for high-stakes work. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://www.reformhq.com/")

e("CT-0408","Respan","Respan team","email","team@respan.ai",
  "GroundWorks agent evals at Respan",
  """Hi Respan team,

Your team at Respan is working on this: Open-source, extensible AI gateway with observability and evals. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://www.respan.ai/contact")

e("CT-0409","Reworkd","Srijan Subedi","email","srijan@reworkd.ai",
  "Meter LLM gateway at Reworkd",
  """Hi Srijan,

Reworkd keeps coming up for me: The simplest way to extract web data at scale. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://www.reworkd.ai/")

e("CT-0410","rex.fit","rex.fit team","email","hello@rex.fit",
  "ScrollEat and RecallRush at rex.fit",
  """Hi rex.fit team,

The problem rex.fit is taking on is this: Automating nutrition tracking. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://www.rex.fit/")

e("CT-0411","RunLocal AI","RunLocal AI team","email","founders@runlocal.ai",
  "GroundWorks agent evals at RunLocal AI",
  """Hi RunLocal AI team,

I have been looking at RunLocal AI: AI agent that optimizes inference for embedded compute like Jetson. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://www.runlocal.ai/")

e("CT-0412","Ryse","Ryse team","email","contact@rysemarket.com",
  "ScrollEat and RecallRush at Ryse",
  """Hi Ryse team,

Your team at Ryse is working on this: The secondary market for real estate leases. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://www.rysemarket.com/")

e("CT-0413","Sage Care","Sage Care team","email","team@sagecare.ai",
  "ScrollEat and RecallRush at Sage Care",
  """Hi Sage Care team,

Sage Care keeps coming up for me: Automating home care agency operations with AI. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://www.sagecare.ai/")

e("CT-0414","Santé","Santé team","email","hello@santehq.com",
  "ScrollEat and RecallRush at Santé",
  """Hi Santé team,

The problem Santé is taking on is this: All-in-one POS for liquor stores. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://www.santehq.com/")

e("CT-0415","Saphira AI","Akshay Chalana","email","akshay@saphira.ai",
  "ScrollEat and RecallRush at Saphira AI",
  """Hi Akshay,

I have been looking at Saphira AI: The Enablement Layer for Physical AI. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://www.saphira.ai/")

e("CT-0416","Scanbase","Scanbase team","email","careers@scanbase.com",
  "GroundWorks agent evals at Scanbase",
  """Hi Scanbase team,

Your team at Scanbase is working on this: The API for Diagnostic Test Analysis (COVID-19, FLU, RSV, STD,…. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://www.scanbase.com/contact")

e("CT-0417","Scritch","Scritch team","email","team@scritchai.com",
  "ScrollEat and RecallRush at Scritch",
  """Hi Scritch team,

Scritch keeps coming up for me: AI operating system for veterinary care. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://www.scritchai.com/")

e("CT-0418","SID","SID team","email","hello@sid.ai",
  "Mnemostack code retrieval at SID",
  """Hi SID team,

The problem SID is taking on is this: AI research center for retrieval. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://www.sid.ai/")

e("CT-0419","Silimate","Silimate team","email","thomas@silimate.com",
  "GroundWorks agent evals at Silimate",
  """Hi Silimate team,

I have been looking at Silimate: Fast, efficient agents for chip design and debug. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://www.silimate.com/contact")

e("CT-0420","Silurian","Silurian team","email","contact@silurian.ai",
  "Meter LLM gateway at Silurian",
  """Hi Silurian team,

Your team at Silurian is working on this: Silurian AI develops AI-driven Earth simulation models, starting with weather forecasting, to enhance decision-making across sectors like energy,. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://silurian.ai/contact")

e("CT-0421","Simbie AI","Simbie AI team","email","founders@simbie.ai",
  "ScrollEat and RecallRush at Simbie AI",
  """Hi Simbie AI team,

Simbie AI keeps coming up for me: We get patients to their next appointment. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://www.simbie.ai/")

e("CT-0423","sizeless","sizeless team","email","founders@sizeless.co",
  "Meter LLM gateway at sizeless",
  """Hi sizeless team,

I have been looking at sizeless: The spatial AI to plan, build and maintain the world's infrastructure. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://sizeless.co/")

e("CT-0424","Skyhook","Skyhook team","email","contact@skyhook.io",
  "GroundWorks agent evals at Skyhook",
  """Hi Skyhook team,

Your team at Skyhook is working on this: Radar: the missing Kubernetes interface for humans and agents. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://www.skyhook.io/")

e("CT-0425","Sonia","Sonia team","email","jobs@soniahealth.com",
  "ScrollEat and RecallRush at Sonia",
  """Hi Sonia team,

Sonia keeps coming up for me: Validated mental health support in your pocket, anytime. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://soniahealth.com/")

e("CT-0426","Sorcerer","Sorcerer team","email","team@sorcerer.earth",
  "ScrollEat and RecallRush at Sorcerer",
  """Hi Sorcerer team,

The problem Sorcerer is taking on is this: Building a nervous system for the atmosphere. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://www.sorcerer.earth/")

e("CT-0427","Soundry AI","Soundry AI team","email","founders@soundry.ai",
  "ScrollEat and RecallRush at Soundry AI",
  """Hi Soundry AI team,

I have been looking at Soundry AI: Remix any song into any style. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://soundry.ai/")

e("CT-0428","Stardrift","Leila Clark","email","leila@stardrift.ai",
  "ScrollEat and RecallRush at Stardrift",
  """Hi Leila,

Your team at Stardrift is working on this: AI travel planner. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://stardrift.ai/about")

e("CT-0429","Strada","Strada team","email","info@getstrada.com",
  "GroundWorks agent evals at Strada",
  """Hi Strada team,

Strada keeps coming up for me: AI agents that run insurance operations. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://www.getstrada.com/")

e("CT-0430","Structured Labs","Structured Labs team","email","founders@structuredlabs.com",
  "GroundWorks agent evals at Structured Labs",
  """Hi Structured Labs team,

The problem Structured Labs is taking on is this: The publishing layer for the agentic internet. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://structuredlabs.com/")

e("CT-0431","Superunit","Superunit team","email","hello@superunit.com",
  "ScrollEat and RecallRush at Superunit",
  """Hi Superunit team,

I have been looking at Superunit: Faster, more profitable background checks with AI. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://www.superunit.com/")

e("CT-0432","Synnax","Synnax team","email","info@synnaxlabs.com",
  "Meter LLM gateway at Synnax",
  """Hi Synnax team,

Your team at Synnax is working on this: Unified Hardware Control and Data Processing Software. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://www.synnaxlabs.com/")

e("CT-0433","TableFlow","TableFlow team","email","hey@tableflow.com",
  "Meter LLM gateway at TableFlow",
  """Hi TableFlow team,

TableFlow keeps coming up for me: AI Teammates for Data Tasks. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://tableflow.com/")

e("CT-0434","Tekton Dynamics","Tekton Dynamics team","email","careers@tekton-dynamics.com",
  "ScrollEat and RecallRush at Tekton Dynamics",
  """Hi Tekton Dynamics team,

The problem Tekton Dynamics is taking on is this: AI control layer for welding robots. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://tekton-dynamics.com/")

e("CT-0435","Truewind","Truewind team","email","hiring@trytruewind.com",
  "ScrollEat and RecallRush at Truewind",
  """Hi Truewind team,

I have been looking at Truewind: AI-Powered Accounting. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://www.truewind.ai/careers")

e("CT-0436","Twine","Twine team","email","john@usetwine.com",
  "Alpha Engine at Twine",
  """Hi Twine team,

Your team at Twine is working on this: The AI sales workspace for service businesses. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://www.usetwine.com/")

e("CT-0437","Type","Type team","email","hello@type.ai",
  "ScrollEat and RecallRush at Type",
  """Hi Type team,

Type keeps coming up for me: AI-native storytelling studio. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://type.ai/")

e("CT-0438","Ultra","Ultra team","email","info@ultra.tech",
  "ScrollEat and RecallRush at Ultra",
  """Hi Ultra team,

The problem Ultra is taking on is this: Practical, general-purpose robots for repetitive industrial tasks. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://ultra.tech/contact")

e("CT-0439","Understood Care","Understood Care team","email","hello@understoodcare.com",
  "ScrollEat and RecallRush at Understood Care",
  """Hi Understood Care team,

I have been looking at Understood Care: Healthcare personal assistants for Medicare patients. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://understoodcare.com/")

e("CT-0440","VectorShift","VectorShift team","email","contact@vectorshift.ai",
  "ScrollEat and RecallRush at VectorShift",
  """Hi VectorShift team,

Your team at VectorShift is working on this: AI Operating System for Private Market Investors. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://www.vectorshift.ai/")

e("CT-0441","Veles","Simon Ooley","email","simon@getveles.com",
  "GroundWorks agent evals at Veles",
  """Hi Simon,

Veles keeps coming up for me: CPQ for humans and agents. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "http://www.getveles.com/")

e("CT-0442","Vendora","Vendora team","email","contact@vendora.io",
  "ScrollEat and RecallRush at Vendora",
  """Hi Vendora team,

The problem Vendora is taking on is this: All-in-One Software for the $1T Grocery Industry. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://www.vendora.io/")

e("CT-0443","Warp","Warp team","email","careers@joinwarp.com",
  "ScrollEat and RecallRush at Warp",
  """Hi Warp team,

I have been looking at Warp: AI-native Employee Management Platform for High-Growth Companies. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://www.warp.co/careers")

e("CT-0444","Yuma AI","Yuma AI team","email","hello@yuma.ai",
  "GroundWorks agent evals at Yuma AI",
  """Hi Yuma AI team,

Your team at Yuma AI is working on this: The AI Support Agent for Ecommerce. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://yuma.ai/contact-us")

e("CT-0445","Ångström AI","Ångström AI team","email","info@angstrom-ai.com",
  "ScrollEat and RecallRush at Ångström AI",
  """Hi Ångström AI team,

Ångström AI keeps coming up for me: Gen AI molecular simulations that reproduce wetlab results. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://angstrom-ai.com/")

e("CT-0446","222","Keyan Kazemian","email","keyan@222.place",
  "ScrollEat and RecallRush at 222",
  """Hi Keyan,

The problem 222 is taking on is this: the AI social facilitator for offline human to human interactions. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://news.ycombinator.com/item?id=36964880")

e("CT-0447","Agentic Labs","Maksim Ivanov","email","maksim@agenticlabs.com",
  "ScrollEat and RecallRush at Agentic Labs",
  """Hi Maksim,

I have been looking at Agentic Labs: AI system design tools for dev teams. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://news.ycombinator.com/item?id=39711602")

e("CT-0448","AiSDR","AiSDR team","email","team@aisdr.com",
  "Alpha Engine at AiSDR",
  """Hi AiSDR team,

Your team at AiSDR is working on this: AI that finds the right buyers and books sales meetings. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://aisdr.com/")

e("CT-0449","Autotab","Autotab team","email","founders@autotab.com",
  "GroundWorks agent evals at Autotab",
  """Hi Autotab team,

Autotab keeps coming up for me: AI agents reliable enough to do real work. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://news.ycombinator.com/item?id=40228804")

e("CT-0450","Boundary","Aaron Villalpando Gonzalez","email","aaron@boundaryml.com",
  "ScrollEat and RecallRush at Boundary",
  """Hi Aaron,

The problem Boundary is taking on is this: The programming language for AI. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://news.ycombinator.com/item?id=45803298")

e("CT-0451","Browser Buddy","Jeremy Suh","email","jeremy@browserbuddy.com",
  "ScrollEat and RecallRush at Browser Buddy",
  """Hi Jeremy,

I have been looking at Browser Buddy: A recommendation system for the Internet. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://news.ycombinator.com/item?id=46157618")

e("CT-0453","Centralize","Centralize team","email","founders@usecentralize.com",
  "ScrollEat and RecallRush at Centralize",
  """Hi Centralize team,

Centralize keeps coming up for me: The relationship intelligence platform for enterprise revenue. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://www.usecentralize.com/")

e("CT-0454","Clad","Clad team","email","jobs@withclad.com",
  "Alpha Engine at Clad",
  """Hi Clad team,

The problem Clad is taking on is this: Billing and project management for utility construction. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://news.ycombinator.com/item?id=41467886")

e("CT-0455","Credal.ai","Ravin Thambapillai","email","ravin@credal.ai",
  "Mnemostack code retrieval at Credal.ai",
  """Hi Ravin,

I have been looking at Credal.ai: Context in, Accurate, cost-efficient agents out. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://news.ycombinator.com/item?id=37745356")

e("CT-0456","Dialtone","Dialtone team","email","contact@usedialtone.com",
  "GroundWorks agent evals at Dialtone",
  """Hi Dialtone team,

Your team at Dialtone is working on this: AI Agents for Enterprises. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://www.usedialtone.com/")

e("CT-0458","Firebender","Kevin Tang","email","kevin@firebender.com",
  "GroundWorks agent evals at Firebender",
  """Hi Kevin,

The problem Firebender is taking on is this: Most powerful coding agent for Android engineers. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://news.ycombinator.com/item?id=43270997")

e("CT-0459","Fluently","Fluently team","email","team@getfluently.app",
  "ScrollEat and RecallRush at Fluently",
  """Hi Fluently team,

I have been looking at Fluently: AI language tutor for speaking practice with instant feedback. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://getfluently.app/")

e("CT-0461","Frigade","Eric Brownrout","email","eric@frigade.com",
  "ScrollEat and RecallRush at Frigade",
  """Hi Eric,

Frigade keeps coming up for me: AI-powered product assistance for modern software teams. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://news.ycombinator.com/item?id=35253930")

e("CT-0463","Hamming AI","Sumanyu Sharma","email","sumanyu@hamming.ai",
  "GroundWorks agent evals at Hamming AI",
  """Hi Sumanyu,

I have been looking at Hamming AI: Complete QA platform for voice agents. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://news.ycombinator.com/item?id=41258777")

e("CT-0464","Hatchet","Alexander Belanger","email","alexander@hatchet.run",
  "ScrollEat and RecallRush at Hatchet",
  """Hi Alexander,

Your team at Hatchet is working on this: The orchestration platform for teams who ship. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://news.ycombinator.com/item?id=48362455")

e("CT-0465","Infisical","Infisical team","email","careers@infisical.com",
  "GroundWorks agent evals at Infisical",
  """Hi Infisical team,

Infisical keeps coming up for me: Security infrastructure for developers and agents. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://news.ycombinator.com/item?id=47981052")

e("CT-0466","Inkeep","Inkeep team","email","hi@inkeep.com",
  "Mnemostack code retrieval at Inkeep",
  """Hi Inkeep team,

The problem Inkeep is taking on is this: Build AI Agent teammates and automations in code or no-code. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://news.ycombinator.com/item?id=36767894")

e("CT-0467","InspectMind AI","Aakash Prasad","email","aakash@inspectmind.ai",
  "Mnemostack code retrieval at InspectMind AI",
  """Hi Aakash,

I have been looking at InspectMind AI: AI agent for construction drawings review. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://news.ycombinator.com/item?id=46249932")

e("CT-0468","K-Scale Labs","K-Scale Labs team","email","ben@kscale.dev",
  "ScrollEat and RecallRush at K-Scale Labs",
  """Hi K-Scale Labs team,

Your team at K-Scale Labs is working on this: Open-source humanoid robots. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://news.ycombinator.com/item?id=44024809")

e("CT-0469","Kobalt Labs","Kobalt Labs team","email","hi@kobaltlabs.com",
  "ScrollEat and RecallRush at Kobalt Labs",
  """Hi Kobalt Labs team,

Kobalt Labs keeps coming up for me: AI-powered risk and compliance for financial institutions. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://www.kobaltlabs.com/")

e("CT-0470","Million","Million team","email","founders@million.dev",
  "GroundWorks agent evals at Million",
  """Hi Million team,

The problem Million is taking on is this: Tools for agent verification. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://million.dev/")

e("CT-0471","Momentic","Jeff An","email","jeff@momentic.ai",
  "GroundWorks agent evals at Momentic",
  """Hi Jeff,

I have been looking at Momentic: Mo, the AI QA engineer that bug-bashes your app before every release. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://news.ycombinator.com/item?id=50340863")

e("CT-0472","nCompass Technologies","Diederik Vink","email","diederik.vink@ncompass.tech",
  "ScrollEat and RecallRush at nCompass Technologies",
  """Hi Diederik,

Your team at nCompass Technologies is working on this: Optimize performance on GPUs - 10x faster. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://news.ycombinator.com/item?id=42436359")

e("CT-0473","Nowadays","Anna Sun","email","anna@getnowadays.com",
  "ScrollEat and RecallRush at Nowadays",
  """Hi Anna,

Nowadays keeps coming up for me: AI-native platform for corporate meetings and events. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://news.ycombinator.com/item?id=41735487")

e("CT-0474","Numeral","Numeral team","email","jerry@numeralhq.com",
  "Alpha Engine at Numeral",
  """Hi Numeral team,

The problem Numeral is taking on is this: The AI-native sales tax solution. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://news.ycombinator.com/item?id=47606172")

e("CT-0475","Omnistrate","Omnistrate team","email","founders@omnistrate.com",
  "ScrollEat and RecallRush at Omnistrate",
  """Hi Omnistrate team,

I have been looking at Omnistrate: Build your control plane to deploy your product in your customer VPC…. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://news.ycombinator.com/item?id=41090349")

e("CT-0476","OpenPipe","Kyle Corbitt","email","kyle@openpipe.ai",
  "Meter LLM gateway at OpenPipe",
  """Hi Kyle,

Your team at OpenPipe is working on this: Turn expensive prompts into cheap fine-tuned models. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://news.ycombinator.com/item?id=42922301")

e("CT-0477","Pier","Pier team","email","alex@pier-finance.com",
  "ScrollEat and RecallRush at Pier",
  """Hi Pier team,

Pier keeps coming up for me: Stripe for Credit - Trusted Credit Compliance Partner. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://news.ycombinator.com/item?id=37946244")

e("CT-0478","Pierre","Jacob Thornton","email","jacob@pierre.co",
  "ScrollEat and RecallRush at Pierre",
  """Hi Jacob,

The problem Pierre is taking on is this: Pierre is a new, opinionated, git platform. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://news.ycombinator.com/item?id=47017025")

e("CT-0479","Prosper","Prosper team","email","info@getprosper.ai",
  "GroundWorks agent evals at Prosper",
  """Hi Prosper team,

I have been looking at Prosper: AI Phone Agents for Healthcare Operations. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://www.getprosper.ai/?utm_source=yc&utm_medium=directory&utm_campaign=yc_directory/")

e("CT-0480","Raindrop","Ben Hylak","email","ben@raindrop.ai",
  "GroundWorks agent evals at Raindrop",
  """Hi Ben,

Your team at Raindrop is working on this: Sentry for AI Agents. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://news.ycombinator.com/item?id=49025236")

e("CT-0481","Reflex","Reflex team","email","contact@reflex.dev",
  "ScrollEat and RecallRush at Reflex",
  """Hi Reflex team,

Reflex keeps coming up for me: Build the software you wish existed. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://reflex.dev/press/")

e("CT-0482","Relace","Relace team","email","info@relace.ai",
  "GroundWorks agent evals at Relace",
  """Hi Relace team,

The problem Relace is taking on is this: Models and infra for coding agents. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://news.ycombinator.com/item?id=44111121")

e("CT-0483","Rubbrband","Rubbrband team","email","contact@rubbrband.com",
  "ScrollEat and RecallRush at Rubbrband",
  """Hi Rubbrband team,

I have been looking at Rubbrband: A new kind of creative company. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://www.rubbrband.com/")

e("CT-0484","Shortbread","Fengjiao Peng","email","fengjiao@shortbread.ai",
  "ScrollEat and RecallRush at Shortbread",
  """Hi Fengjiao,

Your team at Shortbread is working on this: Read romance comics. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://news.ycombinator.com/item?id=37798154")

e("CT-0485","Skyvern","Suchintan Singh","email","suchintan@skyvern.com",
  "GroundWorks agent evals at Skyvern",
  """Hi Suchintan,

Skyvern keeps coming up for me: Open Source AI Agent to automate browser workflows via an API. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://news.ycombinator.com/item?id=45627374")

e("CT-0486","Talc","Talc team","email","max@talc.ai",
  "Mnemostack code retrieval at Talc",
  """Hi Talc team,

The problem Talc is taking on is this: Event extraction for Medical Researchers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://news.ycombinator.com/item?id=39058684")

e("CT-0487","Tamarind Bio","Sherry Liu","email","sherry@tamarind.bio",
  "Meter LLM gateway at Tamarind Bio",
  """Hi Sherry,

I have been looking at Tamarind Bio: AI Inference Platform for Drug Discovery. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://news.ycombinator.com/item?id=46484696")

e("CT-0488","Trellis AI","Mac Klinkachorn","email","mac@runtrellis.com",
  "ScrollEat and RecallRush at Trellis AI",
  """Hi Mac,

Your team at Trellis AI is working on this: Accelerate Medication Access with AI. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://news.ycombinator.com/item?id=41237546")

e("CT-0489","Trieve","Nick Khami","email","nick.k@trieve.ai",
  "Mnemostack code retrieval at Trieve",
  """Hi Nick,

Trieve keeps coming up for me: All-in-one API for search, RAG, & recommendations. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://news.ycombinator.com/item?id=41437342")

e("CT-0490","Ubicloud","Ubicloud team","email","info@ubicloud.com",
  "ScrollEat and RecallRush at Ubicloud",
  """Hi Ubicloud team,

The problem Ubicloud is taking on is this: Open source alternative to AWS. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://www.ubicloud.com/contact-us")

e("CT-0493","Vitalize","Sanketh Andhavarapu","email","sanketh@vitalizecare.co",
  "ScrollEat and RecallRush at Vitalize",
  """Hi Sanketh,

Vitalize keeps coming up for me: Transforming how health systems optimize labor. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://news.ycombinator.com/item?id=42018087")

e("CT-0494","Vocode","Vocode team","email","hiring@vocode.dev",
  "ScrollEat and RecallRush at Vocode",
  """Hi Vocode team,

The problem Vocode is taking on is this: Open source Voice AI. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://news.ycombinator.com/item?id=39219436")

e("CT-0495","Webhound","Webhound team","email","team@webhound.ai",
  "Mnemostack code retrieval at Webhound",
  """Hi Webhound team,

I have been looking at Webhound: Long-horizon research agents. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://news.ycombinator.com/item?id=45384436")

e("CT-0496","withHuman","withHuman team","email","hello@withhuman.ai",
  "GroundWorks agent evals at withHuman",
  """Hi withHuman team,

Your team at withHuman is working on this: The Approval Layer for AI Agents. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://withhuman.ai/")

e("CT-0497","Yarn","Jasper Story","email","jasper@yarn.so",
  "GroundWorks agent evals at Yarn",
  """Hi Jasper,

Yarn keeps coming up for me: Yarn is the video product for agentic GTM teams. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://news.ycombinator.com/item?id=39220809")

e("CT-0498","Zelos Cloud","Zelos Cloud team","email","info@zeloscloud.io",
  "Meter LLM gateway at Zelos Cloud",
  """Hi Zelos Cloud team,

The problem Zelos Cloud is taking on is this: The Data Platform for Mission‑Critical Systems. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://zeloscloud.io/")

e("CT-0499","Zuni","George Seabridge","email","george@zuni.app",
  "GroundWorks agent evals at Zuni",
  """Hi George,

I have been looking at Zuni: AI agents for high-value professional work. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://zuni.app/")


# Batch 9: founder emails from site/HN harvest (2026-12-06). needs_review.
e("CT-0500","10x Dental","Aman Garg","email","aman@10xdental.com",
  "Alpha Engine at 10x Dental",
  """Hi Aman,

I have been looking at 10x Dental: AI Sales Teams for Dental Practices. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://10xdental.com/contact")

e("CT-0501","83 Sciences","Ian Naccarella","email","ian@83sciences.ai",
  "Meter LLM gateway at 83 Sciences",
  """Hi Ian,

Your team at 83 Sciences is working on this: AI-native materials discovery powered by unpublished experimental data. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://83sciences.ai")

e("CT-0502","A1Base","Pennie Huang","email","pennie@a1base.com",
  "ScrollEat and RecallRush at A1Base",
  """Hi Pennie,

A1Base keeps coming up for me: The social network layer for AI apps. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://a1base.com/about")

e("CT-0503","Acyclic Labs","Ram Vinjamuri","email","ram@acyclic.dev",
  "GroundWorks agent evals at Acyclic Labs",
  """Hi Ram,

The problem Acyclic Labs is taking on is this: Benchmarks, RL envs and infra for scaling agent swarms. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://acyclic.dev/about")

e("CT-0504","Agentcard","Karen Serfaty","email","karen@agentcard.com",
  "GroundWorks agent evals at Agentcard",
  """Hi Karen,

I have been looking at Agentcard: let agents buy anything online. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://agentcard.com/about")

e("CT-0505","Ageospatial","Maaz Sheikh","email","maaz.sheikh@ageospatial.com",
  "Meter LLM gateway at Ageospatial",
  """Hi Maaz,

Your team at Ageospatial is working on this: Physical intelligence for properties, land and infrastructure. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://ageospatial.com/about")

e("CT-0506","Anto Biosciences","Arvid E. Gollwitzer","email","arvid@anto.bio",
  "Meter LLM gateway at Anto Biosciences",
  """Hi Arvid,

Anto Biosciences keeps coming up for me: A Foundation Model for Microbial Communities. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://anto.bio")

e("CT-0507","AnyAlpha","Jerry Miao","email","jerry@anyalpha.ai",
  "GroundWorks agent evals at AnyAlpha",
  """Hi Jerry,

The problem AnyAlpha is taking on is this: The agentic trading platform. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://anyalpha.ai")

e("CT-0508","Arctic Health","Sam Slezek","email","sam@arctic.health",
  "ScrollEat and RecallRush at Arctic Health",
  """Hi Sam,

I have been looking at Arctic Health: AI-native credentialing and contracting for healthcare. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://arctic.health")

e("CT-0509","Artil","Alex Tkachenko","email","alex@artil.ai",
  "GroundWorks agent evals at Artil",
  """Hi Alex,

Your team at Artil is working on this: Let your agents message teammates and other agents. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://artil.ai")

e("CT-0510","Ashr","Rohan Kulkarni","email","rohan@ashr.io",
  "GroundWorks agent evals at Ashr",
  """Hi Rohan,

Ashr keeps coming up for me: Ashr is the Coding Agent for Machine Learning. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://ashr.io")

e("CT-0511","Aside","Jun Kim","email","jun@aside.com",
  "ScrollEat and RecallRush at Aside",
  """Hi Jun,

The problem Aside is taking on is this: The browser built to do real work for you. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://aside.com")

e("CT-0512","awen","Thibault Henriet","email","thibault@awen.ai",
  "ScrollEat and RecallRush at awen",
  """Hi Thibault,

I have been looking at awen: awen translates intent into exceptional visuals through conversation. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://awen.ai")

e("CT-0513","Bezel","Kashyap Achar","email","kashyap@trybezel.com",
  "Meter LLM gateway at Bezel",
  """Hi Kashyap,

Your team at Bezel is working on this: Digital AI humans that model clothes for e-commerce brands. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://trybezel.com")

e("CT-0514","careCycle","Evan Roubekas","email","evan@carecycle.ai",
  "ScrollEat and RecallRush at careCycle",
  """Hi Evan,

careCycle keeps coming up for me: Voice AI teams for medicare agencies. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://carecycle.ai")

e("CT-0515","ChampionEffect","Emre Simdi","email","emre@championeffect.com",
  "ScrollEat and RecallRush at ChampionEffect",
  """Hi Emre,

The problem ChampionEffect is taking on is this: An AI coach for every employee!. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://championeffect.com")

e("CT-0516","Codag","Michael Zhou","email","michael@codag.ai",
  "GroundWorks agent evals at Codag",
  """Hi Michael,

I have been looking at Codag: The AI gateway for cheaper, faster, permissioned agents. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://codag.ai")

e("CT-0517","Comena","Jiehua Wu","email","jiehua.wu@comena.ai",
  "GroundWorks agent evals at Comena",
  """Hi Jiehua,

Your team at Comena is working on this: AI agents for distributors and manufacturers to automate order entry. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://comena.ai")

e("CT-0518","Constor","Elio Delacour","email","elio@constor.ai",
  "ScrollEat and RecallRush at Constor",
  """Hi Elio,

Constor keeps coming up for me: AI native OS for the construction industry. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://constor.ai/contact")

e("CT-0519","Context.dev","Yahia Bakour","email","yahia@context.dev",
  "GroundWorks agent evals at Context.dev",
  """Hi Yahia,

The problem Context.dev is taking on is this: Web data API for agents. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://context.dev")

e("CT-0520","Control Seat","Jack Grodnick","email","jack@controlseat.com",
  "ScrollEat and RecallRush at Control Seat",
  """Hi Jack,

I have been looking at Control Seat: AI that runs factories. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://controlseat.com/about")

e("CT-0521","DAIVIN!","Leo Kankkunen","email","leo.kankkunen@daivin.tech",
  "ScrollEat and RecallRush at DAIVIN!",
  """Hi Leo,

Your team at DAIVIN! is working on this: Tankless Dive Gear - Breath Autonomy at Sea, Land & Space. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://daivin.tech")

e("CT-0522","Efficient Computation Inc.","Samrath Chadha","email","samrath@ecomp.so",
  "ScrollEat and RecallRush at Efficient Computation Inc.",
  """Hi Samrath,

Efficient Computation Inc. keeps coming up for me: building principled reinforcement learning environments. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://ecomp.so")

e("CT-0523","Elip AI","Gaurav Luhariwala","email","gaurav@tryelip.ai",
  "ScrollEat and RecallRush at Elip AI",
  """Hi Gaurav,

The problem Elip AI is taking on is this: Good matches have reasons. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://tryelip.ai")

e("CT-0524","Executor","Rhys Sullivan","email","rhys@executor.sh",
  "Meter LLM gateway at Executor",
  """Hi Rhys,

I have been looking at Executor: The open source tool gateway. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://executor.sh")

e("CT-0525","Fleety","Ben Zhou","email","ben@usefleety.com",
  "ScrollEat and RecallRush at Fleety",
  """Hi Ben,

Your team at Fleety is working on this: Operating system for trades, starting with dispatch. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://usefleety.com")

e("CT-0526","Forge Robotics","Robert Cormican","email","robert@forge-robotics.com",
  "ScrollEat and RecallRush at Forge Robotics",
  """Hi Robert,

Forge Robotics keeps coming up for me: A robotics intelligence system for metal fabrication. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://forge-robotics.com")

e("CT-0527","Halmos Labs","Mattias Akke","email","mattias@halmoslabs.com",
  "Meter LLM gateway at Halmos Labs",
  """Hi Mattias,

The problem Halmos Labs is taking on is this: One API to any physical experiment. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://halmoslabs.com")

e("CT-0528","Hoplite","Ryan Morrissey","email","ryan@hoplite.sh",
  "Meter LLM gateway at Hoplite",
  """Hi Ryan,

I have been looking at Hoplite: Effortlessly deploy cloud software factories. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://hoplite.sh/team")

e("CT-0529","horizontal.","Niklas Marxer","email","niklas@horizontal-tech.com",
  "GroundWorks agent evals at horizontal.",
  """Hi Niklas,

Your team at horizontal. is working on this: AI agents that run autonomous factory operations end-to-end. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://horizontal-tech.com")

e("CT-0530","IMPACT Drones","Jasper Lortije","email","jasper@impact-drones.com",
  "Meter LLM gateway at IMPACT Drones",
  """Hi Jasper,

IMPACT Drones keeps coming up for me: Air Defense as a Service for Civilian Infrastructure. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://impact-drones.com")

e("CT-0531","InstaAgent","Kyle Wong","email","kyle@instaagent.com",
  "ScrollEat and RecallRush at InstaAgent",
  """Hi Kyle,

The problem InstaAgent is taking on is this: Scale marketing campaigns across hundreds of personas. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://instaagent.com")

e("CT-0532","InventoryQuant","Sander Schulhoff","email","sander@inventoryquant.com",
  "ScrollEat and RecallRush at InventoryQuant",
  """Hi Sander,

I have been looking at InventoryQuant: We automate the inventory process in insurance. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://inventoryquant.com")

e("CT-0533","Kailash Labs","shubham sharma","email","shubham@kailashlabs.com",
  "Meter LLM gateway at Kailash Labs",
  """Hi shubham,

Your team at Kailash Labs is working on this: A factory for small and specialized video reasoning models. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://kailashlabs.com")

e("CT-0534","Keres","Parker Jamieson","email","parker@keresaero.com",
  "ScrollEat and RecallRush at Keres",
  """Hi Parker,

Keres keeps coming up for me: Kill the drone, keep the jet. Reusable, unmanned, jet fighters. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://keresaero.com")

e("CT-0535","Lattice Health","Christine Park","email","christine@latticehealthai.com",
  "GroundWorks agent evals at Lattice Health",
  """Hi Christine,

The problem Lattice Health is taking on is this: Monitoring and governance for deployed medical imaging AI. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://latticehealthai.com")

e("CT-0536","Laurence","Matthew Chen","email","matthew@laurence.com",
  "ScrollEat and RecallRush at Laurence",
  """Hi Matthew,

I have been looking at Laurence: The frontier operating system for marketers. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://laurence.com")

e("CT-0537","Lucent","Alisa Rae","email","alisa@lucenthq.com",
  "ScrollEat and RecallRush at Lucent",
  """Hi Alisa,

Your team at Lucent is working on this: Cursor for creators. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://lucenthq.com")

e("CT-0538","LunaBill","Suhail Parry","email","suhail@lunabill.com",
  "Alpha Engine at LunaBill",
  """Hi Suhail,

LunaBill keeps coming up for me: AI Voice callers for healthcare billing teams. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://lunabill.com")

e("CT-0539","Mantis","Georgia Witchel","email","georgia@mantisbiotech.com",
  "ScrollEat and RecallRush at Mantis",
  """Hi Georgia,

The problem Mantis is taking on is this: Digital Twins of humans. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://mantisbiotech.com")

e("CT-0540","Mireye","Ansh Chokshi","email","ansh@mireye.com",
  "Mnemostack code retrieval at Mireye",
  """Hi Ansh,

I have been looking at Mireye: Search Engine for the Physical World. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://mireye.com")

e("CT-0541","Miso Labs","Cassidy Dalva","email","cassidy@misolabs.ai",
  "Meter LLM gateway at Miso Labs",
  """Hi Cassidy,

Your team at Miso Labs is working on this: Emotive foundation voice models. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://misolabs.ai")

e("CT-0542","Moonshot","Ojas Kandhare","email","ojas@moonshot.computer",
  "GroundWorks agent evals at Moonshot",
  """Hi Ojas,

Moonshot keeps coming up for me: agents for the rest of us. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://moonshot.computer")

e("CT-0543","MSPilot","James Jiang","email","james@mspilot.io",
  "ScrollEat and RecallRush at MSPilot",
  """Hi James,

The problem MSPilot is taking on is this: Turn AI adoption into a recurring revenue line. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://mspilot.io/about")

e("CT-0544","Neomatter","Luke Wagner","email","luke.wagner@neomatter.com",
  "ScrollEat and RecallRush at Neomatter",
  """Hi Luke,

I have been looking at Neomatter: An AI legal department for every company. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://neomatter.com")

e("CT-0545","Netter","Samuel Ladroue","email","samuel@netter.ai",
  "Meter LLM gateway at Netter",
  """Hi Samuel,

Your team at Netter is working on this: AI-powered data platform for business teams. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://netter.ai")

e("CT-0546","Nines","Taerim Eom","email","taerim@ninesrobotics.ai",
  "Meter LLM gateway at Nines",
  """Hi Taerim,

Nines keeps coming up for me: Robot pit crew for AI data centers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://ninesrobotics.ai")

e("CT-0547","Oddpool","Avi Arora","email","avi@oddpool.com",
  "Meter LLM gateway at Oddpool",
  """Hi Avi,

The problem Oddpool is taking on is this: Institutional infrastructure for prediction markets. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://oddpool.com")

e("CT-0548","Oki","Luofei Chen","email","luofei@okihome.ai",
  "ScrollEat and RecallRush at Oki",
  """Hi Luofei,

I have been looking at Oki: The memory computer for your digital life. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://okihome.ai")

e("CT-0549","Omanta","Ranad Humeidi","email","ranad@omanta.com",
  "Mnemostack code retrieval at Omanta",
  """Hi Ranad,

Your team at Omanta is working on this: A research lab for one. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://omanta.com")

e("CT-0550","OpenHack","Ananay Arora","email","ananay@openhack.com",
  "Meter LLM gateway at OpenHack",
  """Hi Ananay,

OpenHack keeps coming up for me: Always-on AI security engineer. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://openhack.com/contact")

e("CT-0551","Orgo","Spencer Kinney","email","spencer@orgo.ai",
  "GroundWorks agent evals at Orgo",
  """Hi Spencer,

The problem Orgo is taking on is this: Computers for Agents. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://orgo.ai/about")

e("CT-0552","Ovlo","Andrew Malouf","email","andrew@ovlo.ai",
  "ScrollEat and RecallRush at Ovlo",
  """Hi Andrew,

I have been looking at Ovlo: Founder led hiring for London startups. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://ovlo.ai")

e("CT-0553","Pacific","Harper Dammann Smith","email","harper@pacificmachines.com",
  "Meter LLM gateway at Pacific",
  """Hi Harper,

Your team at Pacific is working on this: Robotic factories to mass produce data centers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://pacificmachines.com")

e("CT-0554","Paratus Health","Pablo Bermudez-Canete","email","pablo@paratushealth.com",
  "ScrollEat and RecallRush at Paratus Health",
  """Hi Pablo,

Paratus Health keeps coming up for me: healthcare AI. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://paratushealth.com")

e("CT-0555","Petrichor","Wilhelm Hedenskog","email","wilhelm@petrichorbio.com",
  "Meter LLM gateway at Petrichor",
  """Hi Wilhelm,

The problem Petrichor is taking on is this: Data to make models better scientists. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://petrichorbio.com")

e("CT-0556","Physical Turing","Adith Reddi","email","adith@physicalturing.ai",
  "ScrollEat and RecallRush at Physical Turing",
  """Hi Adith,

I have been looking at Physical Turing: Next generation robot deployer. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://physicalturing.ai")

e("CT-0557","Reconero","Riwan Azeroual","email","riwan@reconero.com",
  "ScrollEat and RecallRush at Reconero",
  """Hi Riwan,

Your team at Reconero is working on this: Reconero helps police officers automate their workflows with AI. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://reconero.com/about")

e("CT-0558","RightNow","Osama Jaber","email","jaber@rightnowai.co",
  "Meter LLM gateway at RightNow",
  """Hi Osama,

RightNow keeps coming up for me: Automated GPU kernel tuning and hosting for any AI model. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://rightnowai.co")

e("CT-0559","Rystic","Evan Whitehouse","email","evan@rystic.ai",
  "Mnemostack code retrieval at Rystic",
  """Hi Evan,

The problem Rystic is taking on is this: Test agents and code changes in high-fidelity simulated environments. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://rystic.ai/about")

e("CT-0560","Sapien","Saif Elhager","email","saif@asksapien.ai",
  "ScrollEat and RecallRush at Sapien",
  """Hi Saif,

I have been looking at Sapien: Synthetic populations for decisions. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://asksapien.ai")

e("CT-0561","Servo7","Pieter Becking","email","pieter@servo7.com",
  "ScrollEat and RecallRush at Servo7",
  """Hi Pieter,

Your team at Servo7 is working on this: Container unloading robots for warehouses. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://servo7.com")

e("CT-0562","Sherpa","Ethan Kinnan","email","ethan@withsherpa.ai",
  "Alpha Engine at Sherpa",
  """Hi Ethan,

Sherpa keeps coming up for me: Sherpa provides perfectly personalised insurance in one simple account for one payment. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://withsherpa.ai")

e("CT-0563","Shire Intelligence","Alex Tabaku","email","alex@shireintelligence.com",
  "ScrollEat and RecallRush at Shire Intelligence",
  """Hi Alex,

The problem Shire Intelligence is taking on is this: We automate everything in restaurants except hospitality. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://shireintelligence.com")

e("CT-0564","Silica","Enrico Milletti","email","enrico@silicamachines.com",
  "ScrollEat and RecallRush at Silica",
  """Hi Enrico,

I have been looking at Silica: Actuators for Physical AI. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://silicamachines.com/about")

e("CT-0565","Spectre Intelligence","Michelle Li","email","michelle@spectreintelligence.ai",
  "ScrollEat and RecallRush at Spectre Intelligence",
  """Hi Michelle,

Your team at Spectre Intelligence is working on this: We are a multi-strategy trading firm that trains AI traders. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://spectreintelligence.ai")

e("CT-0566","Spott","Manu Vanderveeren","email","manu@spott.io",
  "Alpha Engine at Spott",
  """Hi Manu,

Spott keeps coming up for me: AI-native ATS/CRM for recruiting firms. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://spott.io/about")

e("CT-0567","Stilta","Oskar Block","email","oskar@stilta.com",
  "GroundWorks agent evals at Stilta",
  """Hi Oskar,

The problem Stilta is taking on is this: Agentic AI for intellectual property. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://stilta.com/contact")

e("CT-0568","The Agentic Data Co.","Matias Voldby Drejer","email","matias@theagenticdatacompany.com",
  "Meter LLM gateway at The Agentic Data Co.",
  """Hi Matias,

I have been looking at The Agentic Data Co.: Training data for speech models. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://theagenticdatacompany.com")

e("CT-0569","The Token Company","Otso Veisterä","email","otso@thetokencompany.com",
  "ScrollEat and RecallRush at The Token Company",
  """Hi Otso,

Your team at The Token Company is working on this: Continual Learning. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://thetokencompany.com")

e("CT-0570","Theora","Larissa Tyagi","email","larissa@theorahq.com",
  "GroundWorks agent evals at Theora",
  """Hi Larissa,

Theora keeps coming up for me: Building medical school for AI Agents. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://theorahq.com")

e("CT-0571","Tilo","Xaver Emmerling","email","xaver@tilo.so",
  "GroundWorks agent evals at Tilo",
  """Hi Xaver,

The problem Tilo is taking on is this: The Microsoft of the AI era: the operating system for AI agents. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://tilo.so/about")

e("CT-0572","Tire Swing","Lucas Irvine","email","lucas@gettireswing.com",
  "ScrollEat and RecallRush at Tire Swing",
  """Hi Lucas,

I have been looking at Tire Swing: AI Property Management starting with Affordable Housing. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://gettireswing.com")

e("CT-0573","Trope","Matthew Chow","email","matthew@trope.ai",
  "GroundWorks agent evals at Trope",
  """Hi Matthew,

Your team at Trope is working on this: AI FDE that deploys custom AI agents into ERPs. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://trope.ai")

e("CT-0574","TrueMile","Harpreet Dhaliwal","email","harpreet@truemile.ai",
  "GroundWorks agent evals at TrueMile",
  """Hi Harpreet,

TrueMile keeps coming up for me: AI agents for small trucking companies and independent truckers. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://truemile.ai")

e("CT-0575","Uncommon Therapeutics","Noah Auerhahn","email","noah@uncommontherapeutics.com",
  "ScrollEat and RecallRush at Uncommon Therapeutics",
  """Hi Noah,

The problem Uncommon Therapeutics is taking on is this: A Disease Focused Biotech, Building Multiple Billion Dollar Drugs. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://uncommontherapeutics.com")

e("CT-0576","Userlens","Hai Ta","email","hai@userlens.io",
  "GroundWorks agent evals at Userlens",
  """Hi Hai,

I have been looking at Userlens: Let agents talk to your customers. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://userlens.io")

e("CT-0577","Veriad","Rohan Mahendraker","email","rohan@veriad.com",
  "ScrollEat and RecallRush at Veriad",
  """Hi Rohan,

Your team at Veriad is working on this: AI operating system for advertising. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://veriad.com")

e("CT-0578","Verno","Oliver Wesche","email","oliver@verno-ai.com",
  "ScrollEat and RecallRush at Verno",
  """Hi Oliver,

Verno keeps coming up for me: AI that executes engineering for chip fabs, energy, and power plants. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://verno-ai.com")

e("CT-0579","Vetnio","Arman Karégar","email","arman@vetnio.com",
  "ScrollEat and RecallRush at Vetnio",
  """Hi Arman,

The problem Vetnio is taking on is this: AI Copilot that automates admin work for veterinary professionals. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://vetnio.com/blog")

e("CT-0580","Wayco","Iqbol Temirkhojaev","email","iqbol@wayco.ai",
  "ScrollEat and RecallRush at Wayco",
  """Hi Iqbol,

I have been looking at Wayco: AI operator for medlegal cases. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://wayco.ai")

e("CT-0581","9 Mothers","Roman Khomenko","email","roman@9mothers.com",
  "Alpha Engine at 9 Mothers",
  """Hi Roman,

Your team at 9 Mothers is working on this: Counter Drone Systems. $1.6m sales. We delivered for the DoW. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://news.ycombinator.com/item?id=47607188")

e("CT-0582","Amika","Dylan Mikus","email","dylan@amika.dev",
  "GroundWorks agent evals at Amika",
  """Hi Dylan,

Amika keeps coming up for me: Turn any spare computer into agent devboxes or CI runners. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://news.ycombinator.com/item?id=47774230")

e("CT-0583","Channel3","George Lawrence","email","george@trychannel3.com",
  "Meter LLM gateway at Channel3",
  """Hi George,

The problem Channel3 is taking on is this: Database of every product on the internet. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://news.ycombinator.com/item?id=44966000")

e("CT-0584","Chert","Gary Gao","email","gary@trychert.com",
  "Meter LLM gateway at Chert",
  """Hi Gary,

I have been looking at Chert: iMessage infrastructure for business. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://news.ycombinator.com/item?id=50693002")

e("CT-0585","CleverDeck","Justin Cannon","email","justin@cleverdeck.com",
  "ScrollEat and RecallRush at CleverDeck",
  """Hi Justin,

Your team at CleverDeck is working on this: Collaborate with an artist to commission original artwork you'll live…. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://news.ycombinator.com/item?id=8332310")

e("CT-0586","EdotEnv","Michael Zhang","email","michael.zhang@edotenv.com",
  "Alpha Engine at EdotEnv",
  """Hi Michael,

EdotEnv keeps coming up for me: Building quant finance environments and services. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://news.ycombinator.com/item?id=49177383")

e("CT-0587","Exec","Justin Kan","email","justin@iamexec.com",
  "ScrollEat and RecallRush at Exec",
  """Hi Justin,

The problem Exec is taking on is this: Exec is a house cleaning service that users can book from their…. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://news.ycombinator.com/item?id=3649767")

e("CT-0588","FamilyLeaf","Wesley Zhao","email","wesley@familyleaf.com",
  "ScrollEat and RecallRush at FamilyLeaf",
  """Hi Wesley,

I have been looking at FamilyLeaf: Provider of a social networking web site that allows users to share information with family members. The company enables users to create a private. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://news.ycombinator.com/item?id=3773331")

e("CT-0589","Interfaze","Yoeven D Khemlani","email","yoeven@interfaze.ai",
  "Meter LLM gateway at Interfaze",
  """Hi Yoeven,

Your team at Interfaze is working on this: AI model built for high accuracy deterministic tasks. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://news.ycombinator.com/item?id=48102095")

e("CT-0590","Karsa","Shahryar Hasnani","email","shahryar@gokarsa.com",
  "Alpha Engine at Karsa",
  """Hi Shahryar,

Karsa keeps coming up for me: Stablecoin neobank for emerging markets. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://news.ycombinator.com/item?id=42893349")

e("CT-0591","Lotas","Jorge Guerra","email","jorgeguerra@lotas.ai",
  "ScrollEat and RecallRush at Lotas",
  """Hi Jorge,

The problem Lotas is taking on is this: AI for quantitative trading. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://news.ycombinator.com/item?id=44641352")

e("CT-0592","Minefold","Dave Newman","email","dave@minefold.com",
  "ScrollEat and RecallRush at Minefold",
  """Hi Dave,

I have been looking at Minefold: Simple multiplayer game servers. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://news.ycombinator.com/item?id=3696650")

e("CT-0593","Miniswap","Zak Singh","email","zak@miniswap.gg",
  "ScrollEat and RecallRush at Miniswap",
  """Hi Zak,

Your team at Miniswap is working on this: The Marketplace for Complex Hobbies. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://news.ycombinator.com/item?id=46196475")

e("CT-0594","Notte","Andrea Pinto","email","andrea@notte.cc",
  "GroundWorks agent evals at Notte",
  """Hi Andrea,

Notte keeps coming up for me: Browser infra for AI agents: sessions, auth, proxies, payments. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://news.ycombinator.com/item?id=44829017")

e("CT-0595","Onlook","Daniel Farrell","email","daniel@onlook.com",
  "ScrollEat and RecallRush at Onlook",
  """Hi Daniel,

The problem Onlook is taking on is this: The Developer tool for Designers. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://news.ycombinator.com/item?id=50565327")

e("CT-0596","OpenSpec","Tabish Bidiwale","email","tabish@openspec.dev",
  "ScrollEat and RecallRush at OpenSpec",
  """Hi Tabish,

I have been looking at OpenSpec: Plan mode for complex features. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://news.ycombinator.com/item?id=49736908")

e("CT-0597","Outlit","Leo Paz","email","leo@outlit.ai",
  "ScrollEat and RecallRush at Outlit",
  """Hi Leo,

Your team at Outlit is working on this: Protect and Grow Long-tail Revenue. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://news.ycombinator.com/item?id=41112013")

e("CT-0598","Pango","Steve Rahimi","email","steve@pango.ai",
  "GroundWorks agent evals at Pango",
  """Hi Steve,

Pango keeps coming up for me: Agentic OS for e-commerce operations. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://news.ycombinator.com/item?id=49711313")

e("CT-0599","Pixelapse","Shravan Reddy","email","shravan@pixelapse.com",
  "ScrollEat and RecallRush at Pixelapse",
  """Hi Shravan,

The problem Pixelapse is taking on is this: Github for designers. We automatically keep track of revisions of…. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://news.ycombinator.com/item?id=3573993")

e("CT-0600","Rise Reforming","Jona van Oord","email","jona@rise-reforming.com",
  "ScrollEat and RecallRush at Rise Reforming",
  """Hi Jona,

I have been looking at Rise Reforming: Catalytic process that transforms plastic waste into carbon-negative dimethyl ether (DME), serving as a sustainable alternative fuel. This method. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://news.ycombinator.com/item?id=49078876")

e("CT-0601","Risely AI","Sadia Saifuddin","email","sadia@risely.ai",
  "GroundWorks agent evals at Risely AI",
  """Hi Sadia,

Your team at Risely AI is working on this: AI agents that automate administrative work across college campuses. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://news.ycombinator.com/item?id=45119081")

e("CT-0602","Sourcebot","Brendan Kellam","email","brendan@sourcebot.dev",
  "Mnemostack code retrieval at Sourcebot",
  """Hi Brendan,

Sourcebot keeps coming up for me: Helping humans and AI agents understand massive codebases. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://news.ycombinator.com/item?id=41713121")

e("CT-0603","Specific Labs","Janak Sunil","email","janak@withspecific.com",
  "Meter LLM gateway at Specific Labs",
  """Hi Janak,

The problem Specific Labs is taking on is this: Real World Environments and Data for AI. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://news.ycombinator.com/item?id=49680959")

e("CT-0604","superglue","Stefan Faistenauer","email","stefan@superglue.ai",
  "GroundWorks agent evals at superglue",
  """Hi Stefan,

I have been looking at superglue: AI agents that run ERP implementations for consultants. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://news.ycombinator.com/item?id=44765861")

e("CT-0605","Tasklet","Andrew Lee","email","andrew@tasklet.ai",
  "GroundWorks agent evals at Tasklet",
  """Hi Andrew,

Your team at Tasklet is working on this: Agents that own the work. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://news.ycombinator.com/item?id=49159942")

e("CT-0606","The Subvocal Company","Aarush Yadav","email","aarush@subvocal.company",
  "ScrollEat and RecallRush at The Subvocal Company",
  """Hi Aarush,

The Subvocal Company keeps coming up for me: Talk to your computer without making a sound. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://news.ycombinator.com/item?id=50361712")

e("CT-0607","Unsiloed AI","Adnan Abbas","email","adnan@unsiloed.ai",
  "GroundWorks agent evals at Unsiloed AI",
  """Hi Adnan,

The problem Unsiloed AI is taking on is this: AI agents for unstructured financial data. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. Before that I built RecallRush, a Next.js and Supabase study app where I coordinated five student developers.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to pointing me to the right person on the team?""",
  "https://news.ycombinator.com/item?id=48272643")

e("CT-0608","Voltair","Avi Gotskind","email","avi@voltairlabs.com",
  "GroundWorks agent evals at Voltair",
  """Hi Avi,

I have been looking at Voltair: Autonomous Drones for Earth Observation. In GroundWorks at UIUC I ran perturbation-based agent evaluations: 30 operators, 1,040 paired runs across five agents, and about 47% failure on the perturbed versions, usually while the agent still reported success. I built Meter, a FastAPI LLM gateway with reservation and ledger accounting, streaming SSE parsing, a circuit breaker, and per-run cost tracking. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would you be open to a short conversation about where a student engineer could help this summer?""",
  "https://news.ycombinator.com/item?id=46577870")

e("CT-0609","VOYGR","Yarik Markov","email","yarik@voygr.tech",
  "ScrollEat and RecallRush at VOYGR",
  """Hi Yarik,

Your team at VOYGR is working on this: The real-world intelligence and action layer. I built ScrollEat, a React Native and Expo app with a FastAPI and PostgreSQL backend, and RecallRush, a Next.js and Supabase product where I coordinated five student developers. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I also built Alpha Engine, a deterministic research engine with 22 analyzers and 1,009 tests.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Is your team considering Summer 2027 interns?""",
  "https://news.ycombinator.com/item?id=49925202")

e("CT-0610","ZeroEntropy","Ghita Houir Alami","email","ghita@zeroentropy.dev",
  "Mnemostack code retrieval at ZeroEntropy",
  """Hi Ghita,

ZeroEntropy keeps coming up for me: AI retrieval for AI agents and RAG applications. I built Mnemostack, a code-retrieval system that parses a repo with tree-sitter and serves hybrid search through eight MCP tools, with 150+ tests. I built Alpha Engine, a deterministic research engine with 22 analyzers, no-lookahead backtesting, and 1,009 tests. I also spent a semester as a CS 124 course assistant, so explaining tradeoffs clearly is part of how I work.

I'm a CS sophomore at UIUC (May 2028), applying for Summer 2027 engineering internships. Happy to share my resume and GitHub if useful. Would it be worth a short call to see whether there is a fit?""",
  "https://news.ycombinator.com/item?id=44162256")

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
