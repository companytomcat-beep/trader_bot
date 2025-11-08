"""Tests for TwelveDataAPIClient (skeleton).

These tests only check the local interface; network behavior should be
covered by additional tests that mock HTTP responses.
"""
from __future__ import annotations

import pandas as pd
import pytest

from src.data.twelvedata_api import TwelveDataAPIDataSource, TwelveDataAPIClient
from src.data.base import DataSourceError


def test_api_client_interface():
    client = TwelveDataAPIClient(api_key=None)
    client.connect()
    latest = client.fetch_latest("AAPL", "1min")
    assert isinstance(latest, pd.DataFrame)
    hist = client.fetch_historical("AAPL", "2020-01-01", "2020-01-31", "1day")
    assert isinstance(hist, pd.DataFrame)
    client.close()


def test_connect_requires_api_key():
    ds = TwelveDataAPIDataSource(api_key="")
    with pytest.raises(DataSourceError):
        ds.connect()


def test_fetch_historical_parses_json(monkeypatch):
    ds = TwelveDataAPIDataSource(api_key="KEY")
    ds.connect()

    class DummyResp:
        def json(self):
            return {
                "values": [
                    {
                        "datetime": "2020-01-01T00:00:00Z",
                        "open": "100",
                        "high": "101",
                        "low": "99",
                        "close": "100.5",
                        "volume": "1000",
                    }
                ]
            }

    # monkeypatch the session.get used by the instance
    monkeypatch.setattr(ds._session, "get", lambda url, params=None: DummyResp())

    df = ds.fetch_historical("BTC", "2020-01-01", "2020-01-02", "1h")
    assert isinstance(df, pd.DataFrame)
    assert list(df.columns) == ["timestamp", "open", "high", "low", "close", "volume"]
    assert len(df) == 1
    # types coercion checks
    assert pd.api.types.is_datetime64_any_dtype(df["timestamp"])
    assert pd.api.types.is_float_dtype(df["close"]) or pd.api.types.is_numeric_dtype(
        df["close"]
    )
