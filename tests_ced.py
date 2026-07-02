"""
tests_ced.py
------------
Unit tests for the CED Screening Assistant. Run with:

    python -m pytest tests_ced.py -v

or, without pytest installed, this file's functions can also be executed
directly by pytest's plain-assert collection (each test_* function uses
plain `assert` statements — no framework-specific fixtures required).
"""

from __future__ import annotations

import pytest

from ced_rules import RULES, get_rule, list_ids
from ced_screening import (
    EK1,
    EK2,
    BELOW_THRESHOLD,
    generate_impact_matrix_markdown,
    screen_project,
)


# ---------------------------------------------------------------------------
# Rules table integrity
# ---------------------------------------------------------------------------

def test_rules_table_has_expected_minimum_size():
    # Arrange / Act
    count = len(RULES)
    # Assert
    assert 12 <= count <= 15, f"Expected 12-15 representative rules, got {count}"


def test_all_rule_ids_are_unique():
    # Arrange
    ids = list_ids()
    # Act
    unique_ids = set(ids)
    # Assert
    assert len(ids) == len(unique_ids), "Duplicate rule ids found in RULES table"


def test_every_rule_has_ek1_threshold_greater_than_ek2_threshold():
    for rule in RULES:
        assert rule["ek1_threshold"] > rule["ek2_threshold"], (
            f"Rule '{rule['id']}' must have EK-1 threshold > EK-2 threshold"
        )


def test_get_rule_returns_none_for_unknown_id():
    # Arrange / Act
    result = get_rule("not_a_real_project_type")
    # Assert
    assert result is None


# ---------------------------------------------------------------------------
# Screening decision logic
# ---------------------------------------------------------------------------

def test_screen_project_returns_ek1_when_value_meets_threshold():
    # Arrange: thermal_power_plant EK-1 threshold is 300 MWth
    # Act
    result = screen_project("thermal_power_plant", 350)
    # Assert
    assert result.path == EK1


def test_screen_project_returns_ek2_when_value_between_thresholds():
    # Arrange: wind_power_plant EK-2=10, EK-1=50 MWe
    # Act
    result = screen_project("wind_power_plant", 25)
    # Assert
    assert result.path == EK2


def test_screen_project_returns_below_threshold_when_value_is_small():
    # Arrange: solar_power_plant EK-2 threshold is 20 MWe
    # Act
    result = screen_project("solar_power_plant", 5)
    # Assert
    assert result.path == BELOW_THRESHOLD


def test_screen_project_boundary_value_equals_ek1_threshold_is_ek1():
    # Arrange: dam_hydropower EK-1 threshold is 25 MWe exactly
    # Act
    result = screen_project("dam_hydropower", 25)
    # Assert
    assert result.path == EK1, "Value exactly at EK-1 threshold must classify as EK-1"


def test_screen_project_boundary_value_equals_ek2_threshold_is_ek2():
    # Arrange: quarry_mining EK-2 threshold is 10 ha exactly
    # Act
    result = screen_project("quarry_mining", 10)
    # Assert
    assert result.path == EK2, "Value exactly at EK-2 threshold must classify as EK-2 (not below)"


def test_screen_project_raises_for_unknown_project_id():
    with pytest.raises(ValueError):
        screen_project("unknown_project_type_xyz", 100)


def test_screen_project_raises_for_negative_value():
    with pytest.raises(ValueError):
        screen_project("thermal_power_plant", -10)


def test_screen_project_reasoning_mentions_project_name():
    # Arrange / Act
    result = screen_project("cement_plant", 600)
    # Assert
    assert "Cement production plant" in result.reasoning


# ---------------------------------------------------------------------------
# Impact matrix generator
# ---------------------------------------------------------------------------

def test_generate_impact_matrix_markdown_contains_project_name():
    # Arrange / Act
    md = generate_impact_matrix_markdown("airport")
    # Assert
    assert "Airport construction" in md


def test_generate_impact_matrix_markdown_has_table_rows_for_all_factors():
    # Arrange
    md = generate_impact_matrix_markdown("landfill_municipal")
    table_lines = [line for line in md.splitlines() if line.startswith("| ")]
    # Act: drop the header row, keep only the 8 data rows
    data_rows = table_lines[1:]
    placeholder_count = sum(row.count("-/-") for row in data_rows)
    # Assert: 8 factors x 4 activities = 32 placeholder cells
    assert len(data_rows) == 8
    assert placeholder_count == 32


def test_generate_impact_matrix_markdown_raises_for_unknown_project():
    with pytest.raises(ValueError):
        generate_impact_matrix_markdown("does_not_exist")


if __name__ == "__main__":
    import sys

    sys.exit(pytest.main([__file__, "-v"]))
