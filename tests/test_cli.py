"""Basic CLI tests (skeleton)."""
from __future__ import annotations

import importlib
import sys
from typing import Any

import pytest

import src.cli as cli


class DummyStub:
    last_kwargs: dict[str, Any] = {}
    connected = False

    def __init__(self, **kwargs: Any) -> None:
        DummyStub.last_kwargs = kwargs
        DummyStub.connected = False

    def connect(self) -> None:
        DummyStub.connected = True


@pytest.fixture(autouse=True)
def reload_cli_module():
    # Ensure src.cli is reloaded between tests so monkeypatching is safe
    if "src.cli" in sys.modules:
        importlib.reload(sys.modules["src.cli"])
    yield
    if "src.cli" in sys.modules:
        importlib.reload(sys.modules["src.cli"])


def test_build_parser():
    parser = cli.build_parser()
    assert parser is not None


def test_main_exit_code():
    # Run main with a minimal argv override — should return 0 in scaffold.
    assert cli.main(["--source", "offline"]) == 0


def test_offline_with_args(monkeypatch):
    monkeypatch.setattr(cli, "OfflineDataSource", DummyStub)
    rc = cli.main(["--source", "offline", "--file-path", "data.csv"])
    assert DummyStub.last_kwargs.get("file_path") == "data.csv"
    assert DummyStub.connected is True
    assert rc == 0


def test_interactive_offline(monkeypatch):
    # interactive choose offline, supply file-path via argv
    monkeypatch.setattr(sys, "argv", ["prog", "--file-path", "data.csv"])
    monkeypatch.setattr("builtins.input", lambda prompt="": "offline")
    import src.cli as cli
    monkeypatch.setattr(cli, "OfflineDataSource", DummyStub)
    cli.main()
    assert DummyStub.last_instance is not None
    assert DummyStub.last_instance.kwargs.get("file_path") == "data.csv"
    assert DummyStub.last_instance.connect_called is True


def test_twelvedata_api_invokes_ds(monkeypatch):
    class APIStub(DummyStub):
        pass

    monkeypatch.setattr(cli, "TwelveDataAPIDataSource", APIStub)
    rc = cli.main(["--source", "twelvedata_api", "--api-key", "ABC"])
    assert APIStub.last_kwargs.get("api_key") == "ABC"
    assert rc == 0


def test_twelvedata_ws(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["prog", "--source", "twelvedata_ws", "--api-key", "WSKEY"])
    import src.cli as cli
    monkeypatch.setattr(cli, "TwelveDataWSDataSource", DummyStub)
    cli.main()
    assert DummyStub.last_instance is not None
    assert DummyStub.last_instance.kwargs.get("api_key") == "WSKEY"
    assert DummyStub.last_instance.connect_called is True


def test_tradingview_webhook_invokes_ds(monkeypatch):
    class WebhookStub(DummyStub):
        pass

    monkeypatch.setattr(cli, "TradingViewWebhookDataSource", WebhookStub)
    rc = cli.main(
        ["--source", "tradingview_webhook", "--host", "0.0.0.0", "--port", "9000"]
    )
    assert WebhookStub.last_kwargs.get("host") == "0.0.0.0"
    # argparse will parse port as int if defined so accept str/int
    assert str(WebhookStub.last_kwargs.get("port")) == "9000"
    assert rc == 0
