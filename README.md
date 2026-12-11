# Playwright Self-Healing QA Automation Framework

[![Playwright QA Suite CI](https://github.com/Vineshhhh07/playwright-self-healing-qa-framework/actions/workflows/ci.yml/badge.svg)](https://github.com/Vineshhhh07/playwright-self-healing-qa-framework/actions/workflows/ci.yml)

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
â”œâ”€â”€ .github/workflows/ci.yml   # GitHub Actions CI pipeline
â”œâ”€â”€ pages/                     # Page Object Model classes
â”‚   â”œâ”€â”€ base_page.py
â”‚   â”œâ”€â”€ login_page.py
â”‚   â””â”€â”€ checkout_page.py
â”œâ”€â”€ tests/
â”‚   â”œâ”€â”€ test_ui_checkout.py    # E2E UI + self-healing recovery tests
â”‚   â””â”€â”€ test_api_crud.py       # REST API CRUD, schema & latency tests
â”œâ”€â”€ utils/
â”‚   â”œâ”€â”€ self_healer.py         # Fallback locator resolver + AI triage hook
â”‚   â””â”€â”€ db_logger.py           # SQLite test-run & healing audit tracker
â”œâ”€â”€ conftest.py                # Pytest fixtures, failure screenshots & hooks
â”œâ”€â”€ selectors.json             # Externalized locator registry
â””â”€â”€ requirements.txt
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
**Vinesh Tiwari** â€” Software QA Engineer (5+ YOE) | Manual, API, SQL & Playwright Automation
