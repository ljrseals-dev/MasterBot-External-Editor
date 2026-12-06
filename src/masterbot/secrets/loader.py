"""Safe secrets loader.

Sources (in order of precedence):
1. Explicit dictionary passed by caller
2. Environment variables
3. Optional .env file (never committed)

Real secret values must never be written to logs, git, or memory dumps.
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Mapping


class SecretsError(Exception):
    """Raised when a required secret is missing or invalid."""


def _parse_dotenv(path: Path) -> dict[str, str]:
    """Minimal .env parser (no external dependency)."""
    result: dict[str, str] = {}
    if not path.is_file():
        return result
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip().strip("'").strip('"')
        if key:
            result[key] = value
    return result


def load_secrets(
    *,
    env_file: str | Path | None = ".env",
    overrides: Mapping[str, str] | None = None,
) -> dict[str, str]:
    """
    Load secrets into a plain dict.

    Order of precedence (later wins):
    1. Values from optional .env file
    2. Current process environment
    3. Explicit overrides dict
    """
    secrets: dict[str, str] = {}

    if env_file is not None:
        secrets.update(_parse_dotenv(Path(env_file)))

    # Environment always wins over .env
    for key, value in os.environ.items():
        if value:
            secrets[key] = value

    if overrides:
        secrets.update({k: str(v) for k, v in overrides.items() if v is not None})

    return secrets


def get_secret(
    name: str,
    secrets: Mapping[str, Any] | None = None,
    *,
    required: bool = True,
    default: str | None = None,
) -> str | None:
    """
    Retrieve a single secret by name.

    Raises SecretsError if required and missing.
    """
    source = secrets if secrets is not None else os.environ
    value = source.get(name)

    if value is None or value == "":
        if required and default is None:
            raise SecretsError(f"Required secret '{name}' is missing")
        return default

    return str(value)
