"""
ced_screening.py
-----------------
Core screening logic + Leopold-style impact-matrix generator for the
CED Screening Assistant. Pure functions, no I/O, so they are easy to unit
test (see tests_ced.py).
"""

from __future__ import annotations

from dataclasses import dataclass

from ced_rules import RULES, get_rule

EK1 = "EK-1 (Full EIA mandatory)"
EK2 = "EK-2 (Project-based screening required)"
BELOW_THRESHOLD = "Below threshold (outside EK-1 / EK-2 scope)"


@dataclass(frozen=True)
class ScreeningResult:
    """Immutable result of a screening decision for a single project."""

    project_id: str
    name_en: str
    parameter: str
    unit: str
    value: float
    path: str
    reasoning: str


def screen_project(project_id: str, value: float) -> ScreeningResult:
    """
    Determine the CED screening path for a project type and parameter value.

    Decision logic (representative, simplified):
      - value >= ek1_threshold  -> EK-1, full EIA mandatory
      - ek2_threshold <= value < ek1_threshold -> EK-2, screening decision needed
      - value < ek2_threshold -> below threshold, outside EK-1/EK-2 scope

    Raises:
        ValueError: if project_id is unknown or value is negative.
    """
    rule = get_rule(project_id)
    if rule is None:
        known = ", ".join(r["id"] for r in RULES)
        raise ValueError(f"Unknown project type '{project_id}'. Known types: {known}")

    if value < 0:
        raise ValueError(f"Parameter value must be non-negative, got {value}")

    ek1_t = rule["ek1_threshold"]
    ek2_t = rule["ek2_threshold"]

    if value >= ek1_t:
        path = EK1
        reasoning = (
            f"{rule['name_en']} at {value} {rule['unit']} meets or exceeds the "
            f"EK-1 threshold of {ek1_t} {rule['unit']}. A full Environmental "
            f"Impact Assessment (CED) report is mandatory before any "
            f"investment decision or construction permit."
        )
    elif value >= ek2_t:
        path = EK2
        reasoning = (
            f"{rule['name_en']} at {value} {rule['unit']} falls between the "
            f"EK-2 threshold ({ek2_t} {rule['unit']}) and the EK-1 threshold "
            f"({ek1_t} {rule['unit']}). The project is subject to a "
            f"project-based 'CED Gereklidir / CED Gerekli Degildir' screening "
            f"decision by the competent authority."
        )
    else:
        path = BELOW_THRESHOLD
        reasoning = (
            f"{rule['name_en']} at {value} {rule['unit']} is below the EK-2 "
            f"threshold of {ek2_t} {rule['unit']}. The project falls outside "
            f"EK-1 / EK-2 scope, though other environmental permits "
            f"(e.g. emission, discharge, or waste permits) may still apply."
        )

    return ScreeningResult(
        project_id=project_id,
        name_en=rule["name_en"],
        parameter=rule["parameter"],
        unit=rule["unit"],
        value=value,
        path=path,
        reasoning=reasoning,
    )


# ---------------------------------------------------------------------------
# Leopold-style mini impact matrix
# ---------------------------------------------------------------------------

# A trimmed set of representative project activities (columns) and
# environmental impact factors (rows), enough to demonstrate the Leopold
# matrix methodology without producing an unwieldy table.
IMPACT_ACTIVITIES = [
    "Site clearing & earthworks",
    "Construction / installation",
    "Operational phase",
    "Decommissioning",
]

IMPACT_FACTORS = [
    "Air quality",
    "Surface water quality",
    "Groundwater",
    "Soil / land use",
    "Noise",
    "Flora & fauna / biodiversity",
    "Landscape & visual",
    "Socio-economic (local community)",
]


def generate_impact_matrix_markdown(project_id: str) -> str:
    """
    Generate a Leopold-style impact-matrix SKELETON (magnitude/importance
    cells left blank as "-/-") in Markdown for the given project type.

    This is a methodology-demonstration skeleton: a real CED study would
    fill each cell with a magnitude (-5..+5) / importance (1..10) pair
    determined by an interdisciplinary expert team and site-specific data.
    """
    rule = get_rule(project_id)
    if rule is None:
        known = ", ".join(r["id"] for r in RULES)
        raise ValueError(f"Unknown project type '{project_id}'. Known types: {known}")

    header = "| Impact factor \\ Activity | " + " | ".join(IMPACT_ACTIVITIES) + " |"
    separator = "|---" * (len(IMPACT_ACTIVITIES) + 1) + "|"

    rows = []
    for factor in IMPACT_FACTORS:
        cells = " | ".join(["-/-"] * len(IMPACT_ACTIVITIES))
        rows.append(f"| {factor} | {cells} |")

    lines = [
        f"# Leopold-Style Impact Matrix Skeleton — {rule['name_en']}",
        "",
        "Cell format: `magnitude/importance` "
        "(magnitude: -5 to +5, importance: 1 to 10). "
        "Blank cells (`-/-`) are placeholders to be filled in by an "
        "interdisciplinary expert team using site-specific data. "
        "This skeleton is generated for METHODOLOGY DEMONSTRATION ONLY.",
        "",
        header,
        separator,
        *rows,
        "",
        "## Notes",
        f"- Project type: **{rule['name_en']}** ({rule['sector']} sector)",
        f"- Screening parameter: {rule['parameter']} ({rule['unit']})",
        "- Rows and columns are a representative subset; a full CED study "
        "would expand both axes to cover all relevant project activities "
        "and environmental/socio-economic factors.",
    ]
    return "\n".join(lines)
