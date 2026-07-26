# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 frozenprereg contributors
"""frozenprereg: pre-registration + frozen scoring discipline.

A tiny library for one piece of experimental hygiene: scoring criteria must be
fixed *before* a run and never edited to fit the results. :func:`load_prereg`
loads a versioned YAML pre-registration and refuses to return it unless it is
marked ``frozen: true``.

See the README for the *scorer contract* -- the small set of rules
(execution is separate from scoring; analysis imports only frozen criteria) that
this loader is the enforcement point for.

Extracted from the Beetle-Box research framework
(https://github.com/beetle-box); remains Apache-2.0.
"""

from __future__ import annotations

from frozenprereg.loader import PreregError, load_prereg

__all__ = ["PreregError", "load_prereg"]

__version__ = "0.1.0"
