"""
AgroLogic AI - Safe Python-to-Prolog Subprocess Bridge
CCS2582 Knowledge Representation - Group 02
"""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IDENTIFIER_PATTERN = re.compile(r"^[a-z][a-z0-9_]*$")


class PrologBridgeError(Exception):
    """Raised when a Prolog query fails, times out, or receives invalid input."""


def validate_identifier(value: str, label: str = "identifier") -> str:
    """Validate that a string is a safe Prolog atom identifier."""
    if not isinstance(value, str) or not IDENTIFIER_PATTERN.match(value):
        raise PrologBridgeError(
            f"Invalid {label}: {value!r}. Must match ^[a-z][a-z0-9_]*$."
        )
    return value


def validate_identifier_list(values: list[str] | None, label: str = "identifier") -> list[str]:
    """Validate and deduplicate a list of Prolog atom identifiers."""
    if not values:
        return []
    seen: set[str] = set()
    cleaned: list[str] = []
    for item in values:
        valid = validate_identifier(item, label)
        if valid not in seen:
            seen.add(valid)
            cleaned.append(valid)
    return cleaned


def run_prolog_goal(goal: str, files: list[str] | None = None, timeout: int = 10) -> str:
    """Execute a Prolog goal in a clean SWI-Prolog process and return stdout."""
    cmd = ["swipl", "-q"]
    for rel_path in files or []:
        full_path = PROJECT_ROOT / rel_path
        if not full_path.exists():
            raise PrologBridgeError(f"Prolog file not found: {rel_path}")
        cmd.extend(["-s", str(full_path)])
    cmd.extend(["-g", goal, "-t", "halt"])

    try:
        result = subprocess.run(
            cmd,
            cwd=str(PROJECT_ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=timeout,
            check=False,
        )
    except FileNotFoundError as exc:
        raise PrologBridgeError("SWI-Prolog ('swipl') not found in PATH.") from exc
    except subprocess.TimeoutExpired as exc:
        raise PrologBridgeError(f"Prolog execution timed out after {timeout}s.") from exc

    if result.returncode != 0:
        err_msg = result.stderr.strip() or f"Exited with code {result.returncode}"
        raise PrologBridgeError(f"Prolog query failed: {err_msg}")

    return result.stdout.strip()


def run_prolog_json(goal: str, files: list[str] | None = None, timeout: int = 10) -> Any:
    """Execute a Prolog goal that prints JSON to stdout and parse it."""
    raw = run_prolog_goal(goal, files=files, timeout=timeout)
    if not raw:
        raise PrologBridgeError("Prolog returned empty output.")
    try:
        return json.loads(raw)
    except json.JSONDecodeError as exc:
        raise PrologBridgeError(f"Invalid JSON from Prolog: {raw}") from exc

