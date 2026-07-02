"""
ced_rules.py
------------
Data-driven rules table for the CED Screening Assistant.

IMPORTANT / DISCLAIMER
=======================
This module encodes a SIMPLIFIED, REPRESENTATIVE set of project categories and
thresholds inspired by the publicly known two-tier structure of Turkiye's
Environmental Impact Assessment Regulation (Cevresel Etki Degerlendirmesi
Yonetmeligi - "CED Yonetmeligi"):

    EK-1 ("Annex I")  -> Projects for which a full EIA report is MANDATORY.
    EK-2 ("Annex II") -> Projects subject to a "CED Gereklidir / CED Gerekli
                         Degildir" (EIA required / not required) PROJECT-BASED
                         SCREENING decision by the Ministry.
    Below threshold   -> Project falls outside EK-1 / EK-2 scope entirely
                         (may still need other environmental permits).

The specific capacity/area/tonnage numbers below are ROUNDED, REPRESENTATIVE
EXAMPLES FOR METHODOLOGY DEMONSTRATION ONLY. They approximate the real
regulation's structure and order of magnitude for teaching purposes but are
NOT a verbatim reproduction of the official annexes, which are periodically
amended by the Turkish Ministry of Environment, Urbanization and Climate
Change. For any real project, ALWAYS consult the current official CED
Yonetmeligi text and its up-to-date EK-1 / EK-2 lists published by the
Ministry (csb.gov.tr) -- this tool is coursework / portfolio software, NOT a
regulatory or legal instrument.

Data structure
--------------
RULES is a list of dicts, each describing one representative project type:

    {
        "id":            short machine key, e.g. "thermal_power_plant"
        "name_en":       English display name
        "name_tr":       Turkish display name
        "sector":        broad sector grouping
        "parameter":     the physical parameter screened on
        "unit":          unit of that parameter
        "ek1_threshold":  numeric threshold at/above which EK-1 (full EIA) applies
        "ek2_threshold":  numeric threshold at/above which EK-2 (screening) applies
                          (ek2_threshold <= value < ek1_threshold -> EK-2;
                           value < ek2_threshold -> below threshold)
        "notes":         short clarifying note
    }

Both thresholds use the SAME parameter/unit for a given rule, which keeps the
CLI logic simple and transparent for demonstration purposes.
"""

from __future__ import annotations

