import json
import os
from pathlib import Path
import requests
from utils.db_logger import log_healed_locator

SELECTORS_FILE = Path(__file__).resolve().parent.parent / "selectors.json"


class SelfHealingLocator:
    """Resolves UI locators from selectors.json with automatic fallback healing and SQLite audit logging."""

    def __init__(self, page):
        self.page = page
        self.registry = json.loads(SELECTORS_FILE.read_text(encoding="utf-8"))

    def resolve(self, key: str, timeout_ms: int = 3000):
        candidates = self.registry.get(key)
        if not candidates:
            raise KeyError(f"Locator key '{key}' not found in selectors.json")

        primary = candidates[0]
        last_error = None

        for idx, selector in enumerate(candidates):
            loc = self.page.locator(selector).first
            try:
                loc.wait_for(state="visible", timeout=timeout_ms if idx == 0 else 2500)
                if idx > 0:
                    print(f"[Self-Healer] Recovered '{key}': '{primary}' -> '{selector}'")
                    log_healed_locator(key, primary, selector)
                return loc
            except Exception as exc:
                last_error = exc

        diagnosis = diagnose_failure_with_ai(key, candidates, str(last_error))
        raise RuntimeError(
            f"All fallback selectors failed for '{key}': {candidates}\nAI Triage: {diagnosis}"
        ) from last_error


def diagnose_failure_with_ai(locator_key: str, selectors: list, error_text: str) -> str:
    """Optional Gemini API watchdog hook to classify locator failures (gracefully skipped if no key is set)."""
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key:
        return "Skipped (set GEMINI_API_KEY env var to enable AI failure triage)."

    prompt = (
        f"A Playwright test failed to locate '{locator_key}'. "
        f"Tried selectors: {selectors}. Error: {error_text[:400]}. "
        "Give a 1-sentence root-cause hypothesis and a suggested locator fix."
    )
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={api_key}"
    try:
        resp = requests.post(
            url,
            json={"contents": [{"parts": [{"text": prompt}]}]},
            timeout=10,
        )
        if resp.ok:
            data = resp.json()
            return data["candidates"][0]["content"]["parts"][0]["text"].strip()
    except Exception as exc:
        return f"AI triage unavailable ({exc})"
    return "AI triage returned non-200 response."
