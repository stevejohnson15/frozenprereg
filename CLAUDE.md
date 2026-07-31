# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
uv sync --extra dev            # set up the environment
uv run pytest --cov            # full suite with coverage (fails under 90%)
uv run pytest tests/test_loader.py::test_unfrozen_prereg_rejected   # single test
uv run ruff check              # lint (line length 100; rules E,F,I,W,UP,B)
```

## What this library is

`frozenprereg` is one function and one exception (`src/frozenprereg/loader.py`).
`load_prereg(path)` reads a YAML pre-registration and refuses to return it unless
the document contains `frozen: true`; a missing file raises `FileNotFoundError`,
an unfrozen or empty one raises `PreregError` (a `ValueError` subclass, so
callers catching `ValueError` keep working — see the back-compat test).

The point is not the code, it's the discipline the guard enforces: scoring
criteria must be fixed before a run and never edited to fit the results. The
README's "scorer contract" spells out the surrounding rules (execution separate
from scoring, analysis imports only frozen criteria, verdicts state what they
license). Changes here should be evaluated against whether they strengthen or
dilute that guard.

## Constraints on changes

- **Minimal surface.** PyYAML is the only runtime dependency. Scoring logic
  belongs in the caller, not here — resist adding thresholds, comparisons, or
  verdict computation to this library.
- **SPDX header on every source file:**
  ```python
  # SPDX-License-Identifier: Apache-2.0
  # Copyright (c) 2026 frozenprereg contributors
  ```
- **Keep `NOTICE` intact.** The project was extracted from
  [Beetle-Box](https://github.com/beetle-box) and attribution must be retained;
  `pyproject.toml` ships both `LICENSE` and `NOTICE` via `license-files`.