RULES: list[dict] = [
    {
        "id": "thermal_power_plant",
        "name_en": "Thermal power plant",
        "name_tr": "Termik enerji santrali",
        "sector": "Energy",
        "parameter": "installed_capacity",
        "unit": "MWth",
        "ek1_threshold": 300,
        "ek2_threshold": 100,
        "notes": "Coal/fuel-oil/gas-fired thermal generation capacity.",
    },
    {
        "id": "wind_power_plant",
        "name_en": "Wind power plant (RES)",
        "name_tr": "Ruzgar enerji santrali (RES)",
        "sector": "Energy",
        "parameter": "installed_capacity",
        "unit": "MWe",
        "ek1_threshold": 50,
        "ek2_threshold": 10,
        "notes": "Grid-connected onshore wind farms.",
    },
    {
        "id": "solar_power_plant",
        "name_en": "Solar power plant (GES)",
        "name_tr": "Gunes enerji santrali (GES)",
        "sector": "Energy",
        "parameter": "installed_capacity",
        "unit": "MWe",
        "ek1_threshold": 100,
        "ek2_threshold": 20,
        "notes": "Ground-mounted utility-scale photovoltaic plants.",
    },
    {
        "id": "dam_hydropower",
        "name_en": "Dam and hydroelectric power plant (HES)",
        "name_tr": "Baraj ve hidroelektrik santral (HES)",
        "sector": "Energy / Water",
        "parameter": "installed_capacity",
        "unit": "MWe",
        "ek1_threshold": 25,
        "ek2_threshold": 1,
        "notes": "Storage or run-of-river hydropower with a dam/regulator body.",
    },
    {
        "id": "landfill_municipal",
        "name_en": "Municipal solid waste landfill / disposal facility",
        "name_tr": "Duzenli katı atik depolama tesisi",
        "sector": "Waste",
        "parameter": "daily_capacity",
        "unit": "t/day",
        "ek1_threshold": 100,
        "ek2_threshold": 10,
        "notes": "Sanitary landfill or waste disposal/storage facility.",
    },
    {
        "id": "hazardous_waste_facility",
        "name_en": "Hazardous waste treatment / disposal facility",
        "name_tr": "Tehlikeli atik bertaraf/geri kazanim tesisi",
        "sector": "Waste",
        "parameter": "daily_capacity",
        "unit": "t/day",
        "ek1_threshold": 10,
        "ek2_threshold": 1,
        "notes": "Incineration, chemical treatment, or hazardous-waste storage.",
    },
    {
        "id": "wastewater_treatment_plant",
        "name_en": "Municipal wastewater treatment plant",
        "name_tr": "Evsel atiksu aritma tesisi",
        "sector": "Water",
        "parameter": "population_equivalent",
        "unit": "PE (population equivalent)",
        "ek1_threshold": 100000,
        "ek2_threshold": 20000,
        "notes": "Centralized municipal/urban WWTP capacity.",
    },
    {
        "id": "quarry_mining",
        "name_en": "Open-pit mining / quarry",
        "name_tr": "Acik ocak madencilik / tas ocagi",
        "sector": "Mining",
        "parameter": "extraction_area",
        "unit": "ha",
        "ek1_threshold": 200,
        "ek2_threshold": 10,
        "notes": "Surface extraction of minerals, aggregate, or stone.",
    },
    {
        "id": "cement_plant",
        "name_en": "Cement production plant",
        "name_tr": "Cimento uretim tesisi",
        "sector": "Industry",
        "parameter": "annual_production",
        "unit": "kt/year",
        "ek1_threshold": 500,
        "ek2_threshold": 100,
        "notes": "Clinker/cement manufacturing including kiln operations.",
    },
    {
        "id": "organized_industrial_zone",
        "name_en": "Organized industrial zone (OIZ)",
        "name_tr": "Organize sanayi bolgesi (OSB)",
        "sector": "Industry",
        "parameter": "site_area",
        "unit": "ha",
        "ek1_threshold": 200,
        "ek2_threshold": 50,
        "notes": "Planned multi-facility industrial zone development.",
    },
    {
        "id": "highway_road",
        "name_en": "Highway / motorway construction",
        "name_tr": "Otoyol / karayolu insaati",
        "sector": "Transport",
        "parameter": "length",
        "unit": "km",
        "ek1_threshold": 10,
        "ek2_threshold": 5,
        "notes": "New alignment intercity highway or motorway.",
    },
    {
        "id": "airport",
        "name_en": "Airport construction",
        "name_tr": "Havalimani insaati",
        "sector": "Transport",
        "parameter": "runway_length",
        "unit": "m",
        "ek1_threshold": 2100,
        "ek2_threshold": 1200,
        "notes": "New commercial/civil airport with a paved runway.",
    },
    {
        "id": "port_harbor",
        "name_en": "Port / harbor facility",
        "name_tr": "Liman / iskele tesisi",
        "sector": "Transport",
        "parameter": "vessel_capacity",
        "unit": "DWT",
        "ek1_threshold": 10000,
        "ek2_threshold": 1000,
        "notes": "Cargo, passenger, or fishing port infrastructure.",
    },
    {
        "id": "tourism_resort",
        "name_en": "Tourism resort / holiday village",
        "name_tr": "Turizm tesisi / tatil koyu",
        "sector": "Tourism",
        "parameter": "bed_capacity",
        "unit": "beds",
        "ek1_threshold": 500,
        "ek2_threshold": 100,
        "notes": "Coastal or mountain tourism accommodation development.",
    },
    {
        "id": "poultry_livestock_farm",
        "name_en": "Intensive livestock / poultry farm",
        "name_tr": "Yogun hayvancilik / kumes tesisi",
        "sector": "Agriculture",
        "parameter": "animal_capacity",
        "unit": "head equivalent",
        "ek1_threshold": 60000,
        "ek2_threshold": 10000,
        "notes": "Intensive rearing installation for poultry or livestock.",
    },
]


def get_rule(project_id: str) -> dict | None:
    """Return the rule dict matching ``project_id``, or None if not found."""
    for rule in RULES:
        if rule["id"] == project_id:
            return rule
    return None


def list_ids() -> list[str]:
    """Return all known project type ids, in table order."""
    return [rule["id"] for rule in RULES]
