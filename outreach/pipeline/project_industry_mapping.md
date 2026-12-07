# Project → Industry → Company Discovery Map

Each significant project is decomposed into the technical problem it solves, the
engineering skills it demonstrates, the industries that value those skills, and the
company types to hunt for. This file drives company discovery: for every niche, find
companies solving adjacent problems, then find their founders/engineering leaders.

## 1. GroundWorks / ConvAI Lab (LLM agent evaluation)

- **What it is:** Framework testing whether AI agents follow changing requirements
  and ground claims in conversational and tool evidence. 5 agents, 30 perturbation
  operators, 1,040 paired evaluations; paper submitted to ICLR 2027 (4th author).
- **Technical problem:** evaluating agent reliability under plausible perturbations;
  distinguishing task completion from targeted hallucination; multi-turn
  conversational evals with tool-use evidence.
- **Skills demonstrated:** experimental design at scale, LLM/agent benchmarking,
  failure taxonomy, research-grade Python, statistical analysis, scientific writing.
- **Industries that value this:** AI evaluation & observability, LLM infrastructure,
  agent frameworks, model reliability, AI safety, evals-as-a-service.
- **Company types to find:** AI eval startups (Braintrust, Patronus AI, Galileo,
  Arize AI, Confident AI, Langfuse, Freeplay, HoneyHive, Opik/Comet, LangSmith/LangChain,
  Weights & Biases Weave, OpenPipe, PromptLayer, Maxim AI, Vals AI, Scorecard, AIsa,
  Future AGI, Traceloop, Keywords AI, Maxim, LangWatch, Athina AI, Raindrop, etc. —
  verify each exists and is relevant before adding).

## 2. Meter (LLM cost-governance proxy)

- **What it is:** FastAPI metering proxy for OpenAI/Anthropic APIs enforcing spend
  ceilings under concurrency; reservation ledger, dual-protocol SSE usage parsing,
  circuit breaker, security audit, 256-assertion suite.
- **Technical problem:** API gateway concerns — auth, attribution, rate/spend limits,
  streaming usage accounting, reliability under concurrency.
- **Industries:** LLM API gateways, AI infra, developer tools, fintech-adjacent
  metering/billing, API management (Kong, Zuplo, LiteLLM, Portkey, Martian,
  TrueFoundry, Eden AI, OpenRouter, Helicone, Langfuse, Langdock, etc.).
- **Also maps to:** any company proxying third-party APIs, usage-based billing,
  internal platform teams.

## 3. Mnemostack (code-memory MCP server)

- **What it is:** Local MCP daemon giving AI coding assistants dependency-aware code
  retrieval: FAISS HNSW + BM25 + RRF, 2-hop call-graph BFS, tree-sitter AST chunking,
  8 MCP tools.
- **Technical problem:** giving LLM agents relevant repo context without token waste;
  code search/RAG over structured graphs.
- **Industries:** AI coding assistants/devtools (Cursor, Codeium/Windsurf, Sourcegraph,
  Augment, Cline, Continue, Tabnine, Supermaven, Poolside, Magic, etc.), MCP ecosystem,
  code search/RAG infra.
- **Company types:** devtool startups, agentic IDE tooling, code-intelligence infra.

## 4. Alpha Engine / QuantHQ (deterministic research engine)

- **What it is:** Solo-built multi-asset quant research engine: 22 analyzers, 25+
  data sources with failover, no-lookahead backtesting, CLI/HTTP/MCP surfaces,
  1,009 tests.
- **Technical problem:** deterministic pipelines over heterogeneous data sources;
  reproducible backtesting; honest null-result reporting.
- **Industries:** fintech, quant/alt-data, market data platforms, trading infra,
  data engineering-heavy startups.
- **Company types:** fintech data platforms, quant tools, alt-data providers,
  retail-investing infra.

## 5. HDF5 LLM refactoring engine

- **What it is:** LLM pipeline generating verified refactoring diffs for HDF5 C
  library; multi-model consensus gate; faithfulness checks; complexity analysis.
- **Technical problem:** applying LLMs to legacy codebases safely — verification,
  consensus, hallucination guards.
- **Industries:** code modernization, legacy migration, AI-for-code startups
  (e.g., companies doing automated refactoring, code translation COBOL→cloud,
  test generation).

## 6. AstraSign (multimodal real-time translation)

- **What it is:** ASL↔speech translator — MediaPipe hand tracking at ~30 FPS,
  TensorFlow.js classifier, Whisper/Gemini/ElevenLabs pipeline, Three.js avatars.
- **Technical problem:** real-time multimodal inference on the client; accessibility.
- **Industries:** accessibility tech, edtech, HCI, computer vision, sign-language /
  gesture products.

## 7. ScrollEat / ACM SIGMobile (React Native + FastAPI + Postgres)

- **What it is:** Consumer mobile app with group decision workflows, transactional
  locking, preference scoring, Alembic migrations.
- **Technical problem:** consumer mobile backends, social/group features, REST API
  design, CI for mobile+web.
- **Industries:** consumer apps, social/foodtech, campus products, mobile-first
  startups — any company whose product is a mobile app with a real backend.

## 8. RecallRush / adaptive learning platform

- **What it is:** Adaptive study app — Bayesian Knowledge Tracing, multi-agent
  backend, Next.js + Supabase, deployed Vercel/Cloud Run.
- **Technical problem:** personalization, spaced repetition, LLM-driven content
  generation with deterministic state.
- **Industries:** edtech, AI tutoring, assessment platforms.

## 9. Backend/data-pipeline general

- FastAPI + PostgreSQL + SQLAlchemy/Alembic depth, async correctness, concurrency,
  migrations, exception-reporting ETL (HubSpot→Supabase), Selenium/Playwright
  scraping, CI/CD — maps to **B2B SaaS, vertical SaaS, data platforms, API companies,
  workflow automation, proptech/healthtech/fintech verticals**.

## Discovery method per niche

For each niche above:
1. List 10–30 companies building adjacent products (verify they exist, are active,
   and are hiring or plausibly hire interns).
2. Prefer companies where a founder/CTO is reachable (early stage) AND companies with
   formal university recruiting (growth/enterprise).
3. Record: company_hook (specific product/technical observation), relevant_project,
   technical_connection, internship_angle — required before an email can be written.
4. UIUC angle: check UIUC Research Park, EnterpriseWorks/iVenture portfolio, alumni
   founders, UIUC lab spinouts for each niche.
