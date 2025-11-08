"""Tests for TradingViewWebhookHandler (skeleton)."""
from __future__ import annotations

import json

import pytest

import src.config as config
from src.data.tradingview_webhook import TradingViewWebhookHandler, create_app, EVENT_QUEUE


@pytest.fixture(autouse=True)
def clear_queue():
    EVENT_QUEUE.clear()
    yield
    EVENT_QUEUE.clear()


def test_webhook_accepts_valid_request(monkeypatch):
    # ensure webhook secret available
    monkeypatch.setattr(config, "WEBHOOK_SECRET", "secret")
    app = create_app()
    client = app.test_client()

    payload = {
        "symbol": "BTC/USD",
        "interval": "1h",
        "condition": "price_above_ma",
        "timestamp": "2023-01-01T00:00:00Z",
        "extra": {"note": "test"},
    }
    resp = client.post(
        "/webhook",
        headers={"X-Webhook-Token": "secret", "Content-Type": "application/json"},
        data=json.dumps(payload),
    )
    assert resp.status_code == 200
    assert len(EVENT_QUEUE) == 1
    evt = EVENT_QUEUE.pop()
    assert evt["symbol"] == "BTC/USD"
    assert evt["extra"]["note"] == "test"


def test_webhook_rejects_bad_token(monkeypatch):
    monkeypatch.setattr(config, "WEBHOOK_SECRET", "secret")
    app = create_app()
    client = app.test_client()

    resp = client.post("/webhook", headers={"X-Webhook-Token": "wrong"}, json={})
    assert resp.status_code == 401
    assert len(EVENT_QUEUE) == 0


def test_webhook_handler_basic():
    h = TradingViewWebhookHandler()
    resp = h.handle({"action": "buy", "symbol": "AAPL"})
    assert isinstance(resp, dict)
    assert resp.get("status") == "ok"
