# CED Screening Assistant

A small Python CLI tool that demonstrates the **PRE-SCREENING methodology**
used under Turkiye's Environmental Impact Assessment Regulation
("**CED Yonetmeligi**" — Cevresel Etki Degerlendirmesi Yonetmeligi).

> **Educational / coursework tool — NOT legal advice.** Thresholds encoded
> here are simplified, **representative examples for methodology
> demonstration only**, not a verbatim reproduction of the official EK-1 /
> EK-2 annex lists (which are periodically amended by the Turkish Ministry
> of Environment, Urbanization and Climate Change). For any real project,
> always consult the current official regulation text at
> [csb.gov.tr](https://csb.gov.tr).

Built to practice the core logic every ÇED pre-screening workflow relies on:
compare a project's defining parameter (installed capacity, area, daily
throughput, etc.) against sector-specific thresholds, then route the project
to the correct assessment path — data-driven rules table → decision engine
→ CLI → reproducible reporting, all in plain Python (no external services).

![CED thresholds chart](rules_threshold_chart.png)

## Key Findings

- The rules table encodes **15 representative project types** across
  **9 sectors** (Energy, Water, Waste, Mining, Industry, Transport,
  Tourism, Agriculture, Energy/Water) — see `ced_rules.py`.
- Each rule carries **two thresholds** (EK-2 screening trigger and EK-1
  mandatory-EIA trigger) on a single physical parameter such as MW, hectares,
  t/day, population equivalent (PE), or km.
- The bundled demo run screens **15 fixed scenarios**, one per project type:
  **7 resolve to EK-1** (full EIA mandatory), **4 to EK-2** (project-based
  screening decision), and **4 fall below threshold**.
- **15 automated unit tests pass** (`python -m pytest tests_ced.py`),
  covering rules-table integrity, boundary conditions (value exactly at a
  threshold), error handling, and the impact-matrix generator.
- The tool also generates a **Leopold-style impact-matrix skeleton**
  (8 environmental/socio-economic factor rows x 4 project-activity columns
  = 32 assessment cells) in Markdown for any project type.

(Findings regenerate automatically into [`FINDINGS.md`](FINDINGS.md) on every
`demo` run — no numbers here are hand-typed.)

## Features

1. **Data-driven rules table** (`ced_rules.py`) — 15 representative project
   types with EK-1 / EK-2 thresholds, stored as a plain Python list of dicts
   for easy inspection, testing, and future extension.
2. **Screening CLI** (`ced_screening_assistant.py screen <type> <value>`) —
   given a project type and its parameter value, prints the screening path
   (EK-1 full CED / EK-2 screening / below threshold) with a plain-language
   reasoning sentence.
3. **Leopold-style impact matrix generator**
   (`ced_screening_assistant.py matrix <type>`) — outputs a Markdown impact
   matrix skeleton (activities x environmental factors) ready to be filled
   in by an interdisciplinary team during an actual study.
4. **6+ passing unit tests** (`tests_ced.py`, 15 tests total) covering
   decision logic, boundary values, error handling, and the matrix
   generator — run with `python -m pytest tests_ced.py -v`.
5. **Reproducible demo + chart** — one command regenerates
   `DEMO_OUTPUT.md`, `FINDINGS.md`, and a threshold-comparison bar chart.

## How to run

```bash
pip install -r requirements.txt

# List all known project types and their thresholds
python ced_screening_assistant.py list

# Screen a specific project
python ced_screening_assistant.py screen thermal_power_plant 350

# Generate a Leopold-style impact matrix skeleton for a project type
python ced_screening_assistant.py matrix wind_power_plant

# Regenerate the demo run, FINDINGS.md, DEMO_OUTPUT.md and the chart
python ced_screening_assistant.py demo

# Run the test suite
python -m pytest tests_ced.py -v
```

### Example output

```
$ python ced_screening_assistant.py screen thermal_power_plant 350
Project type : Thermal power plant (thermal_power_plant)
Parameter    : 350.0 MWth (installed_capacity)
Screening path: EK-1 (Full EIA mandatory)
Reasoning    : Thermal power plant at 350.0 MWth meets or exceeds the EK-1
threshold of 300 MWth. A full Environmental Impact Assessment (CED) report
is mandatory before any investment decision or construction permit.
```

## Files

| File | Description |
|------|-------------|
| `ced_screening_assistant.py` | CLI entry point: `list`, `screen`, `matrix`, `demo` commands |
| `ced_rules.py` | Data-driven rules table (15 project types, EK-1/EK-2 thresholds) |
| `ced_screening.py` | Core screening decision engine + impact-matrix generator |
| `tests_ced.py` | 15 pytest unit tests (rules integrity, decision logic, matrix generator) |
| `rules_threshold_chart.png` | Bar chart comparing EK-1/EK-2 thresholds across project types |
| `DEMO_OUTPUT.md` | Auto-generated demo run: 15 scenarios, example CLI output, example matrix |
| `FINDINGS.md` | Auto-generated key findings summary |
| `requirements.txt` | Python dependencies (matplotlib, pytest) |

## Methodology notes

- The screening decision logic follows the two-tier structure of the real
  CED Yonetmeligi: **EK-1** projects require a full Environmental Impact
  Assessment report before any permit is issued; **EK-2** projects undergo
  a project-based "CED Gereklidir / CED Gerekli Degildir" screening decision
  by the competent authority; projects below both thresholds fall outside
  EK-1/EK-2 scope (though other environmental permits may still apply).
- The Leopold matrix (Leopold et al., 1971, USGS) is a standard
  interaction-matrix technique for systematically screening potential
  impacts of project activities against environmental and socio-economic
  factors. This tool generates the **skeleton structure only**; scoring
  magnitude/importance for each cell requires expert judgment and
  site-specific data, which is intentionally out of scope for an automated
  pre-screening tool.

## Author

**Mustafa Bahadır Özten** — Environmental Engineering, Hacettepe University.
Climate-tech · environmental data · EIA/ÇED · sustainable design.
