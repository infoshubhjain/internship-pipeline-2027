# Repository Guidelines

Two internship pipelines share one flat Python codebase in `applications/online_apps/` (modules import each other directly; there is no installed package):

- **US** (`Summer2027_SWE_Tracker.csv`): scrape community repos, merge with the hand-curated `SWE_Internship_Master_Tracker.csv`, score priority 1–5, then ATS-enrich.
- **International** (`Summer2027_Intl_Tracker.csv`, `INTERNATIONAL_REPORT.md`): query company boards, classify visa reachability, score 0–100.
- `tracker_io.py` owns paths, schemas, listing identity, and all CSV writes. `dashboard.py` serves both trackers. `roles.classify_role()` gates both pipelines; `geo.py` / `visa.py` / `intl_scoring.py` are international-only.

## Commands

Run tracker commands from `applications/online_apps/`; scripts use relative filenames. Install dependencies from the repo root.

- `pip install -r requirements.txt` — repo root.
- `python3 update_all.py` — US pipeline: scrape → merge → board/tenant discovery → H-1B refresh if stale → ATS enrich → history/urgency. Later stages are wrapped; a failure there must not undo a successful scrape/merge.
- `python3 intl_tracker.py` — full international run. `--report` re-renders `INTERNATIONAL_REPORT.md` from the existing CSV without scraping.
- `streamlit run dashboard.py` — local UI for both trackers.
- `python3 test_tracker.py` and `python3 test_international.py` — plain assert-based scripts, fully offline, no pytest. CI runs both before either pipeline.
- Single test, from `applications/online_apps/`: `python3 -c "import intl_sources; import test_tracker as t; t.test_merge_preserves_user_columns()"`. Pre-import `intl_sources`; merge tests `chdir` into a temp dir, which drops the source dir from `sys.path`.
- Single-purpose tools: `python3 enrich.py [--limit N]`, `store.py`, `urgency.py [--stats]`, `calibrate.py`, `board_discovery.py [--dry-run]`, `workday.py --discover` / `--check`, `h1b_data.py --refresh-if-stale`, `intl_sources.py --check`.
- No linter or typecheck is configured in CI. `python3 -m pyflakes *.py` works only if you install pyflakes; it is not in `requirements.txt`.

## Data safety (the invariant)

Both CSVs hold real application history; no automated run may destroy it.

- `tracker_io.USER_FIELDS` / `INTL_USER_FIELDS` are authoritative: merges may refresh only the other columns. US `USER_FIELDS` includes `Application Deadline`, though the README's list omits it.
- A delisted listing is marked `Closed` only when its status is still `Not Applied` (international also treats an empty status as untouched); rows already applied to are left as-is. Never delete rows.
- All CSV writes go through `tracker_io.write_csv()` (temp file + `os.replace`). Dashboard writes use `update_row()` / `append_row()`, which reject non-user-editable columns. Schema changes go through the `tracker_io` fieldname lists, not hand-edited CSV headers.
- Both pipelines abort before merging on an empty scrape. Do not weaken that guard.
- Identity: US rows match on `normalize_link(Link)`; international rows use `listing_key()` — `Source#External ID` when a board supplies a job id, else the normalized link, else company + title. Link alone is not enough: some boards point every posting at one careers page.
- The four merge tests (`test_merge_preserves_user_columns`, `test_merge_closes_but_never_deletes_delisted_rows`, `test_intl_merge_preserves_user_columns`, `test_intl_merge_closes_but_keeps_delisted_rows`) pin this behavior; don't weaken them.

## Non-obvious gotchas

- `enhanced_scraped_internships.csv` is scrape output (committed, not source). `discovered_boards.json`, `workday_tenants.json`, and `h1b_sponsors.json.gz` are generated and committed; regenerate, never hand-edit.
- `SWE_Internship_Master_Tracker.csv` and `intl_boards.py` are the hand-curated inputs. `intl_sources.scrape_all` iterates `board_discovery.all_boards()` (curated + discovered), not `intl_boards.BOARDS`.
- Sponsorship lookup order: citizenship/clearance → listing says no sponsorship → USCIS H-1B counts → hand table → unknown.
- Sponsorship matching is word-boundary, longest key first; keys under 4 chars match whole words only, and H-1B names need a two-word prefix. Substring matching caused `x` to claim RTX/SpaceX/Cox and `ge` to claim General Dynamics — never reintroduce it.
- Visa classification checks restriction language before support language; silence is category B, never C. Each verdict keeps the evidence phrase that produced it.
- `_` is a word character, so `\bintern\b` does not match titles like `Intern_OnSite`; `intl_sources` uses explicit separator classes. `FT` is matched case-sensitively because lowercase `ft` appears inside ordinary words.
- Country detection order is explicit country → US state → unambiguous city → lone ambiguous city → two-letter code.
- London is also in Ontario; Cambridge and Birmingham are also US cities; two-letter codes are last because they collide with US state codes. With no recognizable signal it returns `None` (or the supplied fallback) rather than guessing.
- Streamlit's `load_data(mtime)` must not name the argument `_mtime`: underscore-prefixed params are excluded from the cache key, pinning the app to the first file version.
- Workday `SEARCH_TERMS = ['intern']` and `MAX_PAGES = 2` were measured (more terms/pages cost roughly 4× the requests for 7% more results). Don't raise them without re-measuring.
- `urgency.py` labels whether a date is published or inferred; never present the 45-day prior as a deadline. `calibrate.py` deliberately refuses a verdict below 30 applications / 10 per band and counts only decided applications.

## CI and conventions

- CI uses Python 3.11; don't rely on newer syntax. `.github/workflows/tests.yml` runs both suites on push/PR.
- `.github/workflows/update-internships.yml` runs tests, both pipelines, deadline/alerts/calibration checks, then commits an explicit file list. Renaming a script or output means updating that `git add` list.
- Import paths and schemas from `tracker_io`; don't hardcode CSV filenames. Secrets come from env or a gitignored `.env` via `SecurityManager.get_secret()`.
- Role, visa, and scoring rules are deterministic (regex/tables) and covered by offline tests; don't replace them with an LLM call.
- Commits are short and imperative (`Add ...`, `Fix ...`, `Update ...`); PRs state the affected pipeline, data impact, and commands run, with a dashboard screenshot for UI changes.
- `outreach/` and `profile/` are user-authored data. Outreach builders live in `outreach/pipeline/`; resume builders live in `profile/tools/`.

## Applying to jobs

`/apply-jobs` loads `.opencode/skills/job-application/SKILL.md`; candidate facts live in `profile/context/shubhinterncontext.md`. Use aggregators only for discovery; submit on the verified employer/ATS site, ask for missing facts, stop at CAPTCHA/legal attestations, never store passwords, and never edit tracker CSVs directly.

`CLAUDE.md` has the full module map and a longer bug history; read it before changing parsers, scoring, merging, or visa logic.
