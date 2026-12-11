import time


def test_get_post_contract_and_latency(api_context):
    """Validate HTTP status, JSON schema contract, field types, and SLA latency."""
    start = time.perf_counter()
    resp = api_context.get("/posts/1")
    elapsed_ms = (time.perf_counter() - start) * 1000

    assert resp.status == 200
    assert elapsed_ms < 4000, f"API response too slow: {elapsed_ms:.0f}ms"

    body = resp.json()
    for required_key in ("userId", "id", "title", "body"):
        assert required_key in body
    assert isinstance(body["id"], int) and body["id"] == 1
    assert isinstance(body["title"], str) and len(body["title"]) > 0


def test_create_post_payload(api_context):
    """Verify POST endpoint persists payload attributes and returns HTTP 201."""
    payload = {
        "title": "Playwright API Automation Check",
        "body": "Validating REST contract and status code.",
        "userId": 7,
    }
    resp = api_context.post("/posts", data=payload)
    assert resp.status == 201

    created = resp.json()
    assert created["title"] == payload["title"]
    assert created["userId"] == payload["userId"]
    assert "id" in created


def test_update_and_delete_post(api_context):
    """Verify PUT update response and DELETE cleanup status."""
    upd = api_context.put(
        "/posts/1",
        data={"id": 1, "title": "Updated QA Title", "body": "Regression check", "userId": 1},
    )
    assert upd.status == 200
    assert upd.json()["title"] == "Updated QA Title"

    rem = api_context.delete("/posts/1")
    assert rem.status == 200
