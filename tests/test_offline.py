"""Tests for OfflineDataSource (skeleton)."""
from __future__ import annotations

import pandas as pd
from src.data.offline import OfflineDataSource


def test_offline_interface():
    ds = OfflineDataSource()
    ds.connect()
    df = ds.fetch_latest("AAPL", "1min")
    assert isinstance(df, pd.DataFrame)
    df2 = ds.fetch_historical("AAPL", "2020-01-01", "2020-01-31", "1day")
    assert isinstance(df2, pd.DataFrame)
    ds.close()
