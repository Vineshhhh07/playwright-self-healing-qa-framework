import sqlite3
from datetime import datetime, timezone
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "reports" / "test_metrics.db"


def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """CREATE TABLE IF NOT EXISTS test_runs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            test_name TEXT NOT NULL,
            status TEXT NOT NULL,
            duration_ms INTEGER NOT NULL,
            error_summary TEXT,
            executed_at TEXT NOT NULL
        )"""
    )
    conn.execute(
        """CREATE TABLE IF NOT EXISTS healed_locators (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            locator_key TEXT NOT NULL,
            failed_selector TEXT NOT NULL,
            healed_selector TEXT NOT NULL,
            healed_at TEXT NOT NULL
        )"""
    )
    conn.commit()
    conn.close()


def log_test_result(test_name: str, status: str, duration_ms: int, error_summary: str = ""):
    init_db()
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO test_runs (test_name, status, duration_ms, error_summary, executed_at) "
        "VALUES (?, ?, ?, ?, ?)",
        (test_name, status, duration_ms, error_summary[:400], datetime.now(timezone.utc).isoformat()),
    )
    conn.commit()
    conn.close()


def log_healed_locator(locator_key: str, failed_selector: str, healed_selector: str):
    init_db()
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO healed_locators (locator_key, failed_selector, healed_selector, healed_at) "
        "VALUES (?, ?, ?, ?)",
        (locator_key, failed_selector, healed_selector, datetime.now(timezone.utc).isoformat()),
    )
    conn.commit()
    conn.close()


def get_healed_count(locator_key: str) -> int:
    init_db()
    conn = sqlite3.connect(DB_PATH)
    cnt = conn.execute(
        "SELECT COUNT(*) FROM healed_locators WHERE locator_key = ?", (locator_key,)
    ).fetchone()[0]
    conn.close()
    return cnt
