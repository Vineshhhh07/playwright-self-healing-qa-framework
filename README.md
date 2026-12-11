# Playwright Self-Healing QA Automation Framework

An end-to-end **UI + REST API** test automation framework built with **Python, Playwright, Pytest, and SQLite**, featuring externalized **self-healing locators**, **optional AI failure diagnostics (Gemini API)**, and **GitHub Actions CI**.

## Key Features
- **Page Object Model (POM):** Clean separation of page actions (`pages/`) and test assertions (`tests/`).
- **Self-Healing Locator Layer (`utils/self_healer.py`):** Reads prioritized locator chains from `selectors.json`. When a primary CSS selector breaks after a UI deploy, the framework automatically falls back to healthy locators and audits the recovery event in SQLite.
- **Unified UI + REST API Testing:** Covers E2E checkout workflows (`saucedemo.com`) alongside REST API schema, payload, and latency validation via Playwright's native `APIRequestContext`.
- **SQLite Execution & Healing Metrics (`utils/db_logger.py`):** Logs every test run (status, duration, error summary) and every healed locator into `reports/test_metrics.db`.
- **AI Failure Watchdog Hook:** Optional `GEMINI_API_KEY` integration to classify unrecoverable locator failures with root-cause hypotheses.
- **CI/CD Ready:** Automated headless execution on every push via GitHub Actions (`.github/workflows/ci.yml`) with failure screenshots uploaded as artifacts.

## Project Structure
```text
playwright-self-healing-qa-framework/
├── .github/workflows/ci.yml   # GitHub Actions CI pipeline
├── pages/                     # Page Object Model classes
│   ├── base_page.py
│   ├── login_page.py
│   └── checkout_page.py
├── tests/
│   ├── test_ui_checkout.py    # E2E UI + self-healing recovery tests
│   └── test_api_crud.py       # REST API CRUD, schema & latency tests
├── utils/
│   ├── self_healer.py         # Fallback locator resolver + AI triage hook
│   └── db_logger.py           # SQLite test-run & healing audit tracker
├── conftest.py                # Pytest fixtures, failure screenshots & hooks
├── selectors.json             # Externalized locator registry
└── requirements.txt
```

## Quick Start
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate  |  Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium

# Run full UI + API suite (headless)
pytest -v -s

# Run with visible browser
pytest -v -s --headed
```

## Author
**Vinesh Tiwari** — Software QA Engineer (5+ YOE) | Manual, API, SQL & Playwright Automation
