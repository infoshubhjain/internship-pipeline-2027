# Repository Guidelines

## Project Structure & Module Organization

This repository has two internship pipelines with shared Python modules in `applications/online_apps/`. `update_all.py` builds the US tracker (`Summer2027_SWE_Tracker.csv`); `intl_tracker.py` builds the international tracker (`Summer2027_Intl_Tracker.csv`). `tracker_io.py` owns CSV schemas, identity, and atomic writes. Scraping, classification, scoring, and visa logic live in separate modules such as `enhanced_scraper.py`, `roles.py`, `scoring.py`, `intl_sources.py`, and `visa.py`. `dashboard.py` serves both trackers. Offline tests are `test_tracker.py` and `test_international.py`. Outreach material lives under `outreach/`; candidate context and resumes live under `profile/`.

## Build, Test, and Development Commands

Run tracker commands from `applications/online_apps/` because scripts use relative paths. Install dependencies from the repository root.

- `pip install -r requirements.txt`: install Python dependencies from the repository root.
- `python3 update_all.py`: refresh the US tracker.
- `python3 intl_tracker.py`: refresh the international tracker.
- `streamlit run dashboard.py`: open the local dashboard.
- `python3 test_tracker.py && python3 test_international.py`: run both offline suites.
- `python3 -m pyflakes *.py`: lint tracker Python modules from `applications/online_apps/`.

Use `python3 intl_tracker.py --report` to regenerate only the international report without scraping.

## Coding Style & Naming Conventions

Follow nearby Python code: four-space indentation, `snake_case` functions and modules, and `UPPER_CASE` constants. Import tracker paths and schemas from `tracker_io.py` instead of repeating filenames. Keep deterministic rules and calculations in code. For AI-powered changes, read the installed `typesafe-ai` skill and current TypeSafe documentation before changing an integration.

## Testing & Data Safety

Add focused `test_*` functions to the relevant offline test script. Preserve user-owned CSV fields during merges; delisted jobs must be marked `Closed`, not deleted. Abort merges after an empty scrape, and route CSV writes through `tracker_io.write_csv()` so writes remain atomic. Test any change to listing identity, merge behavior, or status handling against both pipelines where applicable.

## Commit & Pull Request Guidelines

Recent commits use short, imperative summaries such as `Add ...`, `Fix ...`, and `Update ...`; some outreach batches include counts. Keep each commit focused. Pull requests should describe the affected pipeline, data impact, and commands run. Link a related issue when one exists, and include a dashboard screenshot for UI changes. Never commit secrets; use environment variables or a gitignored `.env`.
