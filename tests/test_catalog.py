"""Tests for the parts catalog."""

from __future__ import annotations

from brick_mcp import catalog


def test_complete_zip_from_environment(monkeypatch, tmp_path):
    zip_path = tmp_path / "complete.zip"
    zip_path.touch()
    monkeypatch.setenv("LDRAW_COMPLETE_ZIP", str(zip_path))
    assert catalog._locate_complete_zip() == str(zip_path)


def test_missing_environment_path_is_ignored(monkeypatch, tmp_path):
    missing = str(tmp_path / "missing.zip")
    monkeypatch.setenv("LDRAW_COMPLETE_ZIP", missing)
    assert catalog._locate_complete_zip() != missing
