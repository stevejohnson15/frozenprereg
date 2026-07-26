<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- Copyright (c) 2026 frozenprereg contributors -->

# frozenprereg

**Pre-registration + frozen scoring for experiments.** A tiny library that
enforces one discipline: the criteria you score a run against must be fixed
*before* the run, and never quietly edited to fit the results.

`load_prereg` reads a versioned YAML pre-registration and refuses to hand it back
unless it is explicitly marked `frozen: true`. That single guard is the
enforcement point for the **scorer contract** below.

## Install

```bash
pip install frozenprereg   # or: uv add frozenprereg
```

## Quickstart

```yaml
# prereg/e1.yaml  -- write this BEFORE you run the experiment, then set frozen: true
name: e1_signaling
version: 2
frozen: true
thresholds:
  emergence: 0.9        # accuracy that counts as a shared convention emerging
  ablation_ceiling: 0.2 # no-feedback control must stay at/below chance
licenses: |
  A pass licenses: "a stable communication convention emerged under feedback."
  It does NOT license any claim about the agents' inner states.
```

```python
from frozenprereg import load_prereg, PreregError

try:
    prereg = load_prereg("prereg/e1.yaml")
except PreregError:
    raise SystemExit("prereg is not frozen; freeze it before scoring")

emergence_threshold = prereg["thresholds"]["emergence"]
passed = measured_accuracy >= emergence_threshold   # score ONLY against frozen criteria
print(prereg.get("licenses", ""))                   # print what a pass does/does not license
```

## The scorer contract

`frozenprereg` is small on purpose — the value is the discipline it enforces.
When you adopt it, commit to these rules:

1. **Write the prereg first.** Author the criteria (thresholds, comparisons,
   verdict labels) before running the experiment, and commit it.
2. **Freeze it.** Set `frozen: true` only when the criteria are final. From then
   on the file is append-only history; changing a threshold means a new version.
3. **Execution is separate from scoring.** The code that *runs* the experiment
   never reads the prereg; the code that *scores* never re-runs the experiment.
   Scoring consumes run logs + the frozen prereg, nothing else.
4. **Analysis imports only frozen criteria.** The scorer pulls its numbers from
   `load_prereg(...)` — never hard-codes a threshold, and never derives one from
   the results it is about to judge.
5. **State what a verdict licenses.** Keep a `licenses` block in the prereg and
   print it with every report, so a "pass" is never over-read.

The library gives you rule 2 for free (the `frozen` guard) and makes rules 3–5
natural to follow. The rest is up to your analysis code.

## API

| Function | Purpose |
|---|---|
| `load_prereg(path)` | Load a YAML prereg; raise `FileNotFoundError` if missing, `PreregError` if not `frozen: true`. |
| `PreregError` | Raised for an unusable (unfrozen/empty) prereg. Subclass of `ValueError`. |

## License & attribution

Apache-2.0. frozenprereg was spun out of the
[Beetle-Box](https://github.com/beetle-box) research framework and remains
Apache-2.0; please retain the `NOTICE` file and attribute Beetle-Box as its
origin.
