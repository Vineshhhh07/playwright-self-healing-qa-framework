import time
from pathlib import Path
import pytest
from playwright.sync_api import sync_playwright
from utils.db_logger import init_db, log_test_result

REPORTS_DIR = Path(__file__).resolve().parent / "reports"


def pytest_addoption(parser):
    parser.addoption("--headed", action="store_true", default=False, help="Run Chromium in headed mode")
    parser.addoption("--channel", action="store", default=None, help="Browser channel (e.g. chrome, msedge)")


def _launch_browser(pw_instance, headed: bool, channel: str | None):
    if channel:
        return pw_instance.chromium.launch(headless=not headed, channel=channel)
    last_exc = None
    for ch in (None, "chrome", "msedge"):
        try:
            kwargs = {"headless": not headed}
            if ch:
                kwargs["channel"] = ch
            return pw_instance.chromium.launch(**kwargs)
        except Exception as exc:
            last_exc = exc
            if ch is None and "spawn" not in str(exc).lower():
                raise
    raise last_exc


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


@pytest.fixture(scope="session", autouse=True)
def setup_metrics_db():
    init_db()


@pytest.fixture(autouse=True)
def track_test_run(request):
    start = time.perf_counter()
    yield
    duration_ms = int((time.perf_counter() - start) * 1000)
    rep = getattr(request.node, "rep_call", None)
    if rep is None:
        return
    status = "PASSED" if rep.passed else ("FAILED" if rep.failed else "SKIPPED")
    err = str(rep.longrepr)[:400] if rep.failed else ""
    log_test_result(request.node.name, status, duration_ms, err)


@pytest.fixture(scope="session")
def pw_instance():
    with sync_playwright() as p:
        yield p


@pytest.fixture()
def browser_page(pw_instance, request):
    headed = request.config.getoption("--headed")
    channel = request.config.getoption("--channel")
    browser = _launch_browser(pw_instance, headed, channel)
    context = browser.new_context(viewport={"width": 1366, "height": 900})
    page = context.new_page()
    yield page

    rep = getattr(request.node, "rep_call", None)
    if rep and rep.failed:
        shot_dir = REPORTS_DIR / "screenshots"
        shot_dir.mkdir(parents=True, exist_ok=True)
        page.screenshot(path=str(shot_dir / f"{request.node.name}.png"), full_page=True)

    context.close()
    browser.close()


@pytest.fixture()
def api_context(pw_instance):
    ctx = pw_instance.request.new_context(base_url="https://jsonplaceholder.typicode.com")
    yield ctx
    ctx.dispose()