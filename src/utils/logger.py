"""Simple logger utility for the project.

Provides a tiny wrapper around the standard logging module so modules can
call `get_logger(__name__)` and receive a preconfigured logger suitable for
local development and tests.
"""
from __future__ import annotations

import os
import logging
from typing import Optional


def _resolve_level(env_var: Optional[str]) -> int:
    if not env_var:
        return logging.INFO
    lvl = env_var.strip().upper()
    return getattr(logging, lvl, logging.INFO)


def get_logger(name: str) -> logging.Logger:
    """
    Return a configured logger instance.

    - Uses a StreamHandler with a simple formatter.
    - Log level is taken from the LOG_LEVEL environment variable (default: 'INFO').

    This function is safe to call multiple times; it avoids adding duplicate handlers.
    """
    logger = logging.getLogger(name)
    # Set level from env var
    level = _resolve_level(os.getenv("LOG_LEVEL", "INFO"))
    logger.setLevel(level)

    if not logger.handlers:
        handler = logging.StreamHandler()
        fmt = "%(asctime)s %(levelname)s %(name)s - %(message)s"
        handler.setFormatter(logging.Formatter(fmt))
        handler.setLevel(level)
        logger.addHandler(handler)
        logger.propagate = False

    return logger
