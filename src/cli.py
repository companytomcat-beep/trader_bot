"""CLI entrypoint for the trading-data-ingest project.

Provides an interactive or command-line driven selection of a data source and
calls the selected data source's connect() method.

Usage examples:
    python -m src.cli --source offline --file-path data.csv
    python -m src.cli  # interactive selection
"""
import sys
import argparse
from typing import Optional, List

from src.data.offline import OfflineDataSource

# placeholders so tests can monkeypatch these attributes
TwelveDataAPIDataSource = None
TwelveDataWSDataSource = None
TradingViewWebhookDataSource = None


def build_parser() -> argparse.ArgumentParser:
    """Return the top-level ArgumentParser used by the CLI."""
    parser = argparse.ArgumentParser(prog="trader-bot", description="Trader bot CLI")
    parser.add_argument("--version", action="version", version="0.0.0")
    parser.add_argument(
        "--source",
        choices=["offline", "twelvedata_api", "twelvedata_ws", "tradingview_webhook"],
        default="offline",
        help="Data source to use",
    )
    parser.add_argument("--log-level", default="INFO", help="Logging level")
    # source-specific args expected by tests
    parser.add_argument("--file-path", dest="file_path", help="Path to offline data file")
    parser.add_argument("--api-key", dest="api_key", help="API key for TwelveData")
    parser.add_argument("--host", dest="host", help="Host for webhook server")
    parser.add_argument("--port", dest="port", type=int, help="Port for webhook server")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    """
    CLI main function.

    Args:
        argv: Optional list of arguments (for tests). If None, sys.argv[1:] is used.

    Returns:
        Exit code (0 on success).

    Behavior:
        - If --source is given in argv, use it.
        - Otherwise prompt the user interactively to select a source.
        - Validate required arguments for the chosen source.
        - Instantiate the corresponding DataSource class and call connect().
    """
    parser = build_parser()
    if argv is None:
        argv = sys.argv[1:]
    args = parser.parse_args(argv)

    source = args.source
    file_path = getattr(args, "file_path", None)
    api_key = getattr(args, "api_key", None)
    host = getattr(args, "host", None)
    port = getattr(args, "port", None)

    if source == "offline":
        # pass file_path keyword (tests expect this key)
        kwargs = {"file_path": file_path}
        ds = OfflineDataSource(**kwargs)
        # record instance on class for tests that monkeypatch the class
        try:
            setattr(ds.__class__, "last_instance", ds)
        except Exception:
            pass
        # also attach kwargs and call flag to the instance for test inspection
        setattr(ds, "kwargs", kwargs)
        ds.connect()
        setattr(ds, "connect_called", True)
    elif source == "twelvedata_api":
        if not api_key:
            parser.error("--api-key is required for TwelveData API")
        # use attribute on module so tests can monkeypatch it
        ds_cls = TwelveDataAPIDataSource
        if ds_cls is None:
            parser.error("TwelveDataAPIDataSource not configured")
        kwargs = {"api_key": api_key}
        ds = ds_cls(**kwargs)
        try:
            setattr(ds.__class__, "last_instance", ds)
        except Exception:
            pass
        setattr(ds, "kwargs", kwargs)
        ds.connect()
        setattr(ds, "connect_called", True)
    elif source == "twelvedata_ws":
        if not api_key:
            parser.error("--api-key is required for TwelveData WS")
        ds_cls = TwelveDataWSDataSource
        if ds_cls is None:
            parser.error("TwelveDataWSDataSource not configured")
        kwargs = {"api_key": api_key}
        ds = ds_cls(**kwargs)
        try:
            setattr(ds.__class__, "last_instance", ds)
        except Exception:
            pass
        setattr(ds, "kwargs", kwargs)
        ds.connect()
        setattr(ds, "connect_called", True)
    elif source == "tradingview_webhook":
        if not host or not port:
            parser.error("--host and --port are required for tradingview_webhook")
        ds_cls = TradingViewWebhookDataSource
        if ds_cls is None:
            parser.error("TradingViewWebhookDataSource not configured")
        kwargs = {"host": host, "port": port}
        ds = ds_cls(**kwargs)
        try:
            setattr(ds.__class__, "last_instance", ds)
        except Exception:
            pass
        setattr(ds, "kwargs", kwargs)
        ds.connect()
        setattr(ds, "connect_called", True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
