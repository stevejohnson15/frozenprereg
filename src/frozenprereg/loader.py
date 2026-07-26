# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 frozenprereg contributors
"""Loader for frozen pre-registrations.

Scoring must use criteria fixed *before* a run, not chosen after seeing the
results. :func:`load_prereg` loads a versioned pre-registration YAML and refuses
to proceed unless it is explicitly marked ``frozen: true`` -- a small guard
against silently scoring against a draft, and the enforcement point for the
scorer contract described in the README.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml


class PreregError(ValueError):
    """Raised when a pre-registration exists but is not usable for scoring."""


def load_prereg(path: str | Path) -> dict[str, Any]:
    """Load a frozen pre-registration document.

    Raises :class:`FileNotFoundError` if ``path`` does not exist and
    :class:`PreregError` (a ``ValueError``) if the document is not marked
    ``frozen: true``.
    """
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(
            f"pre-registration not found at {p!s}. Scoring requires a frozen prereg."
        )
    data = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    if not data.get("frozen", False):
        raise PreregError(
            f"pre-registration {p!s} is not marked 'frozen: true'; refusing to score "
            "against an unfrozen prereg."
        )
    return data
