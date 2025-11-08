"""Configuration and constants for trading-data-ingest.

This module is intentionally small. Real projects would use environment
variables, pydantic settings, or similar.
"""
from __future__ import annotations

from typing import Dict

# Minimal runtime configuration dictionary for the scaffold.
CONFIG: Dict[str, str] = {
    "default_source": "offline",
    "log_level": "INFO",
    # TODO: add keys for TwelveData API key, endpoints, etc.
}
# Convenience top-level settings used by parts of the scaffold/tests
WEBHOOK_SECRET: str = ""
LOG_LEVEL: str = CONFIG.get("log_level", "INFO")
