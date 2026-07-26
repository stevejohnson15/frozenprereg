<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- Copyright (c) 2026 frozenprereg contributors -->

# Contributing to frozenprereg

Thanks for your interest! frozenprereg is deliberately tiny — its value is the
discipline it enforces, not its feature count. Contributions should preserve that
minimalism.

## Development setup

```bash
uv sync --extra dev
uv run pytest --cov
uv run ruff check
```

## Standards

- **Apache-2.0** with an SPDX header on every source file:
  ```python
  # SPDX-License-Identifier: Apache-2.0
  # Copyright (c) 2026 frozenprereg contributors
  ```
- **Tests + coverage.** The suite must pass and coverage stays at or above the
  `fail_under` gate (90%).
- **Lint clean.** `ruff check` must pass (line length 100; rules `E,F,I,W,UP,B`).
- **Minimal surface.** PyYAML is the only dependency. Resist adding scoring logic
  here — scoring belongs in the caller; this library only guards the criteria.

## Provenance

frozenprereg was extracted from [Beetle-Box](https://github.com/beetle-box). Keep
the `NOTICE` attribution intact.
