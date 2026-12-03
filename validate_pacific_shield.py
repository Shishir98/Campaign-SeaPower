#!/usr/bin/env python3
"""Static consistency checks for the Pacific Shield Task Force Mode campaign."""

from __future__ import annotations

import argparse
import csv
import hashlib
import math
import re
import struct
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import date
from pathlib import Path


ENTITY_RE = re.compile(
    r"^(?P<side>Taskforce[12]|Neutral)"
    r"(?P<kind>Vessel|Submarine|Aircraft|LandUnit)"
    r"(?P<number>\d+)$"
)
TRIGGER_RE = re.compile(r"^Trigger\d+$")
SECTION_RE = re.compile(r"^\[([^\]]+)\]\s*$")
MISSION_RE = re.compile(r"^Mission(\d+)$")
STALE_ACTIVE_CONTENT = re.compile(
    r"plan_956em_2005|plan_type_052c|plaaf_j-10a|"
    r"kpn_ms_armed_poltava|SquadronReference=Squadron3|"
    r"pla_yj-62_tel|pla_hy-3_launcher",
    re.IGNORECASE,
)
COASTAL_DEFENSE_EXPECTATIONS: dict[
    int, tuple[tuple[str, str, str, float, float, float | None], ...]
] = {
    1: (
        ("wp_cross_slot", "Variant1", "China", 19.425, 110.725, 80 * 0.5399568),
    ),
    2: (
        ("wp_cross_slot", "Variant1", "China", 24.575, 118.625, 80 * 0.5399568),
        ("pla_aaa_type65", "Variant1", "China", 24.725, 118.725, None),
    ),
    3: (
        ("wp_cross_slot", "Variant1", "China", 30.025, 122.325, 80 * 0.5399568),
        ("pla_hy-2_launcher", "Variant1", "China", 30.025, 122.275, 50.0),
        ("pla_aaa_type65", "Variant1", "China", 29.975, 122.275, None),
    ),
    4: (
        ("wp_cross_slot", "Variant1", "China", 36.067, 120.383, 80 * 0.5399568),
        ("pla_hy-2_launcher", "Variant1", "China", 36.075, 120.425, 50.0),
        ("wp_sam_site_sa-2", "Variant1", "China", 36.125, 120.525, 27.0),
        ("pla_aaa_type65", "Variant1", "China", 36.125, 120.425, None),
    ),
    5: (
        ("wp_cross_slot", "Variant1", "China", 30.025, 122.175, 80 * 0.5399568),
    ),
    6: (
        ("wp_cross_slot", "Variant1", "China", 20.025, 110.225, 80 * 0.5399568),
        ("pla_hy-2_launcher", "Variant1", "China", 19.975, 110.275, 50.0),
        ("wp_sam_site_sa-2", "Variant1", "China", 19.975, 110.425, 27.0),
        ("pla_aaa_type65", "Variant1", "China", 20.050, 110.210, None),
    ),
    7: (
        ("wp_cross_slot", "Variant1", "China", 36.067, 120.383, 80 * 0.5399568),
        ("pla_hy-2_launcher", "Variant1", "China", 36.075, 120.425, 50.0),
        ("pla_hy-2_launcher", "Variant1", "China", 36.125, 120.475, 50.0),
        ("wp_sam_site_sa-2", "Variant1", "China", 36.125, 120.525, 27.0),
        ("pla_aaa_type65", "Variant1", "China", 36.125, 120.425, None),
    ),
    9: (
        ("wp_cross_slot", "Variant1", "China", 26.050, 119.420, 80 * 0.5399568),
        ("pla_hy-2_launcher", "Variant1", "China", 26.080, 119.450, 50.0),
        ("pla_hy-2_launcher", "Variant1", "China", 26.125, 119.525, 50.0),
        ("wp_sam_site_sa-2", "Variant1", "China", 26.000, 119.550, 27.0),
        ("pla_aaa_type65", "Variant1", "China", 26.040, 119.470, None),
        ("wp_cross_slot", "Variant1", "China", 26.120, 119.480, 80 * 0.5399568),
    ),
    10: (
        ("wp_cross_slot", "Variant1", "China", 30.025, 122.175, 80 * 0.5399568),
        ("pla_hy-2_launcher", "Variant1", "China", 30.055, 122.235, 50.0),
        ("pla_hy-2_launcher", "Variant1", "China", 30.040, 122.280, 50.0),
        ("pla_hy-2_launcher", "Variant1", "China", 30.025, 122.325, 50.0),
        ("wp_cross_slot", "Variant1", "China", 30.025, 122.275, 80 * 0.5399568),
        ("wp_sam_site_sa-2", "Variant1", "China", 29.975, 122.275, 27.0),
        ("pla_aaa_type65", "Variant1", "China", 30.050, 122.210, None),
    ),
}
POST_2005_COASTAL_ASSETS = {"pla_yj-62_tel"}
MISSION_DIFFICULTY_EXPECTATIONS = {
    1: 3,
    2: 3,
    3: 4,
    4: 4,
    5: 4,
    6: 4,
    7: 4,
    8: 4,
    9: 5,
    10: 5,
}


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self._warning_set: set[str] = set()

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        if message not in self._warning_set:
            self.warnings.append(message)
            self._warning_set.add(message)


def parse_ini(path: Path, report: Report) -> dict[str, dict[str, str]]:
    sections: dict[str, dict[str, str]] = {}
    section = ""
    try:
        lines = path.read_text(encoding="utf-8-sig").splitlines()
    except (OSError, UnicodeError) as exc:
        report.error(f"{path}: cannot read INI: {exc}")
        return sections

    for line_number, raw in enumerate(lines, start=1):
        line = raw.strip()
        if not line or line.startswith((";", "#")):
            continue
        match = SECTION_RE.match(line)
        if match:
            section = match.group(1)
            if section in sections:
                report.error(f"{path}:{line_number}: duplicate section [{section}]")
            sections.setdefault(section, {})
            continue
        if "=" not in line:
            report.warn(f"{path}:{line_number}: unrecognized INI line")
            continue
        if not section:
            # Campaign metadata begins with the supported Base= directive.
            continue
        key, value = (part.strip() for part in line.split("=", 1))
        if key in sections[section]:
            report.error(
                f"{path}:{line_number}: duplicate key {key!r} in [{section}]"
            )
        sections[section][key] = value
    return sections


