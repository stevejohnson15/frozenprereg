# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 frozenprereg contributors
"""Tests for the frozen-prereg loader (guards against scoring on a draft)."""

import pytest

from frozenprereg import PreregError, load_prereg


def _write(tmp_path, text):
    p = tmp_path / "prereg.yaml"
    p.write_text(text, encoding="utf-8")
    return p


def test_load_frozen_prereg_ok(tmp_path):
    p = _write(tmp_path, "frozen: true\nthresholds:\n  emergence: 0.9\n")
    data = load_prereg(p)
    assert data["frozen"] is True
    assert data["thresholds"]["emergence"] == 0.9


def test_missing_prereg_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_prereg(tmp_path / "nope.yaml")


def test_unfrozen_prereg_rejected(tmp_path):
    p = _write(tmp_path, "frozen: false\nthresholds: {}\n")
    with pytest.raises(PreregError):
        load_prereg(p)


def test_frozen_absent_is_treated_as_unfrozen(tmp_path):
    p = _write(tmp_path, "thresholds: {}\n")
    with pytest.raises(PreregError):
        load_prereg(p)


def test_empty_document_rejected(tmp_path):
    p = _write(tmp_path, "")
    with pytest.raises(PreregError):
        load_prereg(p)


def test_prereg_error_is_a_value_error(tmp_path):
    # Back-compat: callers that catch ValueError still work.
    p = _write(tmp_path, "frozen: false\n")
    with pytest.raises(ValueError):
        load_prereg(p)


def test_accepts_string_path(tmp_path):
    p = _write(tmp_path, "frozen: true\nname: e1\n")
    assert load_prereg(str(p))["name"] == "e1"
