"""Database configuration helpers for the AccountingPlus project."""
from __future__ import annotations

import os
from pathlib import Path
from typing import Dict, Any


def load_database_config(base_dir: Path) -> Dict[str, Dict[str, Any]]:
    """
    Build the Django DATABASES setting using environment variables.

    Defaults to SQLite if DB_HOST is not set. Otherwise, configures
    PostgreSQL using DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, and DB_PORT.
    """

    if "DB_HOST" in os.environ:
        # PostgreSQL configuration
        return {
            "default": {
                "ENGINE": "django.db.backends.postgresql",
                "NAME": os.environ.get("DB_NAME"),
                "USER": os.environ.get("DB_USER"),
                "PASSWORD": os.environ.get("DB_PASSWORD"),
                "HOST": os.environ.get("DB_HOST"),
                "PORT": os.environ.get("DB_PORT", "5432"),
            }
        }
    else:
        # Default to SQLite
        return {
            "default": {
                "ENGINE": "django.db.backends.sqlite3",
                "NAME": base_dir / "db.sqlite3",
            }
        }