def as_int(value: str | None, default: int = 0) -> int:
    try:
        return int(value) if value is not None else default
    except ValueError:
        return default


def as_float(value: str | None) -> float | None:
    try:
        return float(value) if value is not None else None
    except ValueError:
        return None


def parse_inventory(path: Path, report: Report) -> dict[tuple[str, str], list[dict[str, str]]]:
    records: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    try:
        with path.open(encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                records[(row.get("unit_id", ""), row.get("reference", ""))].append(row)
    except (OSError, UnicodeError, csv.Error) as exc:
        report.error(f"{path}: cannot read inventory CSV: {exc}")
    return records


def read_mission_date(sections: dict[str, dict[str, str]], report: Report, path: Path) -> date | None:
    parts = sections.get("Environment", {}).get("Date", "").split(",")
    if len(parts) != 3:
        report.error(f"{path}: [Environment] Date must be YYYY,M,D")
        return None
    try:
        return date(*(int(part.strip()) for part in parts))
    except ValueError:
        report.error(f"{path}: invalid [Environment] Date")
        return None


def distance_nm(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    radius_nm = 3440.065
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = phi2 - phi1
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    return 2 * radius_nm * math.asin(min(1.0, math.sqrt(a)))


def check_date_screen(
    record: dict[str, str], mission_date: date, location: str, report: Report
) -> None:
    raw = record.get("service_date", "").strip()
    if not raw:
        return
    parts = raw.split("|", 1)
    start = as_int(parts[0], 0)
    end = as_int(parts[1], 0) if len(parts) > 1 else 0
    if start and start > mission_date.year:
        report.error(f"{location}: service date {raw!r} starts after the mission")
    if end and end < mission_date.year:
        report.error(f"{location}: service date {raw!r} ends before the mission")
    if start == mission_date.year:
        report.warn(
            f"{location}: variant starts in {mission_date.year}; metadata does not "
            "establish exact operational availability"
        )


def check_unit_references(
    mission_path: Path,
    sections: dict[str, dict[str, str]],
    mission_date: date | None,
    inventory: dict[tuple[str, str], list[dict[str, str]]],
    report: Report,
) -> None:
    for section_name, values in sections.items():
        if not ENTITY_RE.match(section_name):
            continue
        unit_id = values.get("Type", "").strip()
        reference = values.get("VariantReference", values.get("SquadronReference", "")).strip()
        location = f"{mission_path.name} [{section_name}]"
        if not unit_id or not reference:
            report.error(f"{location}: missing Type or VariantReference/SquadronReference")
            continue
        matches = inventory.get((unit_id, reference), [])
        if not matches and reference == "Default":
            for (candidate_id, _), records in inventory.items():
                if candidate_id != unit_id:
                    continue
                for row in records:
                    variant_file = Path(row.get("variant_file", ""))
                    if variant_file.is_file() and re.search(
                        r"(?m)^\s*\[Default\]\s*(?:[#;].*)?$",
                        variant_file.read_text(encoding="utf-8-sig"),
                    ):
                        matches.append(row)
                        break
                if matches:
                    break
        if not matches:
            available = sorted(
                {
                    candidate_reference
                    for (candidate_id, candidate_reference) in inventory
                    if candidate_id == unit_id
                }
            )
            if available:
                report.error(
                    f"{location}: {unit_id} exists in Unit-Inventory.csv, but "
                    f"{reference} is unavailable; indexed variants are {available}"
                )
            else:
                report.error(
                    f"{location}: {unit_id} is absent from the indexed base-game and "
                    "enabled-Workshop assets; unindexed external mods cannot be ruled out"
                )
            continue
        if len({row.get("variant_provider", "") for row in matches}) > 1:
            report.warn(f"{location}: {unit_id} / {reference} has multiple providers in inventory")
        for row in matches:
            provider = row.get("variant_provider", "")
            sources = re.split(r"[;|]", row.get("unit_definition_sources", ""))
            accessible_source = False
            for source in sources:
                _, separator, source_path = source.strip().partition(":")
                if separator and Path(source_path).is_file():
                    accessible_source = True
            if not accessible_source:
                message = (
                    f"{location}: {provider or 'external'} definition is indexed but its "
                    "source file is inaccessible; contents are unverified, not presumed absent"
                )
                if provider == "original":
                    report.error(message)
                else:
                    report.warn(message)
            variant_path = Path(row.get("variant_file", ""))
            if row.get("variant_file") and not variant_path.is_file():
                message = (
                    f"{location}: {provider or 'external'} variant file is inaccessible; "
                    "the indexed asset is not presumed absent"
                )
                if provider == "original":
                    report.error(message)
                else:
                    report.warn(message)
        if mission_date:
            for row in matches:
                if row.get("date_screen") == "2005 outside stated range":
                    report.error(f"{location}: inventory screens {unit_id} / {reference} out of date")
                elif row.get("date_screen") == "unknown":
                    report.warn(f"{location}: inventory has no date for {unit_id} / {reference}")
                check_date_screen(row, mission_date, location, report)
        loadout = values.get("LoadoutVariant", "").strip()
        if loadout:
            offered: set[str] = set()
            for row in matches:
                loadout_list = row.get("available_loadouts", "")
                if ":" in loadout_list:
                    loadout_list = loadout_list.split(":", 1)[1]
                offered.update(
                    item.strip()
                    for item in loadout_list.split(",")
                    if item.strip()
                )
            if offered and loadout not in offered:
                report.error(f"{location}: loadout {loadout!r} is not listed in inventory")


def check_declared_sections(
    path: Path, sections: dict[str, dict[str, str]], report: Report
) -> None:
    mission = sections.get("Mission", {})
    found: dict[str, list[int]] = defaultdict(list)
    for section_name in sections:
        match = ENTITY_RE.match(section_name)
        if not match:
            continue
        side, kind, number = match.group("side", "kind", "number")
        plural = {
            "Vessel": "Vessels",
            "Submarine": "Submarines",
            "Aircraft": "Aircraft",
            "LandUnit": "LandUnits",
        }[kind]
        key = f"NumberOf{side}{plural}" if side != "Neutral" else f"NumberOfNeutral{plural}"
        found[key].append(int(number))

    declared_keys = [
        key for key in mission if key.startswith("NumberOfTaskforce") or key.startswith("NumberOfNeutral")
    ]
    for key in declared_keys:
        declared = as_int(mission.get(key), -1)
        actual_numbers = sorted(found.get(key, []))
        if declared != len(actual_numbers):
            report.error(f"{path.name}: [Mission] {key}={declared}, but found {len(actual_numbers)} sections")
        if actual_numbers and actual_numbers != list(range(1, len(actual_numbers) + 1)):
            report.error(f"{path.name}: {key} sections are not numbered consecutively: {actual_numbers}")
    for key, actual_numbers in found.items():
        if key not in mission and actual_numbers:
            report.error(f"{path.name}: entity sections exist without [Mission] {key}")

    trigger_sections = sorted(
        (name for name in sections if TRIGGER_RE.match(name)),
        key=lambda name: int(name[7:]),
    )
    expected_triggers = as_int(mission.get("NumberOfTriggers"), -1)
    if expected_triggers != len(trigger_sections):
        report.error(
            f"{path.name}: NumberOfTriggers={expected_triggers}, "
            f"but found {len(trigger_sections)} trigger sections"
        )
    if trigger_sections and [int(name[7:]) for name in trigger_sections] != list(
        range(1, len(trigger_sections) + 1)
    ):
        report.error(f"{path.name}: trigger sections are not numbered consecutively")

    symbols = sections.get("MapSymbols", {})
    symbol_count = as_int(symbols.get("NumberOfSymbols"), -1)
    symbol_names = [
        symbols.get(f"Symbol{index}", "")
        for index in range(1, symbol_count + 1)
    ] if symbol_count >= 0 else []
    actual_symbols = [key for key in symbols if re.fullmatch(r"Symbol\d+", key)]
    if symbol_count != len(actual_symbols):
        report.error(f"{path.name}: MapSymbols NumberOfSymbols does not match SymbolN keys")
    for symbol in symbol_names:
        if symbol and symbol not in sections:
            report.error(f"{path.name}: MapSymbols references missing [{symbol}]")

    zones = sections.get("Zones", {})
    zone_count = as_int(zones.get("NumberOfZones"), -1)
    zone_names = [
        zones.get(f"Zone{index}", "")
        for index in range(1, zone_count + 1)
    ] if zone_count >= 0 else []
    actual_zones = [key for key in zones if re.fullmatch(r"Zone\d+", key)]
    if zone_count != len(actual_zones):
        report.error(f"{path.name}: Zones NumberOfZones does not match ZoneN keys")
    for zone in zone_names:
        if zone and zone not in sections:
            report.error(f"{path.name}: Zones references missing [{zone}]")


def check_trigger_references(
    path: Path, sections: dict[str, dict[str, str]], report: Report
) -> None:
    known_sections = set(sections)
    trigger_names = {name for name in sections if TRIGGER_RE.match(name)}
    objectives = set(sections.get("Taskforce1_Objectives", {}))
    for section_name, values in sections.items():
        if not TRIGGER_RE.match(section_name):
            continue
        for key, value in values.items():
            if key.endswith("_Units"):
                for unit in (item.strip() for item in value.split(",")):
                    if unit and unit not in known_sections:
                        report.error(f"{path.name} [{section_name}]: unit reference {unit!r} is missing")
            if key.endswith("_Triggers") or key == "Action_DisableTriggers":
                for trigger in (item.strip() for item in value.split(",")):
                    if trigger and trigger not in trigger_names:
                        report.error(f"{path.name} [{section_name}]: trigger reference {trigger!r} is missing")
            if key in ("Action_ObjectivesCompleted", "Action_ObjectivesFailed"):
                for objective in (item.strip() for item in value.split(",")):
                    if objective and objective not in objectives:
                        report.error(f"{path.name} [{section_name}]: objective {objective!r} is missing")

        completed = values.get("ConditionsCompleted", "")
        for condition in re.findall(r"<(Condition\d+)>", completed):
            if f"Condition_{condition}_Type" not in values:
                report.error(f"{path.name} [{section_name}]: {condition} is used but has no Type")
    for section_name, values in sections.items():
        for key, value in values.items():
            if key.startswith("HomeBase"):
                ref = value.strip()
                if ref and ref not in known_sections:
                    report.error(f"{path.name} [{section_name}]: HomeBase reference {ref!r} is missing")


def check_geometry(
    path: Path, sections: dict[str, dict[str, str]], report: Report
) -> None:
    env = sections.get("Environment", {})
    map_lat = as_float(env.get("MapCenterLatitude"))
    map_lon = as_float(env.get("MapCenterLongitude"))
    initial_lat = as_float(sections.get("Language_en", {}).get("MissionBriefingMapInitialLatitude"))
    initial_lon = as_float(sections.get("Language_en", {}).get("MissionBriefingMapInitialLongitude"))
    if None in (map_lat, map_lon, initial_lat, initial_lon):
        report.error(f"{path.name}: missing map/environment center or briefing map center")
        return
    if abs(map_lat - initial_lat) > 0.05 or abs(map_lon - initial_lon) > 0.05:
        report.error(f"{path.name}: briefing and environment map centers differ")

    check_estimated_map_symbols(path, sections, report)

    operating = sections.get("MapSymbol_OperatingArea", {})
    point = operating.get("GeoPoint", "").split(",")
    if len(point) >= 2:
        op_lat, op_lon = as_float(point[0]), as_float(point[1])
        if op_lat is not None and op_lon is not None:
            if distance_nm(map_lat, map_lon, op_lat, op_lon) > 10:
                report.error(f"{path.name}: operating-area symbol is over 10 NM from map center")
    else:
        report.error(f"{path.name}: missing MapSymbol_OperatingArea GeoPoint")

    deployment = sections.get("Zone_Deployment", {})
    point = deployment.get("GeoPoint", "").split(",")
    if len(point) >= 2:
        zone_lat, zone_lon = as_float(point[0]), as_float(point[1])
        if zone_lat is not None and zone_lon is not None:
            if distance_nm(map_lat, map_lon, zone_lat, zone_lon) > 100:
                report.warn(f"{path.name}: deployment zone is over 100 NM from map center")

    airbase_symbols = [
        values for name, values in sections.items()
        if name.startswith("MapSymbol_") and values.get("Domain") == "Airbase"
    ]
    land_units = [
        (name, values) for name, values in sections.items()
        if re.fullmatch(r"Taskforce[12]LandUnit\d+", name)
    ]
    for symbol in airbase_symbols:
        point = symbol.get("GeoPoint", "").split(",")
        if len(point) < 2:
            report.error(f"{path.name}: airbase map symbol has no GeoPoint")
            continue
        try:
            symbol_point = (float(point[0]), float(point[1]))
        except ValueError:
            report.error(f"{path.name}: airbase map symbol has invalid GeoPoint")
            continue
        candidates = []
        for name, values in land_units:
            geo = values.get("GeoPosition", "").split(",")
            if len(geo) >= 2:
                try:
                    candidates.append((name, float(geo[0]), float(geo[1])))
                except ValueError:
                    pass
        if not candidates:
            report.error(f"{path.name}: airbase symbol exists without a land-unit entity")
        elif min(distance_nm(symbol_point[0], symbol_point[1], lat, lon) for _, lat, lon in candidates) > 1:
            report.error(f"{path.name}: airbase symbol does not match a land-unit GeoPosition")


def check_estimated_map_symbols(
    path: Path, sections: dict[str, dict[str, str]], report: Report
) -> None:
    match = re.match(r"^(\d{2}) ", path.stem)
    if not match:
        return
    mission_number = int(match.group(1))
    map_symbols = sections.get("MapSymbols", {})
    declared = {
        value for key, value in map_symbols.items()
        if re.fullmatch(r"Symbol\d+", key)
    }
    required = {"MapSymbol_ContactArea"}
    asset_types = {
        item[0]
        for item in COASTAL_DEFENSE_EXPECTATIONS.get(mission_number, ())
    }
    if "wp_cross_slot" in asset_types:
        required.add("MapSymbol_EstimatedCoastalSurveillance")
    if "pla_hy-2_launcher" in asset_types:
        required.add("MapSymbol_EstimatedHY2")
    if "wp_sam_site_sa-2" in asset_types:
        required.add("MapSymbol_EstimatedAreaSAM")
    if "pla_aaa_type65" in asset_types:
        required.add("MapSymbol_EstimatedPointDefense")

    expected_radii = {
        "MapSymbol_EstimatedCoastalSurveillance": {
            1: 80 * 0.5399568,
            2: 80 * 0.5399568,
            3: 80 * 0.5399568,
            4: 80 * 0.5399568,
            5: 80 * 0.5399568,
            6: 80 * 0.5399568,
            7: 80 * 0.5399568,
            9: 45.8,
            10: 45.8,
        },
        "MapSymbol_EstimatedHY2": {
            3: 50.0,
            4: 50.0,
            6: 50.0,
            7: 51.9,
            9: 52.4,
            10: 52.5,
        },
        "MapSymbol_EstimatedAreaSAM": 27.0,
        "MapSymbol_EstimatedPointDefense": 3.5 / 1.852,
    }
    language = sections.get("Language_en", {})
    for name in sorted(required):
        if name not in declared:
            report.error(f"{path.name}: missing estimated map symbol {name}")
            continue
        symbol = sections.get(name, {})
        label_key = symbol.get("LabelKey", "")
        label = language.get(f"{label_key}_en", "")
        if "estimated" not in label.casefold():
            report.error(f"{path.name} [{name}]: label must identify the area as Estimated")
        if set(symbol.get("VisibleIn", "").split(",")) != {"CampaignMap", "BriefingMap"}:
            report.error(f"{path.name} [{name}]: estimated symbols must appear on both maps")
        if name == "MapSymbol_ContactArea" and symbol.get("Kind") != "Oval":
            report.error(f"{path.name} [{name}]: ship deployment spread must be an oval")
        if symbol.get("Kind") in {"Circle", "Oval"}:
            fill_opacity = as_float(symbol.get("FillOpacity"))
            if fill_opacity is None or fill_opacity > 0.02:
                report.error(f"{path.name} [{name}]: estimated outlines must not use a strong fill")
        if name in expected_radii:
            radius = as_float(symbol.get("RadiusNm"))
            expected_radius = expected_radii[name]
            if isinstance(expected_radius, dict):
                expected_radius = expected_radius.get(mission_number)
            if (
                expected_radius is None
                or radius is None
                or abs(radius - expected_radius) > 0.02
            ):
                report.error(
                    f"{path.name} [{name}]: radius does not match the asset-definition-based estimate"
                )

    contact = sections.get("MapSymbol_ContactArea", {})
    point = contact.get("GeoPoint", "").split(",")
    env = sections.get("Environment", {})
    map_lat = as_float(env.get("MapCenterLatitude"))
    map_lon = as_float(env.get("MapCenterLongitude"))
    contact_lat = as_float(point[0]) if len(point) >= 2 else None
    contact_lon = as_float(point[1]) if len(point) >= 2 else None
    radius_x = as_float(contact.get("RadiusXNm"))
    radius_z = as_float(contact.get("RadiusZNm"))
    bearing = as_float(contact.get("Bearing"))
    if None in (map_lat, map_lon, contact_lat, contact_lon, radius_x, radius_z, bearing):
        report.error(f"{path.name}: contact estimate has invalid geometry")
    elif radius_x <= 0 or radius_z <= 0 or bearing != 0:
        report.error(f"{path.name}: contact estimate must be an unrotated, positive ellipse")
    else:
        longitude_scale = 60 * math.cos(math.radians(map_lat))
        center_x = (contact_lon - map_lon) * longitude_scale
        center_z = (contact_lat - map_lat) * 60
        for name, values in sections.items():
            if not re.fullmatch(r"Taskforce2Vessel\d+", name):
                continue
            positions = nm_positions(values.get("RelativePositionInNM", ""))
            if positions:
                east, north = positions[0]
                if ((east - center_x) / radius_x) ** 2 + ((north - center_z) / radius_z) ** 2 > 1:
                    report.error(f"{path.name} [{name}]: start is outside the contact estimate")

    for name in ("MapSymbol_Facility", "MapSymbol_Airbase"):
        symbol = sections.get(name, {})
        if not symbol:
            continue
        if any(key in symbol for key in ("RadiusNm", "RadiusXNm", "RadiusZNm")):
            report.error(
                f"{path.name} [{name}]: facility references must not imply a defense radius"
            )
        if name == "MapSymbol_Facility" and symbol.get("Kind") != "Label":
            report.error(f"{path.name} [{name}]: facility references must be point labels")
        if (
            name == "MapSymbol_Facility"
            and symbol.get("VisibleIn") != "BriefingMap"
        ):
            report.error(
                f"{path.name} [{name}]: facility references must be briefing-map only"
            )


LOWRES_GRID_WIDTH = 7200
LOWRES_GRID_HEIGHT = 3600


def load_lowres_terrain(path: Path, report: Report) -> bytes | None:
    if not path.is_file():
        report.warn(f"terrain validation skipped: installed raster not found at {path}")
        return None
    try:
        terrain = path.read_bytes()
    except OSError as exc:
        report.error(f"{path}: cannot read terrain raster: {exc}")
        return None
    expected_size = LOWRES_GRID_WIDTH * LOWRES_GRID_HEIGHT * 2
    if len(terrain) != expected_size:
        report.error(
            f"{path}: expected {expected_size} bytes for the low-resolution terrain raster, "
            f"found {len(terrain)}"
        )
        return None
    report.warn(
        "terrain checks use the installed 0.05-degree low-resolution raster; "
        "near-shore placement still needs in-game confirmation"
    )
    return terrain


def lowres_elevation(terrain: bytes, latitude: float, longitude: float) -> int | None:
    if not (-90 <= latitude <= 90 and -180 <= longitude <= 180):
        return None
    x = min(LOWRES_GRID_WIDTH - 1, int((longitude + 180) * 20))
    y = min(LOWRES_GRID_HEIGHT - 1, int((90 - latitude) * 20))
    return struct.unpack_from("<h", terrain, (y * LOWRES_GRID_WIDTH + x) * 2)[0]


def nm_positions(value: str) -> list[tuple[float, float]]:
    positions: list[tuple[float, float]] = []
    for waypoint in value.split("|"):
        coordinate_text = waypoint.split("/", 1)[0]
        parts = coordinate_text.split(",")
        if len(parts) < 3:
            continue
        east, north = as_float(parts[0]), as_float(parts[2])
        if east is not None and north is not None:
            positions.append((east, north))
    return positions


def check_surface_terrain(
    mission_path: Path,
    sections: dict[str, dict[str, str]],
    terrain: bytes | None,
    report: Report,
) -> None:
    if terrain is None:
        return
    environment = sections.get("Environment", {})
    center_lat = as_float(environment.get("MapCenterLatitude"))
    center_lon = as_float(environment.get("MapCenterLongitude"))
    if center_lat is None or center_lon is None:
        report.error(f"{mission_path.name}: terrain validation requires a map center")
        return
    longitude_scale = 60 * math.cos(math.radians(center_lat))
    for section_name, values in sections.items():
        if re.fullmatch(r"(?:Taskforce[12]|Neutral)Vessel\d+", section_name):
            for field in ("RelativePositionInNM", "Waypoints"):
                raw_position = values.get(field, "")
                if not raw_position:
                    continue
                positions = nm_positions(raw_position)
                if not positions:
                    report.warn(
                        f"{mission_path.name} [{section_name}]: cannot parse {field} "
                        "for terrain validation"
                    )
                    continue
                for index, (east, north) in enumerate(positions, start=1):
                    latitude = center_lat + north / 60
                    longitude = center_lon + east / longitude_scale
                    elevation = lowres_elevation(terrain, latitude, longitude)
                    location = f"{mission_path.name} [{section_name}] {field} point {index}"
                    if elevation is None:
                        report.error(f"{location}: coordinate falls outside the terrain raster")
                    elif elevation >= 0:
                        report.error(
                            f"{location}: vessel position samples land at {elevation} m"
                        )
                    elif elevation > -20:
                        report.warn(
                            f"{location}: shallow-water placement samples {elevation} m; "
                            "verify in game"
                        )
            positions = nm_positions(values.get("RelativePositionInNM", ""))
            positions += nm_positions(values.get("Waypoints", ""))
            for index, (start, end) in enumerate(zip(positions, positions[1:]), start=1):
                samples = max(1, math.ceil(math.dist(start, end) * 2))
                for step in range(1, samples):
                    fraction = step / samples
                    east = start[0] + (end[0] - start[0]) * fraction
                    north = start[1] + (end[1] - start[1]) * fraction
                    elevation = lowres_elevation(
                        terrain, center_lat + north / 60, center_lon + east / longitude_scale
                    )
                    if elevation is not None and elevation >= 0:
                        report.warn(
                            f"{mission_path.name} [{section_name}]: route leg {index} "
                            "crosses sampled land; verify and reroute"
                        )
                        break
        elif re.fullmatch(r"Taskforce[12]LandUnit\d+", section_name):
            parts = values.get("GeoPosition", "").split(",")
            if len(parts) < 2:
                report.error(
                    f"{mission_path.name} [{section_name}]: missing GeoPosition for terrain validation"
                )
                continue
            latitude, longitude = as_float(parts[0]), as_float(parts[1])
            if latitude is None or longitude is None:
                report.error(
                    f"{mission_path.name} [{section_name}]: invalid GeoPosition for terrain validation"
                )
                continue
            elevation = lowres_elevation(terrain, latitude, longitude)
            location = f"{mission_path.name} [{section_name}] GeoPosition"
            if elevation is None:
                report.error(f"{location}: coordinate falls outside the terrain raster")
            elif elevation < 1:
                report.error(
                    f"{location}: land unit requires at least 1 m elevation, found {elevation} m"
                )
            elif elevation < 30:
                report.warn(
                    f"{location}: only {elevation} m elevation in the low-resolution raster; "
                    "verify the site in game"
                )

    zone = sections.get("Zone_Deployment", {})
    point = zone.get("GeoPoint", "").split(",")
    latitude = as_float(point[0]) if len(point) >= 2 else None
    longitude = as_float(point[1]) if len(point) >= 2 else None
    width = as_float(zone.get("WidthNm"))
    height = as_float(zone.get("HeightNm"))
    if None in (latitude, longitude, width, height) or width <= 0 or height <= 0:
        report.error(f"{mission_path.name}: invalid deployment rectangle")
        return
    longitude_scale = 60 * math.cos(math.radians(latitude))
    x_samples, z_samples = math.ceil(width * 2), math.ceil(height * 2)
    shallowest = None
    for x in range(x_samples + 1):
        for z in range(z_samples + 1):
            east = width * (x / x_samples - 0.5)
            north = height * (z / z_samples - 0.5)
            elevation = lowres_elevation(
                terrain, latitude + north / 60, longitude + east / longitude_scale
            )
            if elevation is None:
                report.error(f"{mission_path.name}: deployment zone falls outside terrain raster")
                return
            if shallowest is None or elevation > shallowest:
                shallowest = elevation
    if shallowest is not None and shallowest > -20:
        report.warn(
            f"{mission_path.name}: deployment zone samples {shallowest} m elevation; "
            "verify and relocate if necessary"
        )


def check_coastal_defense(
    mission_number: int,
    mission_path: Path,
    sections: dict[str, dict[str, str]],
    inventory: dict[tuple[str, str], list[dict[str, str]]],
    report: Report,
) -> None:
    expected_units = COASTAL_DEFENSE_EXPECTATIONS.get(mission_number, ())
    enemy_land = sorted(
        (
            name for name in sections
            if re.fullmatch(r"Taskforce2LandUnit\d+", name)
        ),
        key=lambda name: int(name.rsplit("LandUnit", 1)[1]),
    )
    if len(enemy_land) != len(expected_units):
        report.error(
            f"{mission_path.name}: expected {len(expected_units)} enemy coastal land units, "
            f"found {len(enemy_land)}"
        )
    if any(
        sections[name].get("Type", "") in POST_2005_COASTAL_ASSETS
        for name in enemy_land
    ):
        report.error(f"{mission_path.name}: a post-2005 coastal asset is active")

    env = sections.get("Environment", {})
    center_lat = as_float(env.get("MapCenterLatitude"))
    center_lon = as_float(env.get("MapCenterLongitude"))
    for index, expected in enumerate(expected_units, start=1):
        unit_id, reference, nation, expected_lat, expected_lon, max_range_nm = expected
        section_name = f"Taskforce2LandUnit{index}"
        values = sections.get(section_name)
        if values is None:
            continue
        location = f"{mission_path.name} [{section_name}]"
        if values.get("Type") != unit_id:
            report.error(f"{location}: expected {unit_id}, found {values.get('Type', '')!r}")
        if values.get("VariantReference") != reference:
            report.error(
                f"{location}: expected {reference}, found {values.get('VariantReference', '')!r}"
            )
        if values.get("Nation") != nation:
            report.error(f"{location}: expected Nation={nation}")
        if values.get("Type") == "wp_cross_slot" and values.get("RadarsActive", "").casefold() != "true":
            report.error(f"{location}: Cross Slot must have RadarsActive=True")

        position = values.get("GeoPosition", "").split(",")
        if len(position) < 3:
            report.error(f"{location}: GeoPosition must include latitude, longitude and placement mode")
            continue
        latitude, longitude = as_float(position[0]), as_float(position[1])
        if latitude is None or longitude is None or not (-90 <= latitude <= 90 and -180 <= longitude <= 180):
            report.error(f"{location}: GeoPosition has invalid latitude/longitude")
            continue
        if position[2].strip().casefold() != "grounded":
            report.error(f"{location}: coastal land unit must use GeoPosition placement mode grounded")
        if abs(latitude - expected_lat) > 0.005 or abs(longitude - expected_lon) > 0.005:
            report.error(
                f"{location}: expected notional site at {expected_lat},{expected_lon}, "
                f"found {latitude},{longitude}"
            )
        if max_range_nm is not None and center_lat is not None and center_lon is not None:
            distance = distance_nm(center_lat, center_lon, latitude, longitude)
            if distance > max_range_nm:
                report.error(
                    f"{location}: site is {distance:.1f} NM from the mission center, "
                    f"beyond the configured {max_range_nm:.1f} NM limit"
                )

        matches = inventory.get((unit_id, reference), [])
        original = [row for row in matches if row.get("variant_provider") == "original"]
        if not original:
            report.error(f"{location}: selected coastal asset is not available from the base-game provider")
            continue
        variant_nations = {row.get("nation", "") for row in original}
        if unit_id == "wp_sam_site_sa-2":
            if "Soviet" not in variant_nations:
                report.error(f"{location}: HQ-2 proxy must retain its explicitly Soviet SA-2 variant")
        elif nation not in variant_nations:
            report.error(
                f"{location}: base-game {reference} is not indexed with Nation={nation}"
            )


def check_mission(
    mission_path: Path,
    inventory: dict[tuple[str, str], list[dict[str, str]]],
    report: Report,
) -> tuple[dict[str, dict[str, str]], str]:
    sections = parse_ini(mission_path, report)
    mission_date = read_mission_date(sections, report, mission_path)
    check_declared_sections(mission_path, sections, report)
    check_trigger_references(mission_path, sections, report)
    check_geometry(mission_path, sections, report)
    check_unit_references(mission_path, sections, mission_date, inventory, report)

    anchor_sections = [
        name for name, values in sections.items()
        if values.get("TaskForceModeAnchor", "").casefold() == "true"
    ]
    if anchor_sections != ["Taskforce1Vessel1"]:
        report.error(f"{mission_path.name}: expected only Taskforce1Vessel1 as anchor; found {anchor_sections}")

    text = mission_path.read_text(encoding="utf-8-sig")
    if STALE_ACTIVE_CONTENT.search(text):
        report.error(f"{mission_path.name}: stale or historically excluded asset remains in active mission")
    return sections, hashlib.sha256(text.encode("utf-8")).hexdigest()


def mission_signature(sections: dict[str, dict[str, str]]) -> tuple[object, ...]:
    enemy_entities = tuple(
        sorted(
            (
                section_name,
                values.get("Type", ""),
                values.get("VariantReference", ""),
                values.get("SquadronReference", ""),
                values.get("RelativePositionInNM", ""),
                values.get("GeoPosition", ""),
                values.get("Waypoints", ""),
            )
            for section_name, values in sections.items()
            if section_name.startswith("Taskforce2")
        )
    )
    center = sections.get("Environment", {})
    objectives = tuple(sorted(sections.get("Taskforce1_Objectives", {})))
    return (
        center.get("MapCenterLatitude", ""),
        center.get("MapCenterLongitude", ""),
        enemy_entities,
        objectives,
    )


def expected_date_forms(value: date) -> set[str]:
    month = value.strftime("%B").lower()
    day = str(value.day)
    year = str(value.year)
    return {
        f"{day} {month} {year}",
        f"{month} {day} {year}",
    }


def normalize_date_text(text: str) -> str:
    normalized = text.casefold()
    normalized = re.sub(r"(\d)(st|nd|rd|th)\b", r"\1", normalized)
    return re.sub(r"[,.\s]+", " ", normalized)


def contains_mission_date(text: str, expected: date) -> bool:
    normalized = normalize_date_text(text)
    return any(form in normalized for form in expected_date_forms(expected))


def check_briefing_date(
    mission_path: Path,
    sections: dict[str, dict[str, str]],
    campaign_values: dict[str, str],
    root: Path,
    report: Report,
) -> None:
    expected = read_mission_date(sections, report, mission_path)
    if expected is None:
        return
    language = sections.get("Language_en", {})
    assets_ref = language.get("MissionBriefingAssetsDirectory", "").replace("\\", "/")
    if not assets_ref or not (root / assets_ref).is_dir():
        report.error(f"{mission_path.name}: MissionBriefingAssetsDirectory does not resolve")
    briefing_ref = language.get("MissionBriefingLeftPane", "").replace("\\", "/")
    if not briefing_ref:
        report.error(f"{mission_path.name}: MissionBriefingLeftPane is missing")
        return
    briefing_path = root / briefing_ref
    if not briefing_path.is_file():
        report.error(f"{mission_path.name}: briefing XML not found at {briefing_ref}")
        return
    try:
        xml_root = ET.parse(briefing_path).getroot()
    except ET.ParseError as exc:
        report.error(f"{briefing_ref}: invalid XML: {exc}")
        return
    xml_text = " ".join(xml_root.itertext())
    if not contains_mission_date(xml_text, expected):
        report.error(f"{briefing_ref}: briefing date does not match mission date {expected}")
    normalized_xml = xml_text.casefold()
    if "map estimates" not in normalized_xml:
        report.error(f"{briefing_ref}: briefing does not identify estimated overlays as estimates")
    if "engine-enforced engagement boundaries" not in normalized_xml:
        report.error(f"{briefing_ref}: briefing does not disclaim engine-enforced engagement boundaries")
    if "no facility-defense radius implied" not in normalized_xml:
        report.error(f"{briefing_ref}: briefing must clarify facility markers have no defense radius")
    start_message = language.get("Taskforce1StartMessage", "")
    if not contains_mission_date(start_message, expected):
        report.error(f"{mission_path.name}: start message date does not match mission date {expected}")
    campaign_description = campaign_values.get("Description_en", "")
    if not contains_mission_date(campaign_description, expected):
        report.error(f"{mission_path.name}: campaign description date does not match mission date {expected}")


def check_roster(
    roster: dict[str, dict[str, str]],
    mission_entries: list[tuple[int, Path, dict[str, str]]],
    mission_sections: dict[int, dict[str, dict[str, str]]],
    report: Report,
) -> None:
    actual_surface: dict[int, set[tuple[str, str]]] = defaultdict(set)
    actual_subs: dict[int, set[tuple[str, str]]] = defaultdict(set)
    actual_land: dict[int, set[tuple[str, str]]] = defaultdict(set)
    actual_air: set[tuple[str, str]] = set()
    for number, _, _ in mission_entries:
        sections = mission_sections.get(number, {})
        for section_name, values in sections.items():
            if not section_name.startswith("Taskforce2"):
                continue
            unit_id = values.get("Type", "").strip()
            reference = values.get("VariantReference", values.get("SquadronReference", "")).strip()
            if not unit_id or not reference:
                continue
            if section_name.startswith("Taskforce2Vessel"):
                actual_surface[number].add((unit_id, reference))
            elif section_name.startswith("Taskforce2Submarine"):
                actual_subs[number].add((unit_id, reference))
            elif section_name.startswith("Taskforce2Aircraft"):
                actual_air.add((unit_id, reference))
            elif section_name.startswith("Taskforce2LandUnit"):
                actual_land[number].add((unit_id, reference))

    def declared(section_name: str) -> set[tuple[str, str]]:
        result: set[tuple[str, str]] = set()
        for unit_id, references in roster.get(section_name, {}).items():
            result.update((unit_id, item.strip()) for item in references.split(",") if item.strip())
        return result

    for number, _, _ in mission_entries:
        for group, actual in (
            (f"PLAN_Mission{number}_SurfaceGroup", actual_surface[number]),
            (f"PLAN_Mission{number}_SubmarineGroup", actual_subs[number]),
            (f"PLAN_Mission{number}_LandGroup", actual_land[number]),
        ):
            expected = declared(group)
            if expected != actual:
                report.error(
                    f"enemy_theater_roster.ini [{group}] does not match mission placements "
                    f"(roster={sorted(expected)}, mission={sorted(actual)})"
                )
    expected_air = declared("PLAN_AirGroup")
    if expected_air != actual_air:
        report.error(
            "enemy_theater_roster.ini [PLAN_AirGroup] does not match mission aircraft "
            f"(roster={sorted(expected_air)}, missions={sorted(actual_air)})"
        )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    root = args.root.resolve()
    report = Report()
    campaign_dir = root / "campaigns" / "pacific-shield"
    campaign_path = campaign_dir / "campaign.ini"
    campaign = parse_ini(campaign_path, report)
    if as_int(campaign.get("Campaign", {}).get("Difficulty"), -1) != 4:
        report.error("campaign.ini: expected campaign Difficulty=4")
    terrain = load_lowres_terrain(
        root.parent / "original" / "terrain" / "data" / "lowres.raw", report
    )
    mission_section = campaign.get("Missions", {})
    mission_count = as_int(mission_section.get("NumberOfMissions"), -1)
    mission_entries = sorted(
        ((int(match.group(1)), name, values) for name, values in campaign.items()
         if (match := MISSION_RE.match(name))),
        key=lambda item: item[0],
    )
    if mission_count != 10 or len(mission_entries) != 10:
        report.error(f"campaign.ini: expected exactly ten missions; declared {mission_count}, found {len(mission_entries)}")
    if [number for number, _, _ in mission_entries] != list(range(1, 11)):
        report.error("campaign.ini: mission sections must be Mission1 through Mission10")

    inventory = parse_inventory(root / "Unit-Inventory.csv", report)
    mission_files: list[tuple[int, Path, dict[str, str]]] = []
    for number, section_name, values in mission_entries:
        raw_path = values.get("MissionFile", "").replace("\\", "/")
        mission_path = root / raw_path
        if not mission_path.is_file():
            report.error(f"[{section_name}]: mission path does not exist: {raw_path}")
            continue
        if number == 1:
            if values.get("Parents"):
                report.error("[Mission1]: first mission must not have a parent")
        elif values.get("Parents") != str(number - 1):
            report.error(f"[{section_name}]: expected Parents={number - 1}")
        if number == 10 and values.get("TaskForceModeFinalMission", "").casefold() != "true":
            report.error("[Mission10]: final mission flag is missing")
        if number != 10 and values.get("TaskForceModeFinalMission", "").casefold() == "true":
            report.error(f"[{section_name}]: final mission flag is set before Mission10")
        mission_files.append((number, mission_path, values))

    fingerprints: dict[str, str] = {}
    signatures: dict[tuple[object, ...], str] = {}
    mission_paths: set[Path] = set()
    parsed_missions: dict[int, dict[str, dict[str, str]]] = {}
    for number, mission_path, campaign_values in mission_files:
        if mission_path in mission_paths:
            report.error(f"[Mission{number}]: duplicates another mission file path")
        mission_paths.add(mission_path)
        sections, digest = check_mission(mission_path, inventory, report)
        expected_difficulty = MISSION_DIFFICULTY_EXPECTATIONS.get(number)
        mission_difficulty = as_int(sections.get("Mission", {}).get("Difficulty"), -1)
        if mission_difficulty != expected_difficulty:
            report.error(
                f"{mission_path.name}: expected Difficulty={expected_difficulty}, "
                f"found {mission_difficulty}"
            )
        check_surface_terrain(mission_path, sections, terrain, report)
        check_coastal_defense(number, mission_path, sections, inventory, report)
        parsed_missions[number] = sections
        if digest in fingerprints:
            report.error(f"{mission_path.name}: duplicate mission content with {fingerprints[digest]}")
        fingerprints[digest] = mission_path.name
        signature = mission_signature(sections)
        if signature in signatures:
            report.error(
                f"{mission_path.name}: duplicate enemy order/geography/objectives "
                f"with {signatures[signature]}"
            )
        signatures[signature] = mission_path.name

        check_briefing_date(mission_path, sections, campaign_values, root, report)

        threat_sub = campaign_values.get("TaskForceModeThreatProfileSub", "False").split(",", 1)[0].casefold() == "true"
        has_enemy_sub = any(
            re.fullmatch(r"Taskforce2Submarine\d+", name) for name in sections
        )
        if threat_sub != has_enemy_sub:
            report.error(
                f"[Mission{number}]: submarine threat profile is {threat_sub}, "
                f"but enemy submarine sections present={has_enemy_sub}"
            )
        threat_land = campaign_values.get("TaskForceModeThreatProfileLand", "False").split(",", 1)[0].casefold() == "true"
        has_enemy_land = any(
            re.fullmatch(r"Taskforce2LandUnit\d+", name) for name in sections
        )
        if threat_land != has_enemy_land:
            report.error(
                f"[Mission{number}]: land threat profile is {threat_land}, "
                f"but enemy land sections present={has_enemy_land}"
            )

    roster_path = campaign_dir / "enemy_theater_roster.ini"
    if not roster_path.is_file():
        report.error("enemy_theater_roster.ini is missing")
    else:
        roster = parse_ini(roster_path, report)
        roster_text = roster_path.read_text(encoding="utf-8-sig")
        if STALE_ACTIVE_CONTENT.search(roster_text):
            report.error("enemy_theater_roster.ini contains an excluded or stale asset reference")
        check_roster(roster, mission_files, parsed_missions, report)

    if "complete" in (root / "_info.ini").read_text(encoding="utf-8-sig").casefold():
        report.warn("_info.ini contains the word 'complete'; verify it does not overstate acceptance")

    print(f"Pacific Shield static validation: {len(mission_files)}/10 mission paths inspected")
    print(f"Unit inventory records: {sum(len(rows) for rows in inventory.values())}")
    for warning in report.warnings:
        print(f"WARNING: {warning}")
    for error in report.errors:
        print(f"ERROR: {error}")
    if report.errors:
        print(f"FAILED: {len(report.errors)} error(s), {len(report.warnings)} warning(s)")
        return 1
    print(f"PASSED: no static errors; {len(report.warnings)} warning(s) remain for evidence/runtime review")
    return 0


if __name__ == "__main__":
    sys.exit(main())
