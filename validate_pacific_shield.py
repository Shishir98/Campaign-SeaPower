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
MIN_HOSTILE_SURFACE_CLEARANCE_NM = 45.0
MIN_HOSTILE_LAND_CLEARANCE_NM = 100.0
SUBMARINE_CLEARANCE_NM = (40.0, 60.0)
MIN_SUBMARINE_DEPLOYMENT_ZONE_NM = 1000.0
AWACS_CLEARANCE_NM = 270.0
AWACS_ESCORT_RANGE_NM = 27.0
MIN_SURFACE_WATER_DEPTH_M = 30.0
SURFACE_ROUTE_SAMPLE_NM = 0.25
AWACS_ESCORT_TYPE_ID = "plan_type_052b_2004"
SURFACE_DEPLOYMENT_BANDS_NM = {
    "forward": (45.0, 70.0),
    "main": (80.0, 110.0),
    "outer": (120.0, 175.0),
}
SURFACE_GROUP_MAX_RADIUS_NM = 15.0
SURFACE_DEPLOYMENT_GROUPS: dict[int, dict[str, tuple[str, ...]]] = {
    1: {
        "forward": ("Taskforce2Vessel1", "Taskforce2Vessel2"),
        "main": (),
        "outer": ("Taskforce2Vessel3",),
    },
    2: {
        "forward": ("Taskforce2Vessel2",),
        "main": ("Taskforce2Vessel1", "Taskforce2Vessel4"),
        "outer": ("Taskforce2Vessel3", "Taskforce2Vessel5"),
    },
    3: {
        "forward": ("Taskforce2Vessel6", "Taskforce2Vessel8"),
        "main": ("Taskforce2Vessel4", "Taskforce2Vessel5", "Taskforce2Vessel7"),
        "outer": ("Taskforce2Vessel1", "Taskforce2Vessel2", "Taskforce2Vessel3"),
    },
    4: {
        "forward": ("Taskforce2Vessel2", "Taskforce2Vessel6"),
        "main": ("Taskforce2Vessel1", "Taskforce2Vessel5"),
        "outer": ("Taskforce2Vessel3", "Taskforce2Vessel4"),
    },
    5: {
        "forward": ("Taskforce2Vessel1", "Taskforce2Vessel5"),
        "main": ("Taskforce2Vessel2", "Taskforce2Vessel4"),
        "outer": ("Taskforce2Vessel3",),
    },
    6: {
        "forward": ("Taskforce2Vessel3", "Taskforce2Vessel6"),
        "main": ("Taskforce2Vessel1", "Taskforce2Vessel5"),
        "outer": ("Taskforce2Vessel2", "Taskforce2Vessel4"),
    },
    7: {
        "forward": ("Taskforce2Vessel1", "Taskforce2Vessel6"),
        "main": ("Taskforce2Vessel3", "Taskforce2Vessel5"),
        "outer": ("Taskforce2Vessel2", "Taskforce2Vessel4"),
    },
    8: {
        "forward": ("Taskforce2Vessel3", "Taskforce2Vessel6"),
        "main": ("Taskforce2Vessel1", "Taskforce2Vessel4"),
        "outer": ("Taskforce2Vessel2", "Taskforce2Vessel5", "Taskforce2Vessel7"),
    },
    9: {
        "forward": ("Taskforce2Vessel1", "Taskforce2Vessel6"),
        "main": ("Taskforce2Vessel2", "Taskforce2Vessel3"),
        "outer": ("Taskforce2Vessel4", "Taskforce2Vessel5", "Taskforce2Vessel7"),
    },
    10: {
        "forward": ("Taskforce2Vessel1", "Taskforce2Vessel2", "Taskforce2Vessel10"),
        "main": (
            "Taskforce2Vessel3",
            "Taskforce2Vessel4",
            "Taskforce2Vessel5",
            "Taskforce2Vessel6",
        ),
        "outer": (
            "Taskforce2Vessel7",
            "Taskforce2Vessel8",
            "Taskforce2Vessel9",
            "Taskforce2Vessel11",
        ),
    },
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
            reader = csv.DictReader(stream)
            has_load_order_status = "load_order_status" in (reader.fieldnames or [])
            for row in reader:
                status = row.get("load_order_status", "").strip().casefold()
                if has_load_order_status and status not in {"base_game", "enabled"}:
                    report.warn(
                        f"{path}: ignoring {row.get('unit_id', '')} / "
                        f"{row.get('reference', '')} from "
                        f"{row.get('variant_provider', '')} "
                        f"(load_order_status={status or '<missing>'!r})"
                    )
                    continue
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
    check_estimated_map_symbols(path, sections, report)

    operating = sections.get("MapSymbol_OperatingArea", {})
    point = operating.get("GeoPoint", "").split(",")
    deployment = sections.get("Zone_Deployment", {})
    zone_point = deployment.get("GeoPoint", "").split(",")
    op_lat = as_float(point[0]) if len(point) >= 2 else None
    op_lon = as_float(point[1]) if len(point) >= 2 else None
    zone_lat = as_float(zone_point[0]) if len(zone_point) >= 2 else None
    zone_lon = as_float(zone_point[1]) if len(zone_point) >= 2 else None
    radius = as_float(operating.get("RadiusNm"))
    width = as_float(deployment.get("WidthNm"))
    height = as_float(deployment.get("HeightNm"))
    if None in (op_lat, op_lon, zone_lat, zone_lon, radius, width, height):
        report.error(f"{path.name}: invalid operating-area or deployment geometry")
    elif operating.get("Kind") != "Circle" or radius <= 0 or width <= 0 or height <= 0:
        report.error(f"{path.name}: invalid operating-area circle or deployment rectangle")
    else:
        if distance_nm(initial_lat, initial_lon, op_lat, op_lon) > 1:
            report.error(f"{path.name}: briefing map is not centered on the operating area")
        longitude_scale = 60 * math.cos(math.radians(zone_lat))
        if not -90 < zone_lat < 90 or longitude_scale <= 0:
            report.error(f"{path.name}: invalid deployment latitude")
        else:
            for east in (-width / 2, width / 2):
                for north in (-height / 2, height / 2):
                    if distance_nm(op_lat, op_lon, zone_lat + north / 60,
                                   zone_lon + east / longitude_scale) > radius:
                        report.error(f"{path.name}: operating-area symbol does not cover the deployment zone")
                        break
        waypoints = nm_positions(sections.get("Taskforce1Vessel1", {}).get("Waypoints", ""))
        if not waypoints:
            report.error(f"{path.name}: player anchor has no approach waypoint")
        else:
            east, north = waypoints[-1]
            goal_lat = map_lat + north / 60
            goal_lon = map_lon + east / (60 * math.cos(math.radians(map_lat)))
            if distance_nm(op_lat, op_lon, goal_lat, goal_lon) > radius:
                report.error(f"{path.name}: operating-area symbol does not cover the approach destination")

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
    required = {"MapSymbol_ContactArea", "MapSymbol_AWACSEscortArea"}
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
                contact_contains = ((east - center_x) / radius_x) ** 2 + ((north - center_z) / radius_z) ** 2 <= 1
                escort_symbol = sections.get("MapSymbol_AWACSEscortArea", {})
                escort_point = escort_symbol.get("GeoPoint", "").split(",")
                escort_lat = as_float(escort_point[0]) if len(escort_point) >= 2 else None
                escort_lon = as_float(escort_point[1]) if len(escort_point) >= 2 else None
                escort_radius = as_float(escort_symbol.get("RadiusNm"))
                escort_contains = (
                    escort_symbol.get("Kind") == "Circle"
                    and None not in (escort_lat, escort_lon, escort_radius)
                    and escort_radius > 0
                    and distance_nm(map_lat + north / 60, map_lon + east / longitude_scale,
                                    escort_lat, escort_lon) <= escort_radius
                )
                if values.get("Type") == AWACS_ESCORT_TYPE_ID and not escort_contains:
                    report.error(
                        f"{path.name} [{name}]: Type 052B escort start is outside its separate escort estimate"
                    )
                elif values.get("Type") != AWACS_ESCORT_TYPE_ID and not contact_contains:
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


def read_asset_sections(path: Path) -> dict[str, dict[str, str]] | None:
    sections: dict[str, dict[str, str]] = {}
    section = ""
    try:
        lines = path.read_text(encoding="utf-8-sig").splitlines()
    except (OSError, UnicodeError):
        return None
    for raw in lines:
        line = raw.strip()
        if not line or line.startswith((";", "#", "//")):
            continue
        match = re.match(r"^\[([^\]]+)\](?:\s*(?:[#;].*)?)?$", line)
        if match:
            section = match.group(1)
            sections.setdefault(section, {})
        elif section and "=" in line:
            key, value = (part.strip() for part in line.split("=", 1))
            value = re.split(r"\s*(?://|;|#)", value, maxsplit=1)[0].strip()
            sections[section][key] = value
    return sections


def ammunition_max_range_nm(path: Path, report: Report, location: str) -> float | None:
    try:
        lines = path.read_text(encoding="utf-8-sig").splitlines()
    except (OSError, UnicodeError) as exc:
        report.error(f"{location}: cannot read ammunition definition {path}: {exc}")
        return None

    ranges: list[float] = []
    for line in lines:
        match = re.match(
            r"^\s*(MaxLaunchRange|MaxRange)\s*=\s*([^/;#]+?)"
            r"(?:\s*(?://|;|#)\s*(.*))?$",
            line,
        )
        if not match:
            continue
        key, raw_value, comment = match.groups()
        value = as_float(raw_value.strip())
        if value is None or value < 0:
            report.error(f"{location}: invalid {key} in ammunition definition {path}")
            continue
        units = (comment or "").casefold()
        if re.search(r"\b(?:nm|nmi|nautical miles?)\b", units):
            ranges.append(value)
        elif re.search(r"\b(?:m|meter|meters|metre|metres)\b", units):
            ranges.append(value / 1852)
        elif re.search(r"\b(?:km|kilometer|kilometers|kilometre|kilometres)\b", units):
            ranges.append(value * 1000 / 1852)
        else:
            report.error(
                f"{location}: {key} units are not specified in ammunition definition {path}"
            )
    if not ranges:
        report.error(f"{location}: no configured maximum weapon range in {path}")
        return None
    return max(ranges)


def resolve_land_unit_weapon_range_nm(
    unit_id: str,
    reference: str,
    inventory: dict[tuple[str, str], list[dict[str, str]]],
    ammunition_dir: Path,
    report: Report,
    location: str,
) -> float | None:
    original_rows = [
        row for row in inventory.get((unit_id, reference), [])
        if row.get("variant_provider") == "original"
    ]
    source_paths: set[Path] = set()
    for row in original_rows:
        for source in re.split(r"[;|]", row.get("unit_definition_sources", "")):
            provider, separator, raw_path = source.strip().partition(":")
            source_path = Path(raw_path) if separator else None
            if provider == "original" and source_path and source_path.is_file():
                source_paths.add(source_path)
    if len(source_paths) != 1:
        report.error(
            f"{location}: cannot resolve one accessible base-game unit definition "
            f"for {unit_id} / {reference}"
        )
        return None

    unit_path = next(iter(source_paths))
    unit_sections = read_asset_sections(unit_path)
    if unit_sections is None:
        report.error(f"{location}: cannot read unit definition {unit_path}")
        return None
    systems = unit_sections.get("WeaponSystems")
    count = as_int(systems.get("NumberOfWeaponSystems") if systems else None, -1)
    if count < 0:
        if not systems and not any(
            re.fullmatch(r"WeaponSystem\d+", name) for name in unit_sections
        ):
            if unit_id == "wp_cross_slot":
                return None
        report.error(f"{location}: weapon-system count is unresolved in {unit_path}")
        return None
    defined_systems = {
        name for name in unit_sections
        if re.fullmatch(r"WeaponSystem\d+", name)
    }
    expected_systems = {f"WeaponSystem{index}" for index in range(1, count + 1)}
    if defined_systems != expected_systems:
        report.error(
            f"{location}: declared weapon-system count does not match definitions in {unit_path}"
        )
    if count == 0:
        if defined_systems:
            report.error(f"{location}: weapon systems exist despite a zero count in {unit_path}")
        return None

    ranges: list[float] = []
    for index in range(1, count + 1):
        system = unit_sections.get(f"WeaponSystem{index}")
        magazine_name = system.get("AssociatedMagazine", "") if system else ""
        magazine = unit_sections.get(magazine_name)
        ammunition = sorted(
            value for key, value in (magazine or {}).items()
            if re.fullmatch(r"Ammunition\d+", key) and value
        )
        if not magazine_name or not ammunition:
            report.error(
                f"{location}: weapon system {index} has no resolvable magazine ammunition "
                f"in {unit_path}"
            )
            continue
        for ammo_id in ammunition:
            ammo_path = ammunition_dir / f"{ammo_id}.ini"
            ammo_range = ammunition_max_range_nm(
                ammo_path, report, f"{location} ({ammo_id})"
            )
            if ammo_range is not None:
                ranges.append(ammo_range)
    return max(ranges) if ranges else None


def minimum_distance_to_deployment_zone_nm(
    zone_latitude: float,
    zone_longitude: float,
    width: float,
    height: float,
    target_latitude: float,
    target_longitude: float,
) -> float | None:
    longitude_scale = 60 * math.cos(math.radians(zone_latitude))
    if longitude_scale <= 0:
        return None
    target_east = (target_longitude - zone_longitude) * longitude_scale
    target_north = (target_latitude - zone_latitude) * 60
    nearest_east = max(-width / 2, min(width / 2, target_east))
    nearest_north = max(-height / 2, min(height / 2, target_north))
    nearest_latitude = zone_latitude + nearest_north / 60
    nearest_longitude = zone_longitude + nearest_east / longitude_scale
    return distance_nm(
        target_latitude, target_longitude, nearest_latitude, nearest_longitude
    )


def check_deployment_assignment(
    mission_path: Path,
    sections: dict[str, dict[str, str]],
    campaign_values: dict[str, str],
    report: Report,
) -> None:
    zone_name = "Zone_Deployment"
    anchor_name = "Taskforce1Vessel1"
    if campaign_values.get("TaskForceModeDeploymentZoneRestrictions", "").casefold() != "false":
        report.error(f"{mission_path.name}: deployment zone restrictions must remain disabled")
    zone = sections.get(zone_name, {})
    if zone_name not in sections.get("Zones", {}).values():
        report.error(f"{mission_path.name}: deployment zone is not registered")
    if zone.get("Type") != "Deployment" or zone.get("Shape") != "Rectangle":
        report.error(f"{mission_path.name}: expected a rectangular deployment zone")
    if "Vessel" not in zone.get("AllowedUnitTypes", "").split(","):
        report.error(f"{mission_path.name}: deployment zone does not allow vessels")
    env = sections.get("Environment", {})
    map_lat = as_float(env.get("MapCenterLatitude"))
    map_lon = as_float(env.get("MapCenterLongitude"))
    point = zone.get("GeoPoint", "").split(",")
    zone_lat = as_float(point[0]) if len(point) >= 2 else None
    zone_lon = as_float(point[1]) if len(point) >= 2 else None
    width = as_float(zone.get("WidthNm"))
    height = as_float(zone.get("HeightNm"))
    positions = nm_positions(sections.get(anchor_name, {}).get("RelativePositionInNM", ""))
    if None in (map_lat, map_lon, zone_lat, zone_lon, width, height) or not positions:
        report.error(f"{mission_path.name}: cannot locate the player anchor in its deployment zone")
        return
    longitude_scale = 60 * math.cos(math.radians(map_lat))
    if longitude_scale <= 0 or width <= 0 or height <= 0:
        report.error(f"{mission_path.name}: invalid deployment assignment geometry")
        return
    if width < 32 or height < 32:
        report.error(f"{mission_path.name}: recommended deployment zone must be at least 32 NM per side")
    east, north = positions[0]
    anchor_lat = map_lat + north / 60
    anchor_lon = map_lon + east / longitude_scale
    zone_scale = 60 * math.cos(math.radians(zone_lat))
    if (abs((anchor_lon - zone_lon) * zone_scale) > width / 2
            or abs((anchor_lat - zone_lat) * 60) > height / 2):
        report.error(f"{mission_path.name}: player anchor is outside its deployment zone")


def check_submarine_deployment_zone(
    mission_path: Path,
    sections: dict[str, dict[str, str]],
    report: Report,
) -> None:
    zone_name = "Zone_SubmarineDeployment"
    zone = sections.get(zone_name, {})
    if zone_name not in sections.get("Zones", {}).values():
        report.error(f"{mission_path.name}: submarine deployment zone is not registered")
    if zone.get("Type") != "Deployment" or zone.get("Shape") != "Rectangle":
        report.error(f"{mission_path.name}: expected a rectangular submarine deployment zone")
    allowed_types = {value.strip() for value in zone.get("AllowedUnitTypes", "").split(",")}
    if "Submarine" not in allowed_types or "Vessel" in allowed_types:
        report.error(
            f"{mission_path.name}: submarine deployment zone must allow submarines only"
        )
    surface_zone_types = {
        value.strip()
        for value in sections.get("Zone_Deployment", {}).get("AllowedUnitTypes", "").split(",")
    }
    if "Vessel" not in surface_zone_types or "Submarine" in surface_zone_types:
        report.error(
            f"{mission_path.name}: surface deployment zone must allow vessels without submarines"
        )

    environment = sections.get("Environment", {})
    map_lat = as_float(environment.get("MapCenterLatitude"))
    map_lon = as_float(environment.get("MapCenterLongitude"))
    point = zone.get("GeoPoint", "").split(",")
    zone_lat = as_float(point[0]) if len(point) >= 2 else None
    zone_lon = as_float(point[1]) if len(point) >= 2 else None
    width = as_float(zone.get("WidthNm"))
    height = as_float(zone.get("HeightNm"))
    if None in (map_lat, map_lon, zone_lat, zone_lon, width, height):
        report.error(f"{mission_path.name}: invalid submarine deployment geometry")
        return
    if width < MIN_SUBMARINE_DEPLOYMENT_ZONE_NM or height < MIN_SUBMARINE_DEPLOYMENT_ZONE_NM:
        report.error(
            f"{mission_path.name}: submarine deployment zone must be at least "
            f"{MIN_SUBMARINE_DEPLOYMENT_ZONE_NM:.0f} NM per side"
        )
    if distance_nm(map_lat, map_lon, zone_lat, zone_lon) > 0.1:
        report.error(f"{mission_path.name}: submarine deployment zone must be centered on the map")


def required_destroyed_targets_in_victory_chain(
    sections: dict[str, dict[str, str]],
) -> set[str]:
    victory_triggers = {
        name for name, values in sections.items()
        if TRIGGER_RE.match(name)
        and values.get("Action_Victory", "").casefold() == "taskforce1"
    }
    def visit(trigger_name: str, visited: set[str]) -> set[str]:
        if trigger_name in visited:
            return set()
        visited.add(trigger_name)
        values = sections.get(trigger_name, {})
        completion_expression = values.get("ConditionsCompleted", "")
        if re.search(r"\bOR\b|\bNOT\s*\(", completion_expression, re.IGNORECASE):
            return set()
        required: set[str] = set()
        active_conditions = re.findall(
            r"(?:(\bNOT)\s+)?<(Condition\d+)>", completion_expression, re.IGNORECASE
        )
        for negation, condition_name in active_conditions:
            if negation:
                continue
            prefix = f"Condition_{condition_name}_"
            condition_type = values.get(f"{prefix}Type", "")
            if condition_type == "TriggerCompleted":
                linked = [
                    name.strip() for name in values.get(f"{prefix}Triggers", "").split(",")
                    if name.strip()
                ]
                if len(linked) == 1:
                    required.update(visit(linked[0], visited))
            elif condition_type == "UnitDestroyed":
                targets = [
                    target.strip()
                    for target in values.get(f"{prefix}Units", "").split(",")
                    if target.strip()
                ]
                raw_minimum = values.get(f"{prefix}MinimumUnits")
                minimum = as_int(raw_minimum, -1)
                if (
                    targets
                    and len(set(targets)) == len(targets)
                    and raw_minimum is not None
                    and minimum == len(targets)
                ):
                    required.update(targets)
        return required

    required_per_victory = [
        visit(trigger_name, set()) for trigger_name in sorted(victory_triggers)
    ]
    return set.intersection(*required_per_victory) if required_per_victory else set()


def check_deployment_clearance(
    mission_path: Path,
    sections: dict[str, dict[str, str]],
    inventory: dict[tuple[str, str], list[dict[str, str]]],
    root: Path,
    report: Report,
) -> None:
    environment = sections.get("Environment", {})
    map_lat = as_float(environment.get("MapCenterLatitude"))
    map_lon = as_float(environment.get("MapCenterLongitude"))
    zone = sections.get("Zone_Deployment", {})
    point = zone.get("GeoPoint", "").split(",")
    zone_lat = as_float(point[0]) if len(point) >= 2 else None
    zone_lon = as_float(point[1]) if len(point) >= 2 else None
    width = as_float(zone.get("WidthNm"))
    height = as_float(zone.get("HeightNm"))
    if (
        None in (map_lat, map_lon, zone_lat, zone_lon, width, height)
        or width <= 0
        or height <= 0
        or not (-90 <= zone_lat <= 90 and -180 <= zone_lon <= 180)
    ):
        report.error(f"{mission_path.name}: cannot validate hostile clearance from invalid deployment geometry")
        return
    if 60 * math.cos(math.radians(zone_lat)) <= 0:
        report.error(f"{mission_path.name}: invalid deployment latitude for hostile-clearance validation")
        return

    map_longitude_scale = 60 * math.cos(math.radians(map_lat))
    if map_longitude_scale <= 0:
        report.error(f"{mission_path.name}: invalid map latitude for hostile-clearance validation")
        return
    coastal_types = {
        unit_id
        for expected_units in COASTAL_DEFENSE_EXPECTATIONS.values()
        for unit_id, *_ in expected_units
    }
    coastal_ranges: dict[tuple[str, str], float | None] = {}

    def check_target(target_name: str, latitude: float, longitude: float) -> float:
        clearance = minimum_distance_to_deployment_zone_nm(
            zone_lat, zone_lon, width, height, latitude, longitude
        )
        if clearance is None:
            report.error(f"{mission_path.name}: cannot calculate clearance for [{target_name}]")
            return 0
        if target_name.startswith("Taskforce2Submarine"):
            if not SUBMARINE_CLEARANCE_NM[0] <= clearance <= SUBMARINE_CLEARANCE_NM[1]:
                report.error(
                    f"{mission_path.name}: initial submarine [{target_name}] clearance "
                    f"is {clearance:.1f} NM; requires {SUBMARINE_CLEARANCE_NM[0]:.1f}"
                    f"-{SUBMARINE_CLEARANCE_NM[1]:.1f} NM"
                )
        elif re.fullmatch(r"Taskforce2Vessel\d+", target_name):
            if clearance < MIN_HOSTILE_SURFACE_CLEARANCE_NM:
                report.error(
                    f"{mission_path.name}: deployment zone has only {clearance:.1f} NM "
                    f"minimum clearance from initial hostile surface ship [{target_name}]; "
                    f"requires at least {MIN_HOSTILE_SURFACE_CLEARANCE_NM:.1f} NM"
                )
        elif clearance < MIN_HOSTILE_LAND_CLEARANCE_NM:
            report.error(
                f"{mission_path.name}: deployment zone has only {clearance:.1f} NM "
                f"minimum clearance from initial hostile unit [{target_name}]; "
                f"requires at least {MIN_HOSTILE_LAND_CLEARANCE_NM:.1f} NM"
            )
        return clearance

    for section_name, values in sections.items():
        if re.fullmatch(r"Taskforce2(?:Vessel|Submarine)\d+", section_name):
            positions = nm_positions(values.get("RelativePositionInNM", ""))
            if not positions:
                report.error(
                    f"{mission_path.name} [{section_name}]: missing or invalid initial "
                    "RelativePositionInNM for deployment-clearance validation"
                )
                continue
            east, north = positions[0]
            latitude = map_lat + north / 60
            longitude = map_lon + east / map_longitude_scale
            check_target(section_name, latitude, longitude)
        elif re.fullmatch(r"Taskforce2LandUnit\d+", section_name):
            position = values.get("GeoPosition", "").split(",")
            latitude = as_float(position[0]) if len(position) >= 2 else None
            longitude = as_float(position[1]) if len(position) >= 2 else None
            if latitude is None or longitude is None:
                report.error(
                    f"{mission_path.name} [{section_name}]: missing or invalid initial "
                    "GeoPosition for deployment-clearance validation"
                )
                continue
            clearance = check_target(section_name, latitude, longitude)
            unit_id = values.get("Type", "")
            if unit_id not in coastal_types:
                continue
            reference = values.get("VariantReference", "")
            cache_key = (unit_id, reference)
            if cache_key not in coastal_ranges:
                coastal_ranges[cache_key] = resolve_land_unit_weapon_range_nm(
                    unit_id,
                    reference,
                    inventory,
                    root.parent / "original" / "ammunition",
                    report,
                    f"{mission_path.name} [{section_name}]",
                )
            max_range = coastal_ranges[cache_key]
            if max_range is not None and clearance <= max_range:
                report.error(
                    f"{mission_path.name} [{section_name}]: deployment zone is not "
                    f"verifiably beyond its configured {max_range:.1f} NM maximum weapon range "
                    f"(nearest-edge clearance lower bound {clearance:.1f} NM)"
                )


def check_surface_deployment_bands(
    mission_path: Path,
    sections: dict[str, dict[str, str]],
    report: Report,
) -> None:
    match = re.match(r"^(\d{2}) ", mission_path.stem)
    if not match:
        report.error(f"{mission_path.name}: cannot determine mission number for surface groups")
        return
    mission_number = int(match.group(1))
    groups = SURFACE_DEPLOYMENT_GROUPS.get(mission_number)
    if groups is None:
        report.error(f"{mission_path.name}: no surface group assignment is defined")
        return

    environment = sections.get("Environment", {})
    map_lat = as_float(environment.get("MapCenterLatitude"))
    map_lon = as_float(environment.get("MapCenterLongitude"))
    zone = sections.get("Zone_Deployment", {})
    point = zone.get("GeoPoint", "").split(",")
    zone_lat = as_float(point[0]) if len(point) >= 2 else None
    zone_lon = as_float(point[1]) if len(point) >= 2 else None
    width = as_float(zone.get("WidthNm"))
    height = as_float(zone.get("HeightNm"))
    if (
        None in (map_lat, map_lon, zone_lat, zone_lon, width, height)
        or width <= 0
        or height <= 0
    ):
        report.error(f"{mission_path.name}: cannot validate surface deployment bands from invalid geometry")
        return
    longitude_scale = 60 * math.cos(math.radians(map_lat))
    if longitude_scale <= 0:
        report.error(f"{mission_path.name}: invalid map latitude for surface deployment bands")
        return

    all_vessels = {
        name: values
        for name, values in sections.items()
        if re.fullmatch(r"Taskforce2Vessel\d+", name)
    }
    escorts = {
        name for name, values in all_vessels.items()
        if values.get("Type") == AWACS_ESCORT_TYPE_ID
    }
    if len(escorts) != 1:
        report.error(
            f"{mission_path.name}: expected exactly one designated Type 052B AWACS escort, "
            f"found {len(escorts)}"
        )

    assigned_names = [name for names in groups.values() for name in names]
    if len(assigned_names) != len(set(assigned_names)):
        report.error(f"{mission_path.name}: a hostile surface ship is assigned to multiple bands")
    expected_names = set(assigned_names)
    actual_names = set(all_vessels) - escorts
    if expected_names != actual_names:
        report.error(
            f"{mission_path.name}: surface group assignments do not cover the non-escort ships "
            f"(unassigned={sorted(actual_names - expected_names)}, "
            f"missing={sorted(expected_names - actual_names)})"
        )

    if mission_number > 1 and not groups.get("main"):
        report.error(f"{mission_path.name}: the main surface group is required from Mission 2 onward")

    band_clearances: dict[str, list[float]] = {name: [] for name in SURFACE_DEPLOYMENT_BANDS_NM}
    for group_name, section_names in groups.items():
        group_positions: list[tuple[float, float]] = []
        for section_name in section_names:
            vessel = all_vessels.get(section_name)
            if vessel is None:
                continue
            positions = nm_positions(vessel.get("RelativePositionInNM", ""))
            if not positions:
                report.error(
                    f"{mission_path.name} [{section_name}]: missing initial position for surface band validation"
                )
                continue
            east, north = positions[0]
            latitude = map_lat + north / 60
            longitude = map_lon + east / longitude_scale
            clearance = minimum_distance_to_deployment_zone_nm(
                zone_lat, zone_lon, width, height, latitude, longitude
            )
            if clearance is None:
                report.error(f"{mission_path.name} [{section_name}]: cannot calculate surface clearance")
                continue
            lower, upper = SURFACE_DEPLOYMENT_BANDS_NM[group_name]
            band_clearances[group_name].append(clearance)
            if not lower <= clearance <= upper:
                report.error(
                    f"{mission_path.name} [{section_name}]: {group_name} group clearance is "
                    f"{clearance:.1f} NM; target band is {lower:.1f}-{upper:.1f} NM"
                )
            group_positions.append((east, north))

        if len(group_positions) > 1:
            center_east = sum(point[0] for point in group_positions) / len(group_positions)
            center_north = sum(point[1] for point in group_positions) / len(group_positions)
            radius = max(
                math.dist(position, (center_east, center_north))
                for position in group_positions
            )
            if radius > SURFACE_GROUP_MAX_RADIUS_NM:
                report.error(
                    f"{mission_path.name}: {group_name} group is spread {radius:.1f} NM "
                    f"from its center; maximum is {SURFACE_GROUP_MAX_RADIUS_NM:.1f} NM"
                )

    forward = band_clearances["forward"]
    outer = band_clearances["outer"]
    if forward and outer:
        separation = min(outer) - max(forward)
        if separation < 50.0:
            report.error(
                f"{mission_path.name}: forward and outer surface groups are only "
                f"{separation:.1f} NM apart; requires at least 50.0 NM"
            )


def check_soviet_required_kills(
    mission_number: int,
    mission_path: Path,
    sections: dict[str, dict[str, str]],
    inventory: dict[tuple[str, str], list[dict[str, str]]],
    report: Report,
) -> None:
    if not 3 <= mission_number <= 10:
        return
    soviet_ships = {
        name: values
        for name, values in sections.items()
        if re.fullmatch(r"Taskforce2Vessel\d+", name)
        and values.get("Nation", "").casefold() == "soviet"
    }
    if not 2 <= len(soviet_ships) <= 3:
        report.error(
            f"{mission_path.name}: expected 2-3 Soviet-aligned hostile ships, "
            f"found {len(soviet_ships)}"
        )
    for section_name, values in soviet_ships.items():
        unit_id = values.get("Type", "")
        reference = values.get("VariantReference", "")
        matches = inventory.get((unit_id, reference), [])
        eligible = [
            row for row in matches
            if row.get("nation", "").casefold() == "soviet"
            and row.get("date_screen") == "2005 in stated range"
            and Path(row.get("variant_file", "")).is_file()
            and any(
                Path(source_path).is_file()
                for source in re.split(r"[;|]", row.get("unit_definition_sources", ""))
                for provider, separator, source_path in [source.strip().partition(":")]
                if separator and provider
            )
        ]
        if not eligible:
            report.error(
                f"{mission_path.name} [{section_name}]: {unit_id} / {reference} "
                "is not indexed as a Soviet variant available in 2005"
            )

    required_targets = required_destroyed_targets_in_victory_chain(sections)
    for section_name in sorted(soviet_ships):
        if section_name not in required_targets:
            report.error(
                f"{mission_path.name} [{section_name}]: Soviet hostile ship is not "
                "guaranteed as a required UnitDestroyed target in the player victory chain"
            )


def check_late_defensive_ecm(
    mission_number: int,
    mission_path: Path,
    sections: dict[str, dict[str, str]],
    root: Path,
    report: Report,
) -> None:
    if mission_number not in (9, 10):
        return
    equipped = any(
        re.fullmatch(r"Taskforce2Vessel\d+", name)
        and values.get("Type") == "wp_em_sovremenny"
        and values.get("Nation") == "Soviet"
        and values.get("Disabled", "").casefold() != "true"
        for name, values in sections.items()
    )
    if not equipped:
        report.error(f"{mission_path.name}: no active Soviet ECM-equipped Sovremenny")
        return
    original = root.parent / "original"
    vessel = read_asset_sections(original / "vessels" / "wp_em_sovremenny.ini")
    sensors = read_asset_sections(original / "systems" / "sensors.ini")
    if vessel is None or sensors is None:
        report.error(f"{mission_path.name}: cannot read Sovremenny ECM asset definitions")
        return
    installed = any(
        re.fullmatch(r"SensorSystem\d+", name)
        and values.get("Type") == "ECM"
        and values.get("SystemName") == "Start_ECM"
        for name, values in vessel.items()
    )
    jammer = sensors.get("Start_ECM", {})
    if not installed or jammer.get("Kind") != "ECM" or jammer.get("Type") not in {"Defensive", "Universal"}:
        report.error(f"{mission_path.name}: Sovremenny defensive ECM is not resolved in installed assets")


def check_air_operations(
    mission_path: Path,
    sections: dict[str, dict[str, str]],
    terrain: bytes | None,
    report: Report,
) -> None:
    env = sections.get("Environment", {})
    map_lat = as_float(env.get("MapCenterLatitude"))
    map_lon = as_float(env.get("MapCenterLongitude"))
    zone = sections.get("Zone_Deployment", {})
    zone_point = zone.get("GeoPoint", "").split(",")
    zone_lat = as_float(zone_point[0]) if len(zone_point) >= 2 else None
    zone_lon = as_float(zone_point[1]) if len(zone_point) >= 2 else None
    width, height = as_float(zone.get("WidthNm")), as_float(zone.get("HeightNm"))
    anchor = nm_positions(sections.get("Taskforce1Vessel1", {}).get("RelativePositionInNM", ""))
    if None in (map_lat, map_lon, zone_lat, zone_lon, width, height) or not anchor:
        report.error(f"{mission_path.name}: cannot validate air operations geometry")
        return
    longitude_scale = 60 * math.cos(math.radians(map_lat))
    if longitude_scale <= 0 or width <= 0 or height <= 0:
        report.error(f"{mission_path.name}: invalid air operations geometry")
        return

    awacs = [values for name, values in sections.items()
             if re.fullmatch(r"Taskforce2Aircraft\d+", name)
             and values.get("Type") == "plaaf_kj100a"]
    escorts = [values for name, values in sections.items()
               if re.fullmatch(r"Taskforce2Vessel\d+", name)
               and values.get("Type") == "plan_type_052b_2004"]
    if len(awacs) != 1 or len(escorts) != 1:
        report.error(f"{mission_path.name}: expected one AWACS and one Type 052B escort")
    else:
        flight = awacs[0]
        escort = escorts[0]
        patrol = nm_positions(flight.get("RelativePositionInNM", ""))
        patrol += nm_positions(flight.get("Waypoints", ""))
        ship = nm_positions(escort.get("RelativePositionInNM", ""))
        escort_patrol = nm_positions(escort.get("Waypoints", ""))
        escort_track = ship + escort_patrol
        altitude_fields = [entry.split(",")[1] for entry in
                           (flight.get("RelativePositionInNM", "") + "|" +
                            flight.get("Waypoints", "")).split("|")
                           if len(entry.split(",")) >= 3]
        patrol_altitudes = [as_float(value) for value in altitude_fields]
        if (len(patrol) < 3 or not ship or not flight.get("Waypoints", "").endswith("|Loop")
                or len(patrol_altitudes) != len(patrol)
                or any(altitude is None or not 16 <= altitude <= 82000 for altitude in patrol_altitudes)
                or escort.get("RadarsActive") != "True"
                or escort.get("WeaponStatus") != "Free"
                or len(escort_patrol) < 4
                or not escort.get("Waypoints", "").endswith("|Loop")
                or as_float(escort.get("Telegraph", "")) is None
                or as_float(escort.get("Telegraph", "")) <= 0):
            report.error(f"{mission_path.name}: invalid AWACS patrol or moving escort")
        else:
            for start, end in zip(patrol, patrol[1:]):
                samples = max(1, math.ceil(math.dist(start, end)))
                for step in range(samples + 1):
                    fraction = step / samples
                    east = start[0] + (end[0] - start[0]) * fraction
                    north = start[1] + (end[1] - start[1]) * fraction
                    clearance = minimum_distance_to_deployment_zone_nm(
                        zone_lat, zone_lon, width, height,
                        map_lat + north / 60, map_lon + east / longitude_scale,
                    )
                    if clearance is None or clearance < AWACS_CLEARANCE_NM:
                        report.error(f"{mission_path.name}: AWACS patrol violates {AWACS_CLEARANCE_NM:g} NM standoff")
                        break
                    if min(math.dist((east, north), escort_point)
                           for escort_point in escort_track) > AWACS_ESCORT_RANGE_NM:
                        report.error(f"{mission_path.name}: AWACS patrol exceeds escort SAM range")
                        break

    waves = [(values.get("Condition_Condition1_Time", ""), values.get("Action_Units", ""))
             for name, values in sections.items()
             if TRIGGER_RE.match(name)
             and values.get("Condition_Condition1_Type") == "Time"
             and values.get("Action_SetEnabledStatus") == "True"]
    times = [as_int(time, -1) for time, _ in waves]
    bearings: list[float] = []
    altitudes: set[float] = set()
    if len(waves) < 3 or len(set(times)) != len(times) or any(time < 0 for time in times):
        report.error(f"{mission_path.name}: staged aircraft waves lack distinct activation times")
    for _, names in waves:
        first_bearing = None
        for name in names.split(","):
            unit = sections.get(name.strip(), {})
            start = nm_positions(unit.get("RelativePositionInNM", ""))
            route = nm_positions(unit.get("Waypoints", ""))
            fields = unit.get("RelativePositionInNM", "").split(",")
            altitude = as_float(fields[1]) if len(fields) >= 3 else None
            if not start or not route or altitude is None:
                report.error(f"{mission_path.name} [{name}]: invalid air-wave position, altitude or route")
                continue
            altitudes.add(altitude)
            if first_bearing is None:
                first_bearing = math.degrees(math.atan2(start[0][0] - anchor[0][0],
                                                        start[0][1] - anchor[0][1])) % 360
            if math.dist(route[0], anchor[0]) >= math.dist(start[0], anchor[0]):
                report.error(f"{mission_path.name} [{name}]: air-wave route does not approach the player")
            if terrain is not None:
                samples = max(1, math.ceil(math.dist(start[0], route[0]) / 2))
                for step in range(samples + 1):
                    fraction = step / samples
                    east = start[0][0] + (route[0][0] - start[0][0]) * fraction
                    north = start[0][1] + (route[0][1] - start[0][1]) * fraction
                    elevation = lowres_elevation(terrain, map_lat + north / 60, map_lon + east / longitude_scale)
                    if elevation is None or altitude < elevation * 3.28084 + 1000:
                        report.error(f"{mission_path.name} [{name}]: air-wave route lacks terrain clearance")
                        break
        if first_bearing is not None:
            bearings.append(first_bearing)
    if (len(altitudes) < 3 or len(bearings) < 3
            or not any(all(abs((a - b + 180) % 360 - 180) >= 30
                           for a, b in ((bearings[i], bearings[j]), (bearings[i], bearings[k]),
                                        (bearings[j], bearings[k])))
                       for i in range(len(bearings)) for j in range(i + 1, len(bearings))
                       for k in range(j + 1, len(bearings)))):
        report.error(f"{mission_path.name}: air waves require three separated bearings and altitudes")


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
        if re.fullmatch(r"Taskforce2Submarine\d+", section_name):
            positions = nm_positions(values.get("RelativePositionInNM", ""))
            positions += nm_positions(values.get("Waypoints", ""))
            if len(positions) < 2:
                report.error(f"{mission_path.name} [{section_name}]: missing submarine start or route")
                continue
            for start, end in zip(positions, positions[1:]):
                samples = max(1, math.ceil(math.dist(start, end) * 2))
                for step in range(samples + 1):
                    fraction = step / samples
                    east = start[0] + (end[0] - start[0]) * fraction
                    north = start[1] + (end[1] - start[1]) * fraction
                    elevation = lowres_elevation(
                        terrain, center_lat + north / 60, center_lon + east / longitude_scale
                    )
                    if elevation is None or elevation > -20:
                        report.error(
                            f"{mission_path.name} [{section_name}]: submarine route samples "
                            f"outside terrain or water shallower than 20 m ({elevation})"
                        )
                        break
        elif re.fullmatch(r"(?:Taskforce[12]|Neutral)Vessel\d+", section_name):
            hostile = section_name.startswith("Taskforce2Vessel")
            if hostile:
                waypoints = nm_positions(values.get("Waypoints", ""))
                telegraph = as_float(values.get("Telegraph", ""))
                if not waypoints:
                    report.error(
                        f"{mission_path.name} [{section_name}]: hostile ship must have a movement route"
                    )
                if telegraph is None or telegraph <= 0:
                    report.error(
                        f"{mission_path.name} [{section_name}]: hostile ship must have a positive Telegraph"
                    )

            route_positions: list[tuple[float, float]] = []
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
                if field == "RelativePositionInNM":
                    route_positions.extend(positions[:1])
                else:
                    route_positions.extend(positions)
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
                    elif elevation > -MIN_SURFACE_WATER_DEPTH_M:
                        report.error(
                            f"{location}: water is shallower than "
                            f"{MIN_SURFACE_WATER_DEPTH_M:g} m ({elevation} m)"
                        )

            for index, (start, end) in enumerate(zip(route_positions, route_positions[1:]), start=1):
                samples = max(1, math.ceil(math.dist(start, end) / SURFACE_ROUTE_SAMPLE_NM))
                for step in range(samples + 1):
                    fraction = step / samples
                    east = start[0] + (end[0] - start[0]) * fraction
                    north = start[1] + (end[1] - start[1]) * fraction
                    elevation = lowres_elevation(
                        terrain, center_lat + north / 60, center_lon + east / longitude_scale
                    )
                    if elevation is None or elevation > -MIN_SURFACE_WATER_DEPTH_M:
                        report.error(
                            f"{mission_path.name} [{section_name}]: route leg {index} "
                            f"has less than {MIN_SURFACE_WATER_DEPTH_M:g} m water clearance "
                            f"({elevation} m)"
                        )
                        break
            if values.get("Waypoints", "").strip().endswith("|Loop") and len(route_positions) > 1:
                first, last = route_positions[1], route_positions[-1]
                samples = max(1, math.ceil(math.dist(last, first) / SURFACE_ROUTE_SAMPLE_NM))
                for step in range(samples + 1):
                    fraction = step / samples
                    east = last[0] + (first[0] - last[0]) * fraction
                    north = last[1] + (first[1] - last[1]) * fraction
                    elevation = lowres_elevation(
                        terrain, center_lat + north / 60, center_lon + east / longitude_scale
                    )
                    if elevation is None or elevation > -MIN_SURFACE_WATER_DEPTH_M:
                        report.error(
                            f"{mission_path.name} [{section_name}]: patrol loop has less than "
                            f"{MIN_SURFACE_WATER_DEPTH_M:g} m water clearance ({elevation} m)"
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

    expected_aircraft_counts = {
        1: {"pla_j-7c": 4, "plaaf_kj100a": 1},
        2: {"pla_j-7c": 6, "plaaf_kj100a": 1},
        3: {"pla_j-7c": 4, "pla_h-6d": 2, "plaaf_kj100a": 1},
        4: {"pla_j-7c": 6, "pla_h-6d": 2, "plaaf_kj100a": 1},
        5: {"pla_j-7c": 4, "plaaf_kj100a": 1},
        6: {"pla_j-7c": 4, "pla_h-6d": 2, "plaaf_kj100a": 1},
        7: {"pla_j-7c": 6, "pla_h-6d": 2, "plaaf_kj100a": 1},
        8: {"pla_j-7c": 4, "pla_h-6d": 2, "plaaf_j-10a": 2, "plaaf_kj100a": 1},
        9: {"pla_j-7c": 6, "pla_h-6d": 2, "plaaf_j-10a": 2, "plaaf_kj100a": 1},
        10: {"pla_j-7c": 8, "pla_h-6d": 4, "plaaf_j-10a": 4, "plaaf_kj100a": 1},
    }
    for number, _, _ in mission_entries:
        sections = mission_sections.get(number, {})
        actual_counts: dict[str, int] = {}
        for name, values in sections.items():
            if re.fullmatch(r"Taskforce2Aircraft\d+", name):
                unit_id = values.get("Type", "").strip()
                actual_counts[unit_id] = actual_counts.get(unit_id, 0) + 1
        if actual_counts != expected_aircraft_counts.get(number, {}):
            report.error(
                f"mission {number}: enemy aircraft composition does not match the authored plan "
                f"(expected={expected_aircraft_counts.get(number, {})}, actual={actual_counts})"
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
        check_air_operations(mission_path, sections, terrain, report)
        check_late_defensive_ecm(number, mission_path, sections, root, report)
        check_coastal_defense(number, mission_path, sections, inventory, report)
        check_deployment_assignment(mission_path, sections, campaign_values, report)
        check_submarine_deployment_zone(mission_path, sections, report)
        check_deployment_clearance(mission_path, sections, inventory, root, report)
        check_surface_deployment_bands(mission_path, sections, report)
        check_soviet_required_kills(
            number, mission_path, sections, inventory, report
        )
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
