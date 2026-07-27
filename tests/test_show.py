"""Unit tests for the importer module (xsq parsing, zip extraction, metadata)."""

from __future__ import annotations

from pathlib import Path

import pytest

from xlights_mcp.xlights import show

FIXTURES = Path(__file__).parent / "fixtures" / "remapping"

class TestShowConfig:
    def test_load_model_groups(self):
        print(FIXTURES)
        groups = show.load_model_groups(FIXTURES)
        assert len(groups) == 1
        group = groups[0]
        assert group.name == "All Arches"
        assert group.members == ["Arch Left", "Arch Right"]
        assert group.layout == "minimalGrid"
        assert group.grid_size == "400,400"