"""Tests for the parts catalog."""

from __future__ import annotations

import pytest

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


# Expected values measured from the part geometry in the LDraw library.
@pytest.mark.parametrize(
    ("name", "dims"),
    [
        ("Duplo Brick  2 x  2", (40.0, 48.0, 40.0)),
        ("Duplo Brick  2 x  4 x  2", (80.0, 96.0, 40.0)),
        ("Duplo Plate  2 x  4", (80.0, 24.0, 40.0)),
        ("Duplo Tile  2 x  2 x  0.5", (40.0, 24.0, 40.0)),
        ("Duplo Tile  2 x  2 x  1", (40.0, 48.0, 40.0)),
        ("Brick  2 x  4", (40.0, 24.0, 20.0)),
        ("Plate  2 x  4", (40.0, 8.0, 20.0)),
    ],
)
def test_dims_from_name(name, dims):
    assert catalog._dims_from_name(name) == dims


def test_duplo_catalog_entry_overrides_builtin_dims(monkeypatch):
    entry = {
        "part_number": "3011.dat",
        "name": "Duplo Brick  2 x  4",
        "category": "Brick",
    }
    monkeypatch.setattr(catalog, "_catalog", {"3011.dat": entry})
    assert catalog.get_part_dims("3011") == (80.0, 48.0, 40.0)
