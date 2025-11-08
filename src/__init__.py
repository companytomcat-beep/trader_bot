"""Top-level package for trading-data-ingest.

Expose top-level helpers and package metadata here.
"""

__all__ = ["cli", "config", "data", "utils"]

from . import cli  # noqa: F401
from . import config  # noqa: F401
from . import utils  # noqa: F401

__version__ = "0.0.0"

# package marker
