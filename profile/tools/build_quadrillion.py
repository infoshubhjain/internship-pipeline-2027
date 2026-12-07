from pathlib import Path

root = Path(__file__).resolve().parents[2]
source = (root / "profile/source/Shubh_Jain_SWE_Resume.tex").read_text()
source = source.replace(r"\usepackage[T1]{fontenc}" + "\n" + r"\usepackage{tgtermes}", r"\usepackage{fontspec}" + "\n" + r"\setmainfont[Ligatures=NoCommon]{Times New Roman}")
source = source.replace(
    "CS undergraduate with experience building backend APIs, data pipelines, and AI infrastructure. Develops reliable software through concurrency controls, automated testing, and reproducible evaluation.",
    "CS undergraduate building Python backends and tools for AI research. Experience with agent evaluation, code retrieval, API integrations, concurrency, and reproducible experiments.",
)
source = source.replace(
    r"\role{Mega Service Solutions}{Software Engineering Lead}{Aug 2026 - Present}",
    r"\role{Mega Service Solutions (Revamp UIUC client project)}{Software Engineering Lead}{Aug 2026 - Present}",
)
source = source.replace(
    "Contribute implementation, experiment execution, and analysis to GroundWorks, evaluating five agents across 30 perturbation operators and 1,040 paired evaluations of original and modified multi-turn interactions.",
    "Implement and run GroundWorks agent evaluations in Python, testing five agents across 30 perturbation operators and 1,040 paired multi-turn scenarios with predefined outcomes.",
)
source = source.replace(
    "Analyze grounding and hallucination failures; fourth author of",
    "Analyze agent grounding and tool-evidence failures; fourth author of",
)
source = source.replace(
    "Built a research engine with 22 analyzers and 25+ data sources, response caching, source-health tracking, and provider failover; exposed CLI, HTTP, and MCP interfaces with 1,009 tests across 57 suites.",
    "Built a Python research engine with 22 analyzers and 25+ data sources, provider failover, and CLI, HTTP, and MCP interfaces; validated behavior with 1,009 tests across 57 suites.",
)
source = source.replace(
    r"\entry{ScrollEat | ACM SIGMobile Technical Director \& Project Lead}{Aug 2026 - Present}{React Native, Expo, FastAPI, PostgreSQL, SQLAlchemy, Alembic}",
    r"\entry{\href{https://github.com/Switchblack-Labs/Mnemostack}{Mnemostack} | Local Code Retrieval}{Jun 2026 - Aug 2026}{Python, tree-sitter, FAISS, BM25, MCP}",
)
source = source.replace(
    "Develop mobile discovery and REST APIs with preference scoring, transactional group voting, membership validation, database migrations, and CI checks; lead project development and maintain the SIGMobile website.",
    "Built code indexing and retrieval with tree-sitter, dependency graphs, FAISS/BM25 ranking, and eight MCP tools; validated retrieval and tooling with 150+ tests.",
)
source = source.replace(
    r"\textbf{AI \& Engineering:} PyTorch, HuggingFace Transformers, LLM APIs, RAG, data pipelines, concurrency, API design",
    r"\textbf{AI \& Engineering:} PyTorch, HuggingFace Transformers, LLM APIs, agent evaluation, RAG, data pipelines, concurrency, API design",
)
out = root / "profile/tailored_resumes/Shubh_Jain_Quadrillion_SWE_Intern_Resume.tex"
assert "ScrollEat" not in source and "Mnemostack" in source
out.write_text(source)
print(out)
