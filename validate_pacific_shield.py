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
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path


ENTITY_RE = re.compile(
    r"^(?P<side>Taskforce[12]|Neutral)"
    r"(?P<kind>Vessel|Submarine|Aircraft|Helicopter|LandUnit|Biologic)"
    r"(?P<number>\d+)$"
)
TRIGGER_RE = re.compile(r"^Trigger\d+$")
SECTION_RE = re.compile(r"^\[([^\]]+)\]\s*$")
MISSION_RE = re.compile(r"^Mission(\d+)$")
STALE_ACTIVE_CONTENT = re.compile(
    r"plan_956em_2005|plan_type_052c|"
    r"kpn_ms_armed_poltava|SquadronReference=Squadron3|"
    r"pla_yj-62_tel|pla_hy-3_launcher|"
    r"pla_hy-2_launcher|pla_aaa_type65",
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
        ("wp_sa-8_launcher", "Variant1", "China", 24.585, 118.615, None),
    ),
    3: (
        ("wp_cross_slot", "Variant1", "China", 30.025, 122.325, 80 * 0.5399568),
        ("wp_asc_rubezh", "Variant1", "China", 30.025, 122.275, 50.0),
        ("wp_sa-8_launcher", "Variant1", "China", 29.975, 122.275, None),
    ),
    4: (
        ("wp_cross_slot", "Variant1", "China", 36.067, 120.383, 80 * 0.5399568),
        ("wp_asc_rubezh", "Variant1", "China", 36.075, 120.425, 50.0),
        ("wp_sam_site_sa-2", "Variant1", "China", 36.125, 120.525, 27.0),
        ("wp_sa-8_launcher", "Variant1", "China", 36.125, 120.425, None),
    ),
    5: (
        ("wp_cross_slot", "Variant1", "China", 30.025, 122.175, 80 * 0.5399568),
        ("wp_asc_rubezh", "Variant1", "China", 30.055, 122.235, 50.0),
        ("wp_sam_site_sa-2", "Variant1", "China", 30.015, 122.205, 27.0),
        ("wp_sa-8_launcher", "Variant1", "China", 30.035, 122.205, None),
    ),
    6: (
        ("wp_cross_slot", "Variant1", "China", 20.025, 110.225, 80 * 0.5399568),
        ("wp_asc_rubezh", "Variant1", "China", 19.975, 110.275, 50.0),
        ("wp_sam_site_sa-2", "Variant1", "China", 19.975, 110.425, 27.0),
        ("wp_sa-8_launcher", "Variant1", "China", 20.010, 110.240, None),
    ),
    7: (
        ("wp_cross_slot", "Variant1", "China", 36.067, 120.383, 80 * 0.5399568),
        ("wp_asc_rubezh", "Variant1", "China", 36.075, 120.425, 50.0),
        ("wp_asc_rubezh", "Variant1", "China", 36.125, 120.475, 50.0),
        ("wp_sam_site_sa-2", "Variant1", "China", 36.125, 120.525, 27.0),
        ("wp_sa-8_launcher", "Variant1", "China", 36.125, 120.425, None),
    ),
    9: (
        ("wp_cross_slot", "Variant1", "China", 26.050, 119.420, 80 * 0.5399568),
        ("wp_asc_rubezh", "Variant1", "China", 26.080, 119.450, 50.0),
        ("wp_asc_rubezh", "Variant1", "China", 26.125, 119.525, 50.0),
        ("wp_sam_site_sa-2", "Variant1", "China", 26.000, 119.550, 27.0),
        ("wp_sa-8_launcher", "Variant1", "China", 26.065, 119.485, None),
        ("wp_cross_slot", "Variant1", "China", 26.120, 119.480, 80 * 0.5399568),
    ),
    10: (
        ("wp_cross_slot", "Variant1", "China", 30.025, 122.175, 80 * 0.5399568),
        ("wp_asc_rubezh", "Variant1", "China", 30.055, 122.235, 50.0),
        ("wp_asc_rubezh", "Variant1", "China", 30.040, 122.280, 50.0),
        ("wp_sa-8_launcher", "Variant1", "China", 30.030, 122.260, None),
    ),
}
ENEMY_AIRBASE_MISSIONS = {4, 5, 6, 9}
ENEMY_AIRBASE_EXPECTATIONS: dict[int, tuple[str, str, str, float, float]] = {
    4: ("airfield_small_1", "Variant3", "China", 36.118, 120.415),
    5: ("airfield_small_1", "Variant3", "China", 30.035, 122.220),
    6: ("airfield_small_1", "Variant3", "China", 19.990, 110.260),
    9: ("airfield_small_1", "Variant3", "China", 26.070, 119.475),
}
MILITARY_CIVROUTE_AIRCRAFT = {
    "pla_j-7c",
    "pla_h-6d",
    "plaaf_j-10a",
}
VERY_LARGE_AIRCRAFT = {
    "wp_tu-142m",
}
FIGHTER_COVER_TYPES = {"pla_j-7c", "plaaf_j-10a"}
POST_2005_COASTAL_ASSETS = {"pla_yj-62_tel"}
RADAR_EQUIPPED_COASTAL_ASSETS = {
    "wp_cross_slot",
    "wp_asc_rubezh",
    "wp_sam_site_sa-2",
    "wp_sa-8_launcher",
}
SOVIET_VARIANT_COASTAL_PROXIES = {
    "wp_sam_site_sa-2",
    "wp_asc_rubezh",
    "wp_sa-8_launcher",
}
SA8_MAX_LAUNCH_RANGE_NM = 5.4
ENEMY_AIRBASE_TYPE = "airfield_small_1"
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
MIN_HOSTILE_SURFACE_ANCHOR_DISTANCE_NM = 85.0
MIN_HOSTILE_LAND_CLEARANCE_NM = 100.0
SUBMARINE_CLEARANCE_NM = (40.0, 60.0)
SUBMARINE_PATROL_BOX_SIDE_NM = (24.0, 60.0)
MIN_SUBMARINE_PATROL_BOX_HOSTILE_CLEARANCE_NM = 18.0
AWACS_DEPLOYMENT_CLEARANCE_NM = (95.0, 185.0)
SHIP_FIRE_CONTROL_MAST_FT = 75.0
AWACS_HOST_UMBRELLA_NM: dict[str, float] = {
    "wp_rkr_slava": 50.0,
    "plan_type_052b_2004": 27.0,
    "wp_sam_site_sa-2": 27.0,
    "wp_em_sovremenny": 18.9,
    "plan_type_054_p1": 20.0,
    "plan_type_053h3_p1": 20.0,
    "wp_bpk_udaloy": 20.0,
}
SURFACE_GROUP_MAX_RADIUS_NM = 15.0
MIN_SURFACE_WATER_DEPTH_M = 50.0
MIN_SURFACE_SHORE_CLEARANCE_NM = 10.0
MIN_HIRES_SURFACE_WATER_DEPTH_M = 40.0
MIN_HIRES_SURFACE_SHORE_CLEARANCE_NM = 6.0
MIN_HIRES_ANCHOR_SHORE_CLEARANCE_NM = 10.0
MIN_DEPLOYMENT_ZONE_WATER_DEPTH_M = 35.0
MIN_DEPLOYMENT_ZONE_SHORE_CLEARANCE_NM = 10.0
SURFACE_ROUTE_SAMPLE_NM = 0.25
MAX_INITIAL_HEADING_MISMATCH_DEG = 25.0
VALID_SET_SENSORS_TOKENS = {
    "SurfaceSearch_On",
    "SurfaceSearch_Off",
    "AirSearch_On",
    "AirSearch_Off",
    "Sonar_On",
    "Sonar_Off",
    "Towed_On",
    "Towed_Off",
}
PLAYER_ROSTER_LEGACY_AIRCRAFT_EXEMPTIONS = {
    "usn_p-3c",
    "usn_s-3a",
    "usn_e-2c",
    "usn_ea-6b",
}
AWACS_ESCORT_TYPE_ID = "plan_type_052b_2004"
SURFACE_TACTICAL_GROUPS_FILE = "surface_tactical_groups.ini"
ECHELON_BANDS_NM = {
    "FirstContact": (85.0, 105.0),
    "SecondEchelon": (110.0, 150.0),
    "Rear": (150.0, 200.0),
}
SUBMARINE_ONLY_MISSIONS = {3, 7}
SUBMARINE_ONLY_MIN_HOSTILE_CLEARANCE_NM = 18.0
SUBMARINE_ONLY_SUBMARINE_CLEARANCE_NM = (18.0, 32.0)
SUBMARINE_ONLY_MIN_LAND_CLEARANCE_NM = 65.0
SUBMARINE_ONLY_ECHELON_BANDS_NM = {
    "FirstContact": (30.0, 36.0),
    "SecondEchelon": (34.0, 44.0),
    "Rear": (42.0, 60.0),
}
TOWED_SONAR_SURFACE_TYPES = {
    "wp_bpk_udaloy",
    "plan_type_052b_2004",
    "plan_type_054_p1",
    "wp_rkr_slava",
}
TOWED_SONAR_SUBMARINE_TYPES = {
    "wp_ssn_victor3_imp",
}
HELICOPTER_CAPABLE_SURFACE_TYPES = {
    "ru_cv_kuznetsov",
    "wp_bpk_udaloy",
    "plan_type_052b_2004",
    "plan_type_054_p1",
    "plan_type_053h3_p1",
    "wp_em_sovremenny",
    "wp_rkr_slava",
}
CVBG_CARRIER_TYPE = "ru_cv_kuznetsov"
CVBG_CAP_AIRCRAFT_TYPE = "wp_su-33"
CVBG_CAP_MIN_CLEARANCE_NM = 95.0
CVBG_SU33_VALID_SQUADRONS = {"Squadron1", "Squadron2"}
CVBG_SU33_SAFE_LOADOUTS = {"AirToAir", "AirToAirLongRange", "Strike", "AntiShipHeavy", "CAS"}
CVBG_SU33_AA_LOADOUTS = {"AirToAir", "AirToAirLongRange"}
CVBG_KUZNETSOV_AIRCRAFT_CAPACITY = 36
CVBG_KUZNETSOV_DECK_PARK_SLOTS = 12
CVBG_EXPECTED_SU33_HANGAR = 16
CVBG_EXPECTED_SU33_PLACED = 2
CVBG_EXPECTED_SU33_TOTAL = 18
CVBG_EXPECTED_KA27_HANGAR = 8
HELO_VALID_ASW_LOADOUTS = {
    "wp_ka-27": {"ASW"},
    "plan_ka-28": {"ASW"},
    "plan_z-9c": {"ASWKiller", "ASWHunter"},
}
HELO_SONOBUOY_AMMO = {
    "wp_ka-27": {"wp_rgb-nm1"},
    "plan_ka-28": {"wp_rgb-nm1"},
    "plan_z-9c": set(),
}
MIN_SUBMARINE_WAYPOINT_CLEARANCE_NM = 30.0
MIN_SURFACE_HELO_CLEARANCE_NM = 30.0
ASW_AIRCRAFT_TYPES = {
    "plan_sh-5",
    "wp_il-38",
    "wp_tu-142m",
    "wp_ka-27",
    "plan_ka-28",
    "plan_z-9c",
}
VALID_BIOLOGIC_TYPES = {
    "bio_fin_whale",
    "bio_humpback_whale",
    "bio_blue_whale",
}


def is_submarine_only_mission(mission_path: Path) -> bool:
    return as_int(mission_path.name[:2], 0) in SUBMARINE_ONLY_MISSIONS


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
        if values.get("TaskForceModeAirTaskingRole") and not unit_id and not reference:
            continue
        if not unit_id or not reference:
            report.error(f"{location}: missing Type or VariantReference/SquadronReference")
            continue
        if section_name.startswith("NeutralBiologic"):
            if unit_id not in VALID_BIOLOGIC_TYPES:
                report.error(f"{location}: biologic type {unit_id!r} is not an approved whale biologic")
            if reference != "Default":
                report.error(f"{location}: biologic VariantReference must be 'Default', found {reference!r}")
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
            "Helicopter": "Helicopters",
            "LandUnit": "LandUnits",
            "Biologic": "Biologics",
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
    generated_sub_slots = (
        {f"Taskforce1Submarine{i}" for i in range(1, 7)}
        if is_submarine_only_mission(path)
        else set()
    )
    trigger_names = {name for name in sections if TRIGGER_RE.match(name)}
    objectives = set(sections.get("Taskforce1_Objectives", {}))
    for section_name, values in sections.items():
        if not TRIGGER_RE.match(section_name):
            continue
        for key, value in values.items():
            if key.endswith("_Units"):
                cond_prefix = key[:-len("_Units")]
                cond_type = values.get(f"{cond_prefix}_Type", "")
                for unit in (item.strip() for item in value.split(",")):
                    if unit and unit not in known_sections:
                        if cond_type == "UnitClassified" and unit in generated_sub_slots:
                            continue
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
        for key, value in values.items():
            if key in ("Action_Taskforce1_Message", "Action_Taskforce2_Message") or key.endswith("_AreaLabel"):
                ref = value.strip()
                if ref and ref not in sections.get("Language_en", {}) and f"{ref}_en" not in sections.get("Language_en", {}):
                    report.error(f"{path.name} [{section_name}]: {key} reference {ref!r} is missing from [Language_en]")
    language = sections.get("Language_en", {})
    for objective in objectives:
        if f"Objective_{objective}" not in language:
            report.error(f"{path.name}: Objective_{objective} is missing from [Language_en]")
    for section_name, values in sections.items():
        label_key = values.get("LabelKey", "").strip()
        if label_key and f"{label_key}_en" not in language and label_key not in language:
            report.error(f"{path.name} [{section_name}]: LabelKey {label_key!r} is missing from [Language_en]")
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
    check_map_display_policy(path, sections, report)

    operating = sections.get("MapSymbol_OperatingArea", {})
    point = operating.get("GeoPoint", "").split(",")
    sub_only = is_submarine_only_mission(path)
    deployment_zone_name = "Zone_SubmarineDeployment" if sub_only else "Zone_Deployment"
    anchor_name = "Taskforce1Submarine1" if sub_only else "Taskforce1Vessel1"
    deployment = sections.get(deployment_zone_name, {})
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
        waypoints = nm_positions(sections.get(anchor_name, {}).get("Waypoints", ""))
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

    destination_symbols = [
        (name, values) for name, values in sections.items()
        if name.startswith("MapSymbol_") and name.endswith("Destination")
    ]
    area_triggers = [
        (name, values) for name, values in sections.items()
        if TRIGGER_RE.match(name) and values.get("Condition_Condition1_Type") == "UnitsInTheArea"
    ]
    if destination_symbols and area_triggers:
        map_longitude_scale = 60 * math.cos(math.radians(map_lat))
        trigger_points = []
        for _, trig_vals in area_triggers:
            parsed = nm_positions(trig_vals.get("Condition_Condition1_PositionNM", ""))
            if parsed and map_longitude_scale > 0:
                trigger_points.append((map_lat + parsed[0][1] / 60, map_lon + parsed[0][0] / map_longitude_scale))
        for sym_name, sym_vals in destination_symbols:
            sym_geo = sym_vals.get("GeoPoint", "").split(",")
            sym_lat = as_float(sym_geo[0]) if len(sym_geo) >= 2 else None
            sym_lon = as_float(sym_geo[1]) if len(sym_geo) >= 2 else None
            if sym_lat is None or sym_lon is None:
                report.error(f"{path.name} [{sym_name}]: destination symbol has invalid GeoPoint")
            elif trigger_points and min(distance_nm(sym_lat, sym_lon, t_lat, t_lon) for t_lat, t_lon in trigger_points) > 0.5:
                report.error(f"{path.name} [{sym_name}]: destination symbol does not align with UnitsInTheArea trigger")


def check_map_display_policy(
    path: Path, sections: dict[str, dict[str, str]], report: Report
) -> None:
    map_symbols = sections.get("MapSymbols", {})
    declared = {
        value for key, value in map_symbols.items()
        if re.fullmatch(r"Symbol\d+", key)
    }
    required = {"MapSymbol_OperatingArea", "MapSymbol_ContactArea"}
    for name in sorted(required - declared):
        report.error(f"{path.name}: missing required map symbol {name}")

    forbidden_prefixes = (
        "MapSymbol_Estimated", "MapSymbol_AWACSEscortArea", "MapSymbol_AirApproach"
    )
    language = sections.get("Language_en", {})
    sub_symbols: list[str] = []
    helo_symbols: list[str] = []
    for name in sorted(declared):
        if name.startswith(forbidden_prefixes):
            report.error(f"{path.name}: tactical overlay {name} must not be shown on either map")
            continue
        symbol = sections.get(name, {})
        visibility = {item.strip() for item in symbol.get("VisibleIn", "").split(",") if item.strip()}
        if name in {"MapSymbol_OperatingArea", "MapSymbol_ContactArea"} or name.endswith("Destination"):
            expected_visibility = {"CampaignMap", "BriefingMap"}
        elif re.fullmatch(r"MapSymbol_Submarine\d+", name):
            expected_visibility = {"CampaignMap", "BriefingMap"}
            sub_symbols.append(name)
            if (
                symbol.get("Kind") != "UnitIcon"
                or symbol.get("Side") != "Hostile"
                or symbol.get("Color") != "Red"
                or symbol.get("Domain") != "Submarine"
            ):
                report.error(
                    f"{path.name} [{name}]: hostile submarine map symbol must be a Red Hostile Submarine UnitIcon"
                )
            sym_label_key = symbol.get("LabelKey", "")
            if not sym_label_key or not language.get(f"{sym_label_key}_en", "").strip():
                report.error(f"{path.name} [{name}]: missing localized label for submarine map symbol")
        elif re.fullmatch(r"MapSymbol_Helicopter\d+", name):
            expected_visibility = {"CampaignMap", "BriefingMap"}
            helo_symbols.append(name)
            if (
                symbol.get("Kind") != "UnitIcon"
                or symbol.get("Side") != "Hostile"
                or symbol.get("Color") != "Red"
                or symbol.get("Domain") != "Helicopter"
            ):
                report.error(
                    f"{path.name} [{name}]: hostile helicopter map symbol must be a Red Hostile Helicopter UnitIcon"
                )
            sym_label_key = symbol.get("LabelKey", "")
            if not sym_label_key or not language.get(f"{sym_label_key}_en", "").strip():
                report.error(f"{path.name} [{name}]: missing localized label for helicopter map symbol")
        elif name in {"MapSymbol_Airbase", "MapSymbol_Facility"}:
            expected_visibility = {"BriefingMap"}
        else:
            report.error(f"{path.name}: unexpected map symbol {name}")
            continue
        if visibility != expected_visibility:
            report.error(f"{path.name} [{name}]: expected visibility {','.join(sorted(expected_visibility))}")

    hostile_sub_count = sum(1 for key in sections if re.fullmatch(r"Taskforce2Submarine\d+", key))
    hostile_helo_count = sum(1 for key in sections if re.fullmatch(r"Taskforce2Helicopter\d+", key))
    if len(sub_symbols) != hostile_sub_count:
        report.error(
            f"{path.name}: expected {hostile_sub_count} MapSymbol_Submarine* icon(s) matching "
            f"hostile submarines, found {len(sub_symbols)}"
        )
    if len(helo_symbols) != hostile_helo_count:
        report.error(
            f"{path.name}: expected {hostile_helo_count} MapSymbol_Helicopter* icon(s) matching "
            f"hostile helicopters, found {len(helo_symbols)}"
        )

    contact = sections.get("MapSymbol_ContactArea", {})
    label_key = contact.get("LabelKey", "")
    label = language.get(f"{label_key}_en", "")
    if "estimated" not in label.casefold() or not any(
        word in label.casefold() for word in ("enemy", "hostile")
    ):
        report.error(f"{path.name} [MapSymbol_ContactArea]: label must describe an estimated hostile area")
    if contact.get("Kind") != "Oval":
        report.error(f"{path.name} [MapSymbol_ContactArea]: hostile activity area must be an oval")
    fill_opacity = as_float(contact.get("FillOpacity"))
    if fill_opacity is None or fill_opacity > 0.05:
        report.error(f"{path.name} [MapSymbol_ContactArea]: hostile activity area fill is too strong")

    sub_only = is_submarine_only_mission(path)
    if sub_only:
        if "Zone_Deployment" in sections:
            report.error(f"{path.name} [Zone_Deployment]: submarine-only mission must not define a surface deployment zone")
        submarine_zone = sections.get("Zone_SubmarineDeployment", {})
        if {item.strip() for item in submarine_zone.get("VisibleIn", "").split(",") if item.strip()} != {
            "CampaignMap", "BriefingMap"
        }:
            report.error(f"{path.name} [Zone_SubmarineDeployment]: submarine-only deployment zone must appear on both maps")
    else:
        deployment = sections.get("Zone_Deployment", {})
        if {item.strip() for item in deployment.get("VisibleIn", "").split(",") if item.strip()} != {
            "CampaignMap", "BriefingMap"
        }:
            report.error(f"{path.name} [Zone_Deployment]: surface deployment zone must appear on both maps")
        submarine_zone = sections.get("Zone_SubmarineDeployment", {})
        if {item.strip() for item in submarine_zone.get("VisibleIn", "").split(",") if item.strip()} != {
            "CampaignMap", "BriefingMap"
        }:
            report.error(
                f"{path.name} [Zone_SubmarineDeployment]: tactical submarine patrol box must appear on both maps"
            )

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
    elif radius_x <= 0 or radius_z <= 0 or not 0 <= bearing < 360:
        report.error(f"{path.name}: contact estimate must be a positive ellipse with a valid bearing")
    else:
        longitude_scale = 60 * math.cos(math.radians(map_lat))
        center_x = (contact_lon - map_lon) * longitude_scale
        center_z = (contact_lat - map_lat) * 60
        angle = math.radians(bearing)
        cosine = math.cos(angle)
        sine = math.sin(angle)
        for name, values in sections.items():
            if not re.fullmatch(r"Taskforce2Vessel\d+", name):
                continue
            positions = nm_positions(values.get("RelativePositionInNM", ""))
            if positions:
                east, north = positions[0]
                delta_east = east - center_x
                delta_north = north - center_z
                local_east = delta_east * cosine + delta_north * sine
                local_north = -delta_east * sine + delta_north * cosine
                contact_contains = (local_east / radius_x) ** 2 + (local_north / radius_z) ** 2 <= 1
                if values.get("Type") != AWACS_ESCORT_TYPE_ID and not contact_contains:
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
HIRES_TILE_SAMPLES = 2400
HIRES_SAMPLES_PER_DEGREE = 120


def decompress_lz4_block(source: bytes, expected_bytes: int = HIRES_TILE_SAMPLES * HIRES_TILE_SAMPLES * 2) -> bytes:
    output = bytearray()
    index = 0
    length = len(source)
    while index < length and len(output) < expected_bytes:
        token = source[index]
        index += 1
        literal_length = token >> 4
        if literal_length == 15:
            while index < length:
                extra = source[index]
                index += 1
                literal_length += extra
                if extra != 255:
                    break
        if literal_length:
            output.extend(source[index : index + literal_length])
            index += literal_length
        if index >= length or len(output) >= expected_bytes:
            break
        offset = source[index] | (source[index + 1] << 8)
        index += 2
        if offset <= 0 or offset > len(output):
            raise ValueError(f"invalid LZ4 match offset {offset}")
        match_length = (token & 0x0F) + 4
        if (token & 0x0F) == 15:
            while index < length:
                extra = source[index]
                index += 1
                match_length += extra
                if extra != 255:
                    break
        start = len(output) - offset
        if offset >= match_length:
            output.extend(output[start : start + match_length])
        else:
            pattern = bytes(output[start : start + offset])
            repeats, remainder = divmod(match_length, offset)
            output.extend(pattern * repeats)
            if remainder:
                output.extend(pattern[:remainder])
    return bytes(output[:expected_bytes])


class HighResTerrain:
    """Lazy reader for Sea Power's 1/120-degree (~0.5 NM) LZ4 terrain tiles."""

    def __init__(self, data_dir: Path, report: Report) -> None:
        self.data_dir = data_dir
        self.report = report
        self._tiles: dict[tuple[int, int], tuple[int, ...] | None] = {}
        self.available = any(data_dir.glob("y*x*.lz4")) if data_dir.is_dir() else False
        if not self.available:
            report.warn(f"high-resolution terrain validation skipped: no y*x*.lz4 tiles found in {data_dir}")

    def _tile(self, y_index: int, x_index: int) -> tuple[int, ...] | None:
        key = (y_index, x_index)
        if key not in self._tiles:
            tile_path = self.data_dir / f"y{y_index}x{x_index:02d}.lz4"
            if not tile_path.is_file():
                self._tiles[key] = None
            else:
                try:
                    raw = decompress_lz4_block(tile_path.read_bytes())
                    expected = HIRES_TILE_SAMPLES * HIRES_TILE_SAMPLES * 2
                    if len(raw) < expected:
                        self.report.error(f"{tile_path}: truncated high-resolution terrain tile ({len(raw)} bytes)")
                        self._tiles[key] = None
                    else:
                        self._tiles[key] = struct.unpack(f"<{HIRES_TILE_SAMPLES * HIRES_TILE_SAMPLES}h", raw[:expected])
                except (OSError, ValueError, struct.error) as exc:
                    self.report.error(f"{tile_path}: cannot decode high-resolution terrain tile: {exc}")
                    self._tiles[key] = None
        return self._tiles[key]

    def elevation(self, latitude: float, longitude: float) -> int | None:
        if not self.available or not (-90 <= latitude <= 90 and -180 <= longitude <= 180):
            return None
        y_index = min(9, max(1, int((90.0 - latitude) // 20) + 1))
        x_index = min(18, max(1, int((longitude + 180.0) // 20) + 1))
        grid = self._tile(y_index, x_index)
        if grid is None:
            return None
        north_edge = 90.0 - (y_index - 1) * 20.0
        west_edge = -180.0 + (x_index - 1) * 20.0
        row = min(HIRES_TILE_SAMPLES - 1, max(0, int((north_edge - latitude) * HIRES_SAMPLES_PER_DEGREE)))
        col = min(HIRES_TILE_SAMPLES - 1, max(0, int((longitude - west_edge) * HIRES_SAMPLES_PER_DEGREE)))
        return grid[row * HIRES_TILE_SAMPLES + col]

    def land_clearance_nm(self, latitude: float, longitude: float, search_nm: float = 10.5) -> float:
        if not self.available:
            return math.inf
        longitude_scale = 60 * math.cos(math.radians(latitude))
        if longitude_scale <= 0:
            return math.inf
        delta_lat = search_nm / 60.0
        delta_lon = search_nm / longitude_scale
        lat_start = latitude - delta_lat
        lon_start = longitude - delta_lon
        lat_steps = int(math.ceil(2 * delta_lat * HIRES_SAMPLES_PER_DEGREE))
        lon_steps = int(math.ceil(2 * delta_lon * HIRES_SAMPLES_PER_DEGREE))
        clearance = math.inf
        for r_step in range(lat_steps + 1):
            sample_lat = lat_start + r_step / HIRES_SAMPLES_PER_DEGREE
            north_nm = (latitude - sample_lat) * 60.0
            if abs(north_nm) >= clearance:
                continue
            y_index = min(9, max(1, int((90.0 - sample_lat) // 20) + 1))
            north_edge = 90.0 - (y_index - 1) * 20.0
            row = min(HIRES_TILE_SAMPLES - 1, max(0, int((north_edge - sample_lat) * HIRES_SAMPLES_PER_DEGREE)))
            row_offset = row * HIRES_TILE_SAMPLES
            for c_step in range(lon_steps + 1):
                sample_lon = lon_start + c_step / HIRES_SAMPLES_PER_DEGREE
                x_index = min(18, max(1, int((sample_lon + 180.0) // 20) + 1))
                grid = self._tile(y_index, x_index)
                if grid is None:
                    continue
                west_edge = -180.0 + (x_index - 1) * 20.0
                col = min(HIRES_TILE_SAMPLES - 1, max(0, int((sample_lon - west_edge) * HIRES_SAMPLES_PER_DEGREE)))
                if grid[row_offset + col] >= 0:
                    east_nm = (longitude - sample_lon) * longitude_scale
                    dist = math.hypot(north_nm, east_nm)
                    if dist < clearance:
                        clearance = dist
        return clearance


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
    expected_size = LOWRES_GRID_WIDTH * LOWRES_GRID_HEIGHT * 2
    if len(terrain) != expected_size or not (-90 <= latitude <= 90 and -180 <= longitude <= 180):
        return None
    x = min(LOWRES_GRID_WIDTH - 1, int((longitude + 180) * 20))
    y = min(LOWRES_GRID_HEIGHT - 1, int((90 - latitude) * 20))
    return struct.unpack_from("<h", terrain, (y * LOWRES_GRID_WIDTH + x) * 2)[0]


def lowres_land_clearance_nm(terrain: bytes, latitude: float, longitude: float) -> float:
    """Distance to the nearest land-cell center in the installed low-resolution raster."""
    if len(terrain) != LOWRES_GRID_WIDTH * LOWRES_GRID_HEIGHT * 2:
        return math.inf
    x = min(LOWRES_GRID_WIDTH - 1, int((longitude + 180) * 20))
    y = min(LOWRES_GRID_HEIGHT - 1, int((90 - latitude) * 20))
    longitude_scale = 60 * math.cos(math.radians(latitude))
    clearance = math.inf
    for row in range(max(0, y - 5), min(LOWRES_GRID_HEIGHT, y + 6)):
        for column in range(max(0, x - 5), min(LOWRES_GRID_WIDTH, x + 6)):
            elevation = struct.unpack_from(
                "<h", terrain, (row * LOWRES_GRID_WIDTH + column) * 2
            )[0]
            if elevation < 0:
                continue
            cell_latitude = 90 - (row + 0.5) / 20
            cell_longitude = -180 + (column + 0.5) / 20
            north = (latitude - cell_latitude) * 60
            east = (longitude - cell_longitude) * longitude_scale
            clearance = min(clearance, math.hypot(north, east))
    return clearance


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
    sub_only = is_submarine_only_mission(mission_path)
    zone_name = "Zone_SubmarineDeployment" if sub_only else "Zone_Deployment"
    anchor_name = "Taskforce1Submarine1" if sub_only else "Taskforce1Vessel1"
    if campaign_values.get("TaskForceModeDeploymentZoneRestrictions", "").casefold() != "false":
        report.error(f"{mission_path.name}: deployment zone restrictions must remain disabled")
    if sub_only:
        if campaign_values.get("TaskForceModeMissionGenerationType", "").casefold() != "generated":
            report.error(f"{mission_path.name}: submarine-only mission must set TaskForceModeMissionGenerationType=Generated")
        if campaign_values.get("MinVessels") != "0" or campaign_values.get("MaxVessels") != "0":
            report.error(f"{mission_path.name}: submarine-only mission must set MinVessels=0 and MaxVessels=0")
        if as_int(campaign_values.get("MinSubmarines"), 0) < 1 or as_int(campaign_values.get("MaxSubmarines"), 0) < 2:
            report.error(f"{mission_path.name}: submarine-only mission must allow deploying multiple owned submarines (MinSubmarines>=1, MaxSubmarines>=2)")
        if campaign_values.get("TaskForceModeEnableTaskForceBuilder", "").casefold() != "true":
            report.error(f"{mission_path.name}: submarine-only mission must set TaskForceModeEnableTaskForceBuilder=True")
        if campaign_values.get("TaskForceModeDeploymentOptions", "").casefold() != "true":
            report.error(f"{mission_path.name}: submarine-only mission must set TaskForceModeDeploymentOptions=True")
        if campaign_values.get("TaskForceModeIncludesTaskForce", "").casefold() != "false":
            report.error(f"{mission_path.name}: submarine-only mission must set TaskForceModeIncludesTaskForce=False")
        if campaign_values.get("TaskForceModeIncludesAirwing", "").casefold() != "false":
            report.error(f"{mission_path.name}: submarine-only mission must set TaskForceModeIncludesAirwing=False")
        if campaign_values.get("TaskForceModeIncludesSubmarine", "").casefold() != "true":
            report.error(f"{mission_path.name}: submarine-only mission must set TaskForceModeIncludesSubmarine=True")
        if campaign_values.get("TaskForceModeAirTaskingAvailable") or campaign_values.get("TaskForceModeAirbaseSection"):
            report.error(f"{mission_path.name}: submarine-only mission must not configure airbase prep or air tasking")
        if sections.get(anchor_name, {}).get("TaskForceModePlaceholderUnit", "").casefold() != "true":
            report.error(f"{mission_path.name} [{anchor_name}]: generated submarine-only mission must set TaskForceModePlaceholderUnit=True")
    zone = sections.get(zone_name, {})
    if zone_name not in sections.get("Zones", {}).values():
        report.error(f"{mission_path.name}: deployment zone is not registered")
    if zone.get("Type") != "Deployment" or zone.get("Shape") != "Rectangle":
        report.error(f"{mission_path.name}: expected a rectangular deployment zone")
    required_unit_type = "Submarine" if sub_only else "Vessel"
    if required_unit_type not in zone.get("AllowedUnitTypes", "").split(","):
        report.error(f"{mission_path.name}: deployment zone does not allow {required_unit_type.lower()}s")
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
    min_side = 24 if sub_only else 32
    if width < min_side or height < min_side:
        report.error(f"{mission_path.name}: recommended deployment zone must be at least {min_side} NM per side")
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
    sub_only = is_submarine_only_mission(mission_path)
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
    if sub_only:
        return
    surface_zone_types = {
        value.strip()
        for value in sections.get("Zone_Deployment", {}).get("AllowedUnitTypes", "").split(",")
    }
    if "Vessel" not in surface_zone_types or "Submarine" not in surface_zone_types:
        report.error(
            f"{mission_path.name}: surface deployment zone must allow both vessels and submarines"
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
    min_side, max_side = SUBMARINE_PATROL_BOX_SIDE_NM
    if not (min_side <= width <= max_side and min_side <= height <= max_side):
        report.error(
            f"{mission_path.name}: tactical submarine patrol box must be "
            f"{min_side:.0f}-{max_side:.0f} NM per side (found {width:.0f}x{height:.0f} NM)"
        )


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


def check_all_hostile_units_required(
    mission_path: Path,
    sections: dict[str, dict[str, str]],
    report: Report,
) -> None:
    hostile_units = {
        name for name in sections
        if re.fullmatch(r"Taskforce2(?:Vessel|Submarine)\d+", name)
    }
    required = required_destroyed_targets_in_victory_chain(sections)
    missing = sorted(hostile_units - required)
    if missing:
        report.error(
            f"{mission_path.name}: player victory does not require every hostile ship/submarine "
            f"to be destroyed (missing={','.join(missing)})"
        )


def check_first_contact_variety(
    parsed_missions: dict[int, dict[str, dict[str, str]]],
    root: Path,
    report: Report,
) -> None:
    previous: tuple[tuple[str, ...], str] | None = None
    type052b_first_contact_missions = 0
    for mission_number in sorted(parsed_missions):
        mission_path = root / "campaigns" / "pacific-shield" / "missions"
        mission_file = next(mission_path.glob(f"{mission_number:02d} *.ini"), None)
        if mission_file is None:
            continue
        group_data = parse_ini(
            mission_path.parent / SURFACE_TACTICAL_GROUPS_FILE, report
        ).get(f"Mission{mission_number}", {})
        sections = parsed_missions[mission_number]
        values = [value for key, value in group_data.items() if re.fullmatch(r"Group\d+", key)]
        first_contact = [value for value in values if value.split("|", 1)[0].strip() == "FirstContact"]
        if len(first_contact) != 1:
            continue
        parts = first_contact[0].split("|", 2)
        if len(parts) != 3:
            continue
        approach = parts[1].strip().casefold()
        members = [name.strip() for name in parts[2].split(",") if name.strip()]
        makeup = tuple(sorted(sections.get(name, {}).get("Type", "") for name in members))
        signature = (makeup, approach)
        if AWACS_ESCORT_TYPE_ID in makeup:
            type052b_first_contact_missions += 1
        if signature == previous:
            report.error(
                f"{mission_file.name}: first-contact ship makeup and approach repeat the previous mission"
            )
        previous = signature
    if type052b_first_contact_missions > 3:
        report.error(
            f"Type 052B is first contact in {type052b_first_contact_missions} missions; maximum is 3"
        )


def check_deployment_clearance(
    mission_path: Path,
    sections: dict[str, dict[str, str]],
    inventory: dict[tuple[str, str], list[dict[str, str]]],
    root: Path,
    report: Report,
) -> None:
    sub_only = is_submarine_only_mission(mission_path)
    environment = sections.get("Environment", {})
    map_lat = as_float(environment.get("MapCenterLatitude"))
    map_lon = as_float(environment.get("MapCenterLongitude"))
    zone = sections.get("Zone_SubmarineDeployment" if sub_only else "Zone_Deployment", {})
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

    def check_target(
        target_name: str, latitude: float, longitude: float
    ) -> float:
        clearance = minimum_distance_to_deployment_zone_nm(
            zone_lat, zone_lon, width, height, latitude, longitude
        )
        if clearance is None:
            report.error(f"{mission_path.name}: cannot calculate clearance for [{target_name}]")
            return 0
        if target_name.startswith("Taskforce2Submarine"):
            sub_band = SUBMARINE_ONLY_SUBMARINE_CLEARANCE_NM if sub_only else SUBMARINE_CLEARANCE_NM
            if not sub_band[0] <= clearance <= sub_band[1]:
                report.error(
                    f"{mission_path.name}: initial submarine [{target_name}] clearance "
                    f"is {clearance:.1f} NM; requires {sub_band[0]:.1f}"
                    f"-{sub_band[1]:.1f} NM"
                )
        elif re.fullmatch(r"Taskforce2Vessel\d+", target_name):
            min_surface = SUBMARINE_ONLY_MIN_HOSTILE_CLEARANCE_NM if sub_only else MIN_HOSTILE_SURFACE_CLEARANCE_NM
            if clearance < min_surface:
                report.error(
                    f"{mission_path.name}: deployment zone has only {clearance:.1f} NM "
                    f"minimum clearance from initial hostile surface ship [{target_name}]; "
                    f"requires at least {min_surface:.1f} NM"
                )
        elif re.fullmatch(r"Taskforce2(?:Aircraft|Helicopter)\d+", target_name):
            min_air = SUBMARINE_ONLY_MIN_HOSTILE_CLEARANCE_NM if sub_only else MIN_SURFACE_HELO_CLEARANCE_NM
            if clearance < min_air:
                report.error(
                    f"{mission_path.name}: deployment zone has only {clearance:.1f} NM "
                    f"minimum clearance from active ASW air [{target_name}]; "
                    f"requires at least {min_air:.1f} NM"
                )
        else:
            min_land = SUBMARINE_ONLY_MIN_LAND_CLEARANCE_NM if sub_only else MIN_HOSTILE_LAND_CLEARANCE_NM
            if clearance < min_land:
                report.error(
                    f"{mission_path.name}: deployment zone has only {clearance:.1f} NM "
                    f"minimum clearance from initial hostile unit [{target_name}]; "
                    f"requires at least {min_land:.1f} NM"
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
            if section_name.startswith("Taskforce2Submarine"):
                min_wp_clr = 0.1 if sub_only else MIN_SUBMARINE_WAYPOINT_CLEARANCE_NM
                for idx, (wp_east, wp_north) in enumerate(
                    nm_positions(values.get("Waypoints", "")), start=1
                ):
                    wp_clr = minimum_distance_to_deployment_zone_nm(
                        zone_lat,
                        zone_lon,
                        width,
                        height,
                        map_lat + wp_north / 60,
                        map_lon + wp_east / map_longitude_scale,
                    )
                    if wp_clr is None or wp_clr < min_wp_clr:
                        report.error(
                            f"{mission_path.name} [{section_name}]: submarine patrol waypoint {idx} "
                            f"clearance is {0.0 if wp_clr is None else wp_clr:.1f} NM; "
                            f"must remain clear of deployment zone (minimum {min_wp_clr:.1f} NM)"
                        )
        elif re.fullmatch(r"Taskforce2Helicopter\d+", section_name) or (
            sub_only and re.fullmatch(r"Taskforce2Aircraft\d+", section_name)
        ):
            if values.get("Disabled", "").casefold() == "true":
                continue
            positions = nm_positions(values.get("RelativePositionInNM", ""))
            if positions:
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

    if not sub_only and "Zone_SubmarineDeployment" in sections:
        sub_zone = sections.get("Zone_SubmarineDeployment", {})
        spoint = sub_zone.get("GeoPoint", "").split(",")
        sz_lat = as_float(spoint[0]) if len(spoint) >= 2 else None
        sz_lon = as_float(spoint[1]) if len(spoint) >= 2 else None
        sz_w = as_float(sub_zone.get("WidthNm"))
        sz_h = as_float(sub_zone.get("HeightNm"))
        if None not in (sz_lat, sz_lon, sz_w, sz_h) and sz_w > 0 and sz_h > 0:
            for section_name, values in sections.items():
                if not re.fullmatch(r"Taskforce2(?:Vessel|Submarine)\d+", section_name):
                    continue
                positions = nm_positions(values.get("RelativePositionInNM", ""))
                if not positions:
                    continue
                east, north = positions[0]
                latitude = map_lat + north / 60
                longitude = map_lon + east / map_longitude_scale
                sub_box_clr = minimum_distance_to_deployment_zone_nm(
                    sz_lat, sz_lon, sz_w, sz_h, latitude, longitude
                )
                if sub_box_clr is None or sub_box_clr < MIN_SUBMARINE_PATROL_BOX_HOSTILE_CLEARANCE_NM:
                    report.error(
                        f"{mission_path.name} [Zone_SubmarineDeployment]: forward submarine patrol box "
                        f"has only {0.0 if sub_box_clr is None else sub_box_clr:.1f} NM clearance from "
                        f"initial hostile [{section_name}]; requires at least "
                        f"{MIN_SUBMARINE_PATROL_BOX_HOSTILE_CLEARANCE_NM:.1f} NM"
                    )


def check_surface_deployment_bands(
    mission_path: Path,
    sections: dict[str, dict[str, str]],
    report: Report,
) -> None:
    """Validate mission-authored surface groups, echelons, routes and cohesion."""
    match = re.match(r"^(\d{2}) ", mission_path.stem)
    if not match:
        report.error(f"{mission_path.name}: cannot determine mission number for surface groups")
        return
    mission_number = int(match.group(1))
    group_file = mission_path.parent.parent / SURFACE_TACTICAL_GROUPS_FILE
    group_sections = parse_ini(group_file, Report())
    group_data = group_sections.get(f"Mission{mission_number}")
    if group_data is None:
        report.error(f"{mission_path.name}: missing {SURFACE_TACTICAL_GROUPS_FILE} mission data")
        return
    definitions: list[tuple[str, str, tuple[str, ...]]] = []
    group_keys = sorted(
        (key for key in group_data if re.fullmatch(r"Group\d+", key)),
        key=lambda key: int(key[5:]),
    )
    for key in group_keys:
        parts = [part.strip() for part in group_data[key].split("|", 2)]
        if len(parts) != 3 or not all(parts):
            report.error(f"{mission_path.name} [{key}]: expected Role|Approach|Vessel1,Vessel2,...")
            continue
        members = tuple(item.strip() for item in parts[2].split(",") if item.strip())
        definitions.append((parts[0], parts[1], members))
    if not definitions:
        report.error(f"{mission_path.name}: no surface tactical formations are defined")
        return
    vessels = {
        name: values for name, values in sections.items()
        if re.fullmatch(r"Taskforce2Vessel\d+", name)
    }
    assigned = [name for _, _, group in definitions for name in group]
    if len(assigned) != len(set(assigned)):
        report.error(f"{mission_path.name}: a hostile ship is assigned to multiple formations")
    if set(assigned) != set(vessels):
        report.error(
            f"{mission_path.name}: tactical formations do not cover every hostile ship "
            f"(unassigned={sorted(set(vessels) - set(assigned))}, "
            f"missing={sorted(set(assigned) - set(vessels))})"
        )
    sub_only = is_submarine_only_mission(mission_path)
    anchor_name = "Taskforce1Submarine1" if sub_only else "Taskforce1Vessel1"
    bands = SUBMARINE_ONLY_ECHELON_BANDS_NM if sub_only else ECHELON_BANDS_NM
    anchor = nm_positions(sections.get(anchor_name, {}).get("RelativePositionInNM", ""))
    if not anchor:
        report.error(f"{mission_path.name}: missing player anchor for echelon checks")
        return
    first_contact_signatures: list[tuple[tuple[str, ...], str]] = []
    static_group_count = 0
    role_maxima = {
        "FirstContact": as_float(group_data.get("FirstContactMaxNm")) or bands["FirstContact"][1],
        "SecondEchelon": as_float(group_data.get("SecondEchelonMaxNm")) or bands["SecondEchelon"][1],
        "Rear": as_float(group_data.get("RearMaxNm")) or bands["Rear"][1],
    }
    min_group_size = 1 if sub_only else 2
    for index, (role, approach, group) in enumerate(definitions, start=1):
        if not min_group_size <= len(group) <= 4:
            report.error(f"{mission_path.name}: formation {index} has {len(group)} ships; expected {min_group_size}-4")
        positions: list[tuple[float, float]] = []
        distances: list[float] = []
        route_distances: list[float] = []
        group_slava_distances: list[float] = []
        group_other_rear_distances: list[float] = []
        for name in group:
            vessel = vessels.get(name)
            parsed = nm_positions(vessel.get("RelativePositionInNM", "")) if vessel else []
            if not parsed:
                report.error(f"{mission_path.name} [{name}]: missing formation position")
                continue
            positions.append(parsed[0])
            distances.append(math.dist(anchor[0], parsed[0]))
            route = nm_positions(vessel.get("Waypoints", "")) if vessel else []
            speed = as_float(vessel.get("Telegraph", "")) if vessel else None
            if speed is None or speed <= 0:
                report.error(f"{mission_path.name} [{name}]: group member needs positive Telegraph speed")
            if route and speed is not None and speed > 0:
                path = [parsed[0], *route]
                travel = sum(math.dist(start, end) for start, end in zip(path, path[1:]))
                if vessel.get("Waypoints", "").strip().endswith("|Loop") and len(route) > 1:
                    travel += math.dist(route[-1], route[0])
                route_distances.append(travel)
        band = bands.get(role)
        if role == "StaticPicket":
            static_group_count += 1
        elif band is None:
            report.error(f"{mission_path.name} [Group{index}]: unknown echelon role {role!r}")
        elif distances:
            lower, _ = band
            maximum = role_maxima.get(role, band[1])
            if min(distances) < lower:
                report.error(
                    f"{mission_path.name} [Group{index}]: {role} starts at {min(distances):.1f} NM; "
                    f"minimum is {lower:.1f} NM from the player anchor"
                )
            if max(distances) > maximum:
                report.error(
                    f"{mission_path.name} [Group{index}]: {role} reaches {max(distances):.1f} NM; "
                    f"map limit is {maximum:.1f} NM"
                )
        if role == "FirstContact":
            first_contact_signatures.append((
                tuple(sorted(vessels[name].get("Type", "") for name in group if name in vessels)),
                approach.casefold(),
            ))
        if role != "StaticPicket" and (not route_distances or max(route_distances) < 10.0):
            report.error(
                f"{mission_path.name} [Group{index}]: group needs a route with at least 10 NM of travel; "
                "short box patrols alone do not count"
            )
        if len(positions) > 1:
            center = (
                sum(point[0] for point in positions) / len(positions),
                sum(point[1] for point in positions) / len(positions),
            )
            radius = max(math.dist(point, center) for point in positions)
            if radius > SURFACE_GROUP_MAX_RADIUS_NM:
                report.error(
                    f"{mission_path.name}: formation {index} spreads {radius:.1f} NM "
                    f"from its center; maximum is {SURFACE_GROUP_MAX_RADIUS_NM:.1f} NM"
                )
        if role == "Rear":
            for name, distance in zip(group, distances):
                if vessels.get(name, {}).get("Type") == "wp_rkr_slava":
                    group_slava_distances.append(distance)
                else:
                    group_other_rear_distances.append(distance)
            if group_slava_distances and group_other_rear_distances and (
                max(group_other_rear_distances) - max(group_slava_distances) > 3.0
            ):
                report.error(
                    f"{mission_path.name}: Slava must be the rearmost ship in its rear group"
                )
    if static_group_count > 1:
        report.error(f"{mission_path.name}: at most one static picket group is allowed")
    if len(first_contact_signatures) != 1:
        report.error(f"{mission_path.name}: expected exactly one FirstContact group")
    rear_slava_assigned = any(
        role == "Rear" and any(vessels.get(name, {}).get("Type") == "wp_rkr_slava" for name in group)
        for role, _, group in definitions
    )
    if any(values.get("Type") == "wp_rkr_slava" for values in vessels.values()) and not rear_slava_assigned:
        report.error(f"{mission_path.name}: Slava must be assigned to the Rear echelon")

def check_soviet_required_kills(
    mission_number: int,
    mission_path: Path,
    sections: dict[str, dict[str, str]],
    inventory: dict[tuple[str, str], list[dict[str, str]]],
    report: Report,
) -> None:
    if mission_number < 3:
        for section_name, values in sections.items():
            if re.fullmatch(r"Taskforce2(?:Vessel|Submarine|Helicopter)\d+", section_name):
                unit_type = values.get("Type", "")
                if values.get("Nation", "").casefold() == "soviet" or unit_type.startswith("wp_"):
                    report.error(
                        f"{mission_path.name} [{section_name}]: Soviet unit {unit_type!r} "
                        "must not appear before Mission 3"
                    )
        return
    if not 3 <= mission_number <= 10:
        return
    soviet_ships = {
        name: values
        for name, values in sections.items()
        if re.fullmatch(r"Taskforce2Vessel\d+", name)
        and values.get("Nation", "").casefold() == "soviet"
    }
    soviet_subs = {
        name: values
        for name, values in sections.items()
        if re.fullmatch(r"Taskforce2Submarine\d+", name)
        and values.get("Nation", "").casefold() == "soviet"
    }
    if mission_number == 10:
        if len(soviet_ships) != 5:
            report.error(
                f"{mission_path.name}: expected 5 Soviet-aligned hostile ships for Mission 10 CVBG, "
                f"found {len(soviet_ships)}"
            )
    else:
        min_soviet = 1 if is_submarine_only_mission(mission_path) else 2
        if not min_soviet <= len(soviet_ships) <= 3:
            report.error(
                f"{mission_path.name}: expected {min_soviet}-3 Soviet-aligned hostile ships, "
                f"found {len(soviet_ships)}"
            )
    for section_name, values in {**soviet_ships, **soviet_subs}.items():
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
    for section_name in sorted({*soviet_ships, *soviet_subs}):
        if section_name not in required_targets:
            report.error(
                f"{mission_path.name} [{section_name}]: Soviet hostile unit is not "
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
    sub_only = is_submarine_only_mission(mission_path)
    env = sections.get("Environment", {})
    map_lat = as_float(env.get("MapCenterLatitude"))
    map_lon = as_float(env.get("MapCenterLongitude"))
    zone = sections.get("Zone_SubmarineDeployment" if sub_only else "Zone_Deployment", {})
    zone_point = zone.get("GeoPoint", "").split(",")
    zone_lat = as_float(zone_point[0]) if len(zone_point) >= 2 else None
    zone_lon = as_float(zone_point[1]) if len(zone_point) >= 2 else None
    width, height = as_float(zone.get("WidthNm")), as_float(zone.get("HeightNm"))
    anchor_name = "Taskforce1Submarine1" if sub_only else "Taskforce1Vessel1"
    anchor = nm_positions(sections.get(anchor_name, {}).get("RelativePositionInNM", ""))
    if None in (map_lat, map_lon, zone_lat, zone_lon, width, height) or not anchor:
        report.error(f"{mission_path.name}: cannot validate air operations geometry")
        return
    longitude_scale = 60 * math.cos(math.radians(map_lat))
    if longitude_scale <= 0 or width <= 0 or height <= 0:
        report.error(f"{mission_path.name}: invalid air operations geometry")
        return

    def check_enemy_helicopters() -> None:
        helicopters = [
            (name, values) for name, values in sections.items()
            if re.fullmatch(r"Taskforce2Helicopter\d+", name)
        ]
        for name, values in helicopters:
            unit_type = values.get("Type", "").strip()
            loadout = values.get("LoadoutVariant", "").strip()
            valid_loadouts = HELO_VALID_ASW_LOADOUTS.get(unit_type)
            if valid_loadouts is None:
                report.error(
                    f"{mission_path.name} [{name}]: hostile helicopter must be a verified ASW helicopter; found {unit_type!r}"
                )
            elif loadout not in valid_loadouts:
                report.error(
                    f"{mission_path.name} [{name}]: {unit_type} ASW loadout {loadout!r} is invalid; expected one of {sorted(valid_loadouts)}"
                )
            home = values.get("HomeBase", "").strip()
            if not home or home not in sections or not re.fullmatch(r"Taskforce2Vessel\d+", home):
                report.error(
                    f"{mission_path.name} [{name}]: shipborne ASW helicopter must reference a valid hostile vessel HomeBase"
                )
            else:
                home_type = sections[home].get("Type", "").strip()
                if home_type not in HELICOPTER_CAPABLE_SURFACE_TYPES:
                    report.error(
                        f"{mission_path.name} [{name}]: HomeBase [{home}] ({home_type}) does not have a FlightDeck"
                    )
            raw_wp = values.get("Waypoints", "").strip()
            if not raw_wp.endswith("|Loop"):
                report.error(
                    f"{mission_path.name} [{name}]: shipborne ASW helicopter must use a closed |Loop patrol"
                )
            allowed_buoys = HELO_SONOBUOY_AMMO.get(unit_type, set())
            for chunk in raw_wp.split("|"):
                if chunk.strip() == "Loop" or "/" not in chunk:
                    continue
                for cmd in chunk.split("/")[1:]:
                    parts = [item.strip() for item in cmd.split(",") if item.strip()]
                    if parts and parts[0] == "AttackAtWaypoint" and len(parts) >= 2:
                        ammo = parts[1]
                        if ammo not in allowed_buoys:
                            report.error(
                                f"{mission_path.name} [{name}]: AttackAtWaypoint ammo {ammo!r} "
                                f"is not carried by {unit_type} ({loadout}); allowed={sorted(allowed_buoys)}"
                            )
            start_pts = nm_positions(values.get("RelativePositionInNM", ""))
            wp_pts = nm_positions(raw_wp)
            heading = as_float(values.get("Heading"))
            if start_pts and wp_pts and heading is not None and math.dist(start_pts[0], wp_pts[0]) > 0.1:
                expected_bearing = math.degrees(
                    math.atan2(wp_pts[0][0] - start_pts[0][0], wp_pts[0][1] - start_pts[0][1])
                ) % 360
                heading_diff = abs((heading % 360 - expected_bearing + 180) % 360 - 180)
                if heading_diff > MAX_INITIAL_HEADING_MISMATCH_DEG:
                    report.error(
                        f"{mission_path.name} [{name}]: helicopter initial Heading={heading:g} "
                        f"differs from initial waypoint bearing {expected_bearing:.0f} by {heading_diff:.0f} deg"
                    )
            if terrain is not None:
                all_entries = [
                    entry for entry in
                    (values.get("RelativePositionInNM", "") + "|" + raw_wp).split("|")
                    if len(entry.split("/")[0].split(",")) >= 3
                ]
                for entry in all_entries:
                    fields = entry.split("/")[0].split(",")
                    east = as_float(fields[0])
                    alt = as_float(fields[1])
                    north = as_float(fields[2])
                    if None in (east, alt, north):
                        continue
                    elevation = lowres_elevation(
                        terrain, map_lat + north / 60, map_lon + east / longitude_scale
                    )
                    if elevation is None or alt < max(0, elevation) * 3.28084 + 300:
                        report.error(
                            f"{mission_path.name} [{name}]: helicopter patrol lacks terrain clearance"
                        )
                        break

    if sub_only:
        player_air = [
            name for name in sections
            if re.fullmatch(r"Taskforce1(?:Aircraft|Helicopter)\d+", name)
        ]
        if player_air:
            report.error(f"{mission_path.name}: submarine-only mission must not have player air units ({player_air})")
        enemy_air = [
            (name, values) for name, values in sections.items()
            if re.fullmatch(r"Taskforce2(?:Aircraft|Helicopter)\d+", name)
        ]
        civ_routes = sorted(
            ((name, values) for name, values in sections.items()
             if re.fullmatch(r"CivilianRoute\d+", name)),
            key=lambda item: int(re.search(r"\d+$", item[0]).group()),
        )
        if not enemy_air and not civ_routes:
            report.error(f"{mission_path.name}: submarine-only mission requires hostile ASW air/helicopter patrols")
        for name, values in enemy_air:
            unit_type = values.get("Type", "").strip()
            loadout = values.get("LoadoutVariant", "").strip()
            if unit_type not in ASW_AIRCRAFT_TYPES:
                report.error(
                    f"{mission_path.name} [{name}]: submarine-only mission enemy air must be ASW-only; found {unit_type!r}"
                )
            if not loadout.startswith("ASW"):
                report.error(
                    f"{mission_path.name} [{name}]: hostile ASW flight must use an ASW loadout; found {loadout!r}"
                )
        check_enemy_helicopters()
        mission_number = as_int(mission_path.name[:2], 0)
        if mission_number in ENEMY_AIRBASE_MISSIONS:
            check_military_civilian_routes(
                mission_path, sections, mission_number, anchor[0], map_lat, map_lon,
                longitude_scale, terrain, report, asw_only=True,
            )
        return

    check_enemy_helicopters()
    has_enemy_sub = any(re.fullmatch(r"Taskforce2Submarine\d+", name) for name in sections)
    if has_enemy_sub:
        has_sonar_cycling_escort = any(
            re.fullmatch(r"Taskforce2Vessel\d+", name)
            and "Sonar_On" in values.get("Waypoints", "")
            and "Sonar_Off" in values.get("Waypoints", "")
            for name, values in sections.items()
        )
        if not has_sonar_cycling_escort:
            report.error(
                f"{mission_path.name}: surface mission with hostile submarines must have at least one ASW escort cycling Sonar_On/Sonar_Off"
            )

    player_aircraft = [
        (name, values) for name, values in sections.items()
        if re.fullmatch(r"Taskforce1Aircraft\d+", name)
        and values.get("TaskForceModeAirTaskingRole")
    ]
    mission_number = as_int(mission_path.name[:2], 0)
    if mission_number >= 2:
        roles = Counter(values.get("TaskForceModeAirTaskingRole", "")
                        for _, values in player_aircraft)
        if roles != Counter({"CAP": 2, "Recon": 1}):
            report.error(f"{mission_path.name}: expected two player CAP slots and one Recon slot")
        expected_slots = {
            "Taskforce1Aircraft1": ("CAP", "1"),
            "Taskforce1Aircraft2": ("CAP", "1"),
            "Taskforce1Aircraft3": ("Recon", "1"),
        }
        for name, (role, slot) in expected_slots.items():
            values = sections.get(name, {})
            if (values.get("TaskForceModeAirTaskingRole") != role
                    or values.get("TaskForceModeAirTaskingSlot") != slot):
                report.error(f"{mission_path.name} [{name}]: incorrect player Air Tasking role or slot")
        for name, values in player_aircraft:
            if values.get("RadarsActive", "").casefold() != "false":
                report.error(f"{mission_path.name} [{name}]: player Air Tasking aircraft must start with RadarsActive=False")
            positions = nm_positions(values.get("RelativePositionInNM", ""))
            if len(positions) != 1:
                report.error(f"{mission_path.name} [{name}]: player Air Tasking aircraft needs a fixed start position")
                continue
            position = positions[0]
            distance = math.dist(position, anchor[0])
            if not 15.0 <= distance <= 55.0:
                report.error(f"{mission_path.name} [{name}]: player Air Tasking aircraft must start 15-55 NM from the fleet anchor")
            if terrain is not None:
                fields = values.get("RelativePositionInNM", "").split(",")
                altitude = as_float(fields[1]) if len(fields) >= 3 else None
                elevation = lowres_elevation(terrain, map_lat + position[1] / 60, map_lon + position[0] / longitude_scale)
                if altitude is None or elevation is None or altitude < max(0, elevation) * 3.28084 + 1000:
                    report.error(f"{mission_path.name} [{name}]: player Air Tasking aircraft lacks terrain clearance")

    if mission_number == 10:
        check_mission10_cvbg_air_operations(
            mission_path,
            sections,
            zone_lat,
            zone_lon,
            width,
            height,
            map_lat,
            map_lon,
            longitude_scale,
            terrain,
            report,
        )
        return

    awacs = sorted(
        [(name, values) for name, values in sections.items()
         if re.fullmatch(r"Taskforce2Aircraft\d+", name)
         and values.get("Type") == "plaaf_kj100a"],
        key=lambda item: int(re.search(r"\d+$", item[0]).group()),
    )
    escorts = [values for name, values in sections.items()
               if re.fullmatch(r"Taskforce2Vessel\d+", name)
               and values.get("Type") == AWACS_ESCORT_TYPE_ID]
    if len(awacs) != 1 or len(escorts) != 1:
        report.error(
            f"{mission_path.name}: expected one AWACS patrol and one Type 052B escort"
        )
    else:
        escort = escorts[0]
        ship = nm_positions(escort.get("RelativePositionInNM", ""))
        escort_waypoint_text = escort.get("Waypoints", "").strip()
        escort_patrol = nm_positions(escort_waypoint_text)
        route = [*ship, *escort_patrol]
        route_length = sum(math.dist(start, end) for start, end in zip(route, route[1:]))
        is_loop = escort_waypoint_text.endswith("|Loop")
        valid_route = (
            len(escort_patrol) >= 3 and is_loop
        ) or (
            len(escort_patrol) >= 1 and not is_loop and route_length >= 10.0
        )
        if (not ship or escort.get("RadarsActive") != "False"
                or escort.get("WeaponStatus") != "Free"
                or not valid_route
                or as_float(escort.get("Telegraph", "")) is None
                or as_float(escort.get("Telegraph", "")) <= 0):
            report.error(f"{mission_path.name}: invalid Type 052B air-defense escort route")
        hosts: list[tuple[tuple[float, float], float]] = []
        for host_name, host_values in sections.items():
            if host_values.get("Disabled", "").casefold() == "true":
                continue
            host_type = host_values.get("Type", "")
            umbrella = AWACS_HOST_UMBRELLA_NM.get(host_type)
            if umbrella is None:
                continue
            if re.fullmatch(r"Taskforce2Vessel\d+", host_name):
                host_positions = nm_positions(host_values.get("RelativePositionInNM", ""))
                if host_positions:
                    hosts.append((host_positions[0], umbrella))
            elif re.fullmatch(r"Taskforce2LandUnit\d+", host_name):
                geo = host_values.get("GeoPosition", "").split(",")
                h_lat = as_float(geo[0]) if len(geo) >= 2 else None
                h_lon = as_float(geo[1]) if len(geo) >= 2 else None
                if h_lat is not None and h_lon is not None:
                    hosts.append((((h_lon - map_lon) * longitude_scale, (h_lat - map_lat) * 60), umbrella))
        name, flight = awacs[0]
        patrol = nm_positions(flight.get("RelativePositionInNM", ""))
        patrol += nm_positions(flight.get("Waypoints", ""))
        altitude_fields = [
            entry.split(",")[1] for entry in
            (flight.get("RelativePositionInNM", "") + "|" + flight.get("Waypoints", "")).split("|")
            if len(entry.split(",")) >= 3
        ]
        patrol_altitudes = [as_float(value) for value in altitude_fields]
        if (len(patrol) < 3 or not flight.get("Waypoints", "").endswith("|Loop")
                or len(patrol_altitudes) != len(patrol)
                or any(altitude is None or not 16 <= altitude <= 82000 for altitude in patrol_altitudes)
                or flight.get("UnlimitedFuel") != "False"
                or flight.get("LoadoutVariant") != "Recon"
                or flight.get("Disabled") == "True"
                or flight.get("RadarsActive") != "True"):
            report.error(f"{mission_path.name} [{name}]: invalid active, finite-fuel AWACS patrol")
        else:
            sampled_loop_points: list[tuple[float, float]] = []
            clearance_failed = False
            horizon_failed = False
            terrain_failed = False
            minimum_clearance, maximum_clearance = AWACS_DEPLOYMENT_CLEARANCE_NM
            awacs_heading = as_float(flight.get("Heading"))
            if awacs_heading is not None and math.dist(patrol[0], patrol[1]) > 0.1:
                expected_bearing = math.degrees(
                    math.atan2(patrol[1][0] - patrol[0][0], patrol[1][1] - patrol[0][1])
                ) % 360
                heading_diff = abs((awacs_heading % 360 - expected_bearing + 180) % 360 - 180)
                if heading_diff > MAX_INITIAL_HEADING_MISMATCH_DEG:
                    report.error(
                        f"{mission_path.name} [{name}]: AWACS initial Heading={awacs_heading:g} "
                        f"differs from transit bearing {expected_bearing:.0f} by {heading_diff:.0f} deg"
                    )
            transit_samples = max(1, math.ceil(math.dist(patrol[0], patrol[1])))
            for step in range(transit_samples + 1):
                fraction = step / transit_samples
                east = patrol[0][0] + (patrol[1][0] - patrol[0][0]) * fraction
                north = patrol[0][1] + (patrol[1][1] - patrol[0][1]) * fraction
                sample_alt = patrol_altitudes[0] + (patrol_altitudes[1] - patrol_altitudes[0]) * fraction
                transit_clearance = minimum_distance_to_deployment_zone_nm(
                    zone_lat, zone_lon, width, height,
                    map_lat + north / 60, map_lon + east / longitude_scale,
                )
                if not clearance_failed and (
                    transit_clearance is None or transit_clearance < minimum_clearance or transit_clearance > 260.0
                ):
                    report.error(
                        f"{mission_path.name} [{name}]: AWACS patrol must remain "
                        f"{minimum_clearance:g}-260 NM from the deployment area on transit"
                    )
                    clearance_failed = True
                transit_horizon_nm = 1.23 * (
                    math.sqrt(SHIP_FIRE_CONTROL_MAST_FT) + math.sqrt(sample_alt)
                )
                if not horizon_failed and math.dist((east, north), anchor[0]) <= transit_horizon_nm:
                    report.error(
                        f"{mission_path.name} [{name}]: AWACS patrol enters shipboard "
                        "fire-control radar horizon at mission start"
                    )
                    horizon_failed = True
                if terrain is not None and not terrain_failed:
                    elevation = lowres_elevation(terrain, map_lat + north / 60, map_lon + east / longitude_scale)
                    if elevation is None or sample_alt < max(0, elevation) * 3.28084 + 1000:
                        report.error(f"{mission_path.name} [{name}]: AWACS transit lacks terrain clearance")
                        terrain_failed = True
            loop_patrol = patrol[1:]
            loop_altitudes = patrol_altitudes[1:]
            for (start, end), (start_alt, end_alt) in zip(
                zip(loop_patrol, loop_patrol[1:]),
                zip(loop_altitudes, loop_altitudes[1:]),
            ):
                samples = max(1, math.ceil(math.dist(start, end)))
                for step in range(samples + 1):
                    fraction = step / samples
                    east = start[0] + (end[0] - start[0]) * fraction
                    north = start[1] + (end[1] - start[1]) * fraction
                    sample_alt = start_alt + (end_alt - start_alt) * fraction
                    sampled_loop_points.append((east, north))
                    clearance = minimum_distance_to_deployment_zone_nm(
                        zone_lat, zone_lon, width, height,
                        map_lat + north / 60, map_lon + east / longitude_scale,
                    )
                    if not clearance_failed and (
                        clearance is None or clearance < minimum_clearance
                        or clearance > maximum_clearance
                    ):
                        report.error(
                            f"{mission_path.name} [{name}]: AWACS patrol must remain "
                            f"{minimum_clearance:g}-{maximum_clearance:g} NM from the deployment area"
                        )
                        clearance_failed = True
                    fc_horizon_nm = 1.23 * (
                        math.sqrt(SHIP_FIRE_CONTROL_MAST_FT) + math.sqrt(sample_alt)
                    )
                    if not horizon_failed and math.dist((east, north), anchor[0]) <= fc_horizon_nm:
                        report.error(
                            f"{mission_path.name} [{name}]: AWACS patrol enters shipboard "
                            "fire-control radar horizon at mission start"
                        )
                        horizon_failed = True
                    if terrain is not None and not terrain_failed:
                        elevation = lowres_elevation(terrain, map_lat + north / 60, map_lon + east / longitude_scale)
                        if elevation is None or sample_alt < max(0, elevation) * 3.28084 + 1000:
                            report.error(f"{mission_path.name} [{name}]: AWACS patrol loop lacks terrain clearance")
                            terrain_failed = True
            if not any(
                all(math.dist(point, host_pos) <= umbrella for point in sampled_loop_points)
                for host_pos, umbrella in hosts
            ):
                report.error(
                    f"{mission_path.name} [{name}]: AWACS patrol is not covered by any "
                    "hostile surface or coastal air-defense host"
                )

    if mission_number in ENEMY_AIRBASE_MISSIONS:
        check_military_civilian_routes(
            mission_path, sections, mission_number, anchor[0], map_lat, map_lon,
            longitude_scale, terrain, report, asw_only=False,
        )
        return

    waves = [(values.get("Condition_Condition1_Time", ""),
              [unit.strip() for unit in values.get("Action_Units", "").split(",")
               if unit.strip()])
             for name, values in sections.items()
             if TRIGGER_RE.match(name)
             and values.get("Condition_Condition1_Type") == "Time"
             and values.get("Action_SetEnabledStatus") == "True"]
    staged = {name: values for name, values in sections.items()
              if re.fullmatch(r"Taskforce2Aircraft\d+", name)
              and values.get("Disabled") == "True"
              and values.get("Type") != "plaaf_kj100a"}
    times = [as_int(time, -1) for time, _ in waves]
    bearings: list[float] = []
    altitudes: set[float] = set()
    activated: list[str] = []
    if len(waves) < 2 or len(set(times)) != len(times) or any(time < 0 for time in times):
        report.error(f"{mission_path.name}: staged attack waves need distinct activation times")
    for _, names in waves:
        flight = [name for name in names if name in staged]
        if len(flight) < 2:
            report.error(f"{mission_path.name}: each attack wave must activate at least two aircraft")
        if len(flight) != len(names):
            report.error(f"{mission_path.name}: timed air wave references a non-staged aircraft")
        if len(set(flight)) != len(flight) or any(name in activated for name in flight):
            report.error(f"{mission_path.name}: staged aircraft appear in multiple air waves")
        activated.extend(flight)
        if any(staged[name].get("Type") == "pla_h-6d"
               and staged[name].get("LoadoutVariant") == "AntiShip" for name in flight):
            if not any(staged[name].get("Type") in FIGHTER_COVER_TYPES
                       for name in flight):
                report.error(f"{mission_path.name}: anti-ship bomber wave lacks fighter cover")
        for name in flight:
            unit = staged[name]
            start = nm_positions(unit.get("RelativePositionInNM", ""))
            route = nm_positions(unit.get("Waypoints", ""))
            fields = unit.get("RelativePositionInNM", "").split(",")
            altitude = as_float(fields[1]) if len(fields) >= 3 else None
            if not start or not route or altitude is None:
                report.error(f"{mission_path.name} [{name}]: invalid air-wave position, altitude or route")
                continue
            altitudes.add(altitude)
            bearings.append(math.degrees(math.atan2(start[0][0] - anchor[0][0],
                                                     start[0][1] - anchor[0][1])) % 360)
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
    if set(activated) != set(staged):
        report.error(f"{mission_path.name}: timed waves do not activate every staged attack aircraft")
    if (len(altitudes) < 2 or len(bearings) < 2
            or not any(abs((a - b + 180) % 360 - 180) >= 30
                       for i, a in enumerate(bearings) for b in bearings[i + 1:])):
        report.error(f"{mission_path.name}: air waves require separated bearings and multiple altitude profiles")


def check_mission10_cvbg_air_operations(
    mission_path: Path,
    sections: dict[str, dict[str, str]],
    zone_lat: float,
    zone_lon: float,
    width: float,
    height: float,
    map_lat: float,
    map_lon: float,
    longitude_scale: float,
    terrain: bytes | None,
    report: Report,
) -> None:
    """Validate Mission 10 Soviet Kuznetsov CVBG flight-deck ops and CAP standoff."""
    civ_routes = [
        name for name in sections if re.fullmatch(r"CivilianRoute\d+", name)
    ]
    declared_routes = as_int(sections.get("Mission", {}).get("NumberOfCivilianRoutes"), 0)
    if civ_routes or declared_routes != 0:
        report.error(
            f"{mission_path.name}: Mission 10 CVBG uses autonomous Flight Deck AI and must have "
            f"NumberOfCivilianRoutes=0 and no CivilianRoute sections (declared={declared_routes}, found={len(civ_routes)})"
        )

    carriers = [
        (name, values) for name, values in sections.items()
        if re.fullmatch(r"Taskforce2Vessel\d+", name)
        and values.get("Type") == CVBG_CARRIER_TYPE
    ]
    if len(carriers) != 1:
        report.error(
            f"{mission_path.name}: Mission 10 CVBG requires exactly one {CVBG_CARRIER_TYPE} carrier, "
            f"found {len(carriers)}"
        )
        return

    carrier_name, carrier = carriers[0]
    if carrier.get("VariantReference") != "Variant1" or carrier.get("Nation") != "Soviet":
        report.error(
            f"{mission_path.name} [{carrier_name}]: Kuznetsov carrier must use Variant1 and Nation=Soviet"
        )
    if carrier.get("CustomAirGroup", "").casefold() != "true":
        report.error(
            f"{mission_path.name} [{carrier_name}]: Kuznetsov carrier must set CustomAirGroup=True"
        )
    if carrier.get("FlightDeckAIDisabled", "").casefold() == "true":
        report.error(
            f"{mission_path.name} [{carrier_name}]: Kuznetsov Flight Deck AI must remain enabled at t=0 "
            "(do not set FlightDeckAIDisabled=True)"
        )
    if carrier.get("ExcludeFromAIRadarRoutine", "").casefold() != "true":
        report.error(
            f"{mission_path.name} [{carrier_name}]: Kuznetsov must set ExcludeFromAIRadarRoutine=True"
        )

    hangar_counts = parse_custom_air_group_counts(carrier)
    hangar_squadrons = parse_custom_air_group_squadrons(carrier)
    su33_hangar = hangar_counts.get(CVBG_CAP_AIRCRAFT_TYPE, 0)
    ka27_hangar = hangar_counts.get("wp_ka-27", 0)
    if su33_hangar != CVBG_EXPECTED_SU33_HANGAR:
        report.error(
            f"{mission_path.name} [{carrier_name}]: Kuznetsov hangar must carry {CVBG_EXPECTED_SU33_HANGAR} "
            f"{CVBG_CAP_AIRCRAFT_TYPE} (18 total minus 2 pre-placed CAP), found {su33_hangar}"
        )
    if ka27_hangar != CVBG_EXPECTED_KA27_HANGAR:
        report.error(
            f"{mission_path.name} [{carrier_name}]: Kuznetsov hangar must carry {CVBG_EXPECTED_KA27_HANGAR} "
            f"wp_ka-27 helicopters, found {ka27_hangar}"
        )
    su33_squadrons = set(hangar_squadrons.get(CVBG_CAP_AIRCRAFT_TYPE, {}))
    if not su33_squadrons or not su33_squadrons.issubset(CVBG_SU33_VALID_SQUADRONS):
        report.error(
            f"{mission_path.name} [{carrier_name}]: {CVBG_CAP_AIRCRAFT_TYPE} hangar squadrons must be "
            f"within {sorted(CVBG_SU33_VALID_SQUADRONS)}, found {sorted(su33_squadrons)}"
        )

    declared_tasks = as_int(carrier.get("FlightDeck_ReadyUpTasks"), -1)
    task_keys = sorted(
        (key for key in carrier if re.fullmatch(r"FlightDeck_ReadyUpTask\d+", key)),
        key=lambda key: int(key.replace("FlightDeck_ReadyUpTask", "")),
    )
    if declared_tasks < 2 or declared_tasks != len(task_keys):
        report.error(
            f"{mission_path.name} [{carrier_name}]: FlightDeck_ReadyUpTasks={declared_tasks} "
            f"must match {len(task_keys)} FlightDeck_ReadyUpTaskN entries (>= 2)"
        )
    ready_slots = 0
    has_aa_ready = False
    has_ashm_ready = False
    for key in task_keys:
        parts = [item.strip() for item in carrier[key].split(",")]
        if len(parts) != 5 or not parts[3].isdigit() or not parts[4].isdigit():
            report.error(
                f"{mission_path.name} [{carrier_name}] {key}: expected "
                "unit_id,Squadron,Loadout,Count,SecondsRemaining"
            )
            continue
        unit_id, squadron, loadout, count_str, _ = parts
        count = int(count_str)
        ready_slots += count
        if unit_id == CVBG_CAP_AIRCRAFT_TYPE:
            if squadron not in CVBG_SU33_VALID_SQUADRONS:
                report.error(
                    f"{mission_path.name} [{carrier_name}] {key}: invalid {CVBG_CAP_AIRCRAFT_TYPE} squadron {squadron!r}"
                )
            if loadout not in CVBG_SU33_SAFE_LOADOUTS:
                report.error(
                    f"{mission_path.name} [{carrier_name}] {key}: loadout {loadout!r} is outside safe "
                    f"Workshop intersection {sorted(CVBG_SU33_SAFE_LOADOUTS)}"
                )
            if loadout in CVBG_SU33_AA_LOADOUTS:
                has_aa_ready = True
            if loadout == "AntiShipHeavy":
                has_ashm_ready = True
    if ready_slots > CVBG_KUZNETSOV_DECK_PARK_SLOTS:
        report.error(
            f"{mission_path.name} [{carrier_name}]: ready-up tasks request {ready_slots} aircraft, "
            f"exceeding DeckParkSlots={CVBG_KUZNETSOV_DECK_PARK_SLOTS}"
        )
    if not has_aa_ready or not has_ashm_ready:
        report.error(
            f"{mission_path.name} [{carrier_name}]: FlightDeck_ReadyUpTasks must mix anti-air "
            "(AirToAir/AirToAirLongRange) and AntiShipHeavy Su-33 sorties"
        )

    ammo_cat_count = as_int(carrier.get("FlightDeck_NumberOfAccountableAmmunitionCategories"), 0)
    ammo_cats: dict[str, tuple[int, int]] = {}
    for key, raw in carrier.items():
        if re.fullmatch(r"FlightDeck_AccountableAmmunitionCategory_\d+", key):
            parts = [item.strip() for item in raw.split(",", 1)]
            if len(parts) == 2 and "/" in parts[1]:
                cur_s, max_s = parts[1].split("/", 1)
                if cur_s.strip().isdigit() and max_s.strip().isdigit():
                    ammo_cats[parts[0]] = (int(cur_s.strip()), int(max_s.strip()))
    if ammo_cat_count < 2 or ammo_cat_count != len(ammo_cats):
        report.error(
            f"{mission_path.name} [{carrier_name}]: FlightDeck_NumberOfAccountableAmmunitionCategories "
            f"mismatch (declared={ammo_cat_count}, parsed={len(ammo_cats)})"
        )
    for required_cat in ("SovietAdvancedASM", "AirTorpedo"):
        stock = ammo_cats.get(required_cat)
        if stock is None or stock[0] <= 0 or stock[1] <= 0:
            report.error(
                f"{mission_path.name} [{carrier_name}]: missing positive accountable ammunition category {required_cat!r}"
            )

    placed_aircraft = sorted(
        (
            (name, values) for name, values in sections.items()
            if re.fullmatch(r"Taskforce2Aircraft\d+", name)
        ),
        key=lambda item: int(re.search(r"\d+$", item[0]).group()),
    )
    if len(placed_aircraft) != CVBG_EXPECTED_SU33_PLACED:
        report.error(
            f"{mission_path.name}: expected {CVBG_EXPECTED_SU33_PLACED} pre-placed {CVBG_CAP_AIRCRAFT_TYPE} CAP "
            f"aircraft, found {len(placed_aircraft)}"
        )
    su33_placed = sum(1 for _, values in placed_aircraft if values.get("Type") == CVBG_CAP_AIRCRAFT_TYPE)
    if su33_hangar + su33_placed != CVBG_EXPECTED_SU33_TOTAL:
        report.error(
            f"{mission_path.name}: total Su-33 count (hangar {su33_hangar} + placed {su33_placed}) "
            f"must equal {CVBG_EXPECTED_SU33_TOTAL}"
        )
    peak_capacity = su33_hangar + su33_placed + ka27_hangar
    if peak_capacity > CVBG_KUZNETSOV_AIRCRAFT_CAPACITY:
        report.error(
            f"{mission_path.name} [{carrier_name}]: peak recovered aircraft ({peak_capacity}) "
            f"exceeds AircraftCapacity={CVBG_KUZNETSOV_AIRCRAFT_CAPACITY}"
        )

    for name, flight in placed_aircraft:
        if flight.get("Type") != CVBG_CAP_AIRCRAFT_TYPE:
            report.error(
                f"{mission_path.name} [{name}]: Mission 10 pre-placed hostile aircraft must be "
                f"{CVBG_CAP_AIRCRAFT_TYPE}, found {flight.get('Type', '')!r}"
            )
            continue
        if flight.get("SquadronReference") not in CVBG_SU33_VALID_SQUADRONS:
            report.error(
                f"{mission_path.name} [{name}]: invalid {CVBG_CAP_AIRCRAFT_TYPE} SquadronReference "
                f"{flight.get('SquadronReference', '')!r}"
            )
        if flight.get("LoadoutVariant") != "AirToAir":
            report.error(
                f"{mission_path.name} [{name}]: pre-placed Su-33 CAP must use LoadoutVariant=AirToAir"
            )
        if flight.get("HomeBase") != carrier_name:
            report.error(
                f"{mission_path.name} [{name}]: pre-placed Su-33 CAP must set HomeBase={carrier_name}"
            )
        if (
            flight.get("UnlimitedFuel") != "False"
            or flight.get("Disabled") == "True"
            or flight.get("RadarsActive") != "True"
        ):
            report.error(
                f"{mission_path.name} [{name}]: pre-placed Su-33 CAP must be active, finite-fuel, and RadarsActive=True"
            )
        raw_wp = flight.get("Waypoints", "").strip()
        patrol = nm_positions(flight.get("RelativePositionInNM", "")) + nm_positions(raw_wp)
        alt_fields = [
            entry.split(",")[1] for entry in
            (flight.get("RelativePositionInNM", "") + "|" + raw_wp).split("|")
            if len(entry.split(",")) >= 3
        ]
        altitudes = [as_float(val) for val in alt_fields]
        if (
            len(patrol) < 4
            or not raw_wp.endswith("|Loop")
            or len(altitudes) != len(patrol)
            or any(alt is None or not 16 <= alt <= 82000 for alt in altitudes)
        ):
            report.error(
                f"{mission_path.name} [{name}]: pre-placed Su-33 CAP must use a closed |Loop orbit with valid altitudes"
            )
            continue
        cap_heading = as_float(flight.get("Heading"))
        if cap_heading is not None and math.dist(patrol[0], patrol[1]) > 0.1:
            expected_bearing = math.degrees(
                math.atan2(patrol[1][0] - patrol[0][0], patrol[1][1] - patrol[0][1])
            ) % 360
            heading_diff = abs((cap_heading % 360 - expected_bearing + 180) % 360 - 180)
            if heading_diff > MAX_INITIAL_HEADING_MISMATCH_DEG:
                report.error(
                    f"{mission_path.name} [{name}]: CAP initial Heading={cap_heading:g} "
                    f"differs from WP1 bearing {expected_bearing:.0f} by {heading_diff:.0f} deg"
                )
        legs = list(zip(patrol, patrol[1:]))
        alt_legs = list(zip(altitudes, altitudes[1:]))
        if len(patrol) >= 3 and math.dist(patrol[-1], patrol[1]) > 0.1:
            legs.append((patrol[-1], patrol[1]))
            alt_legs.append((altitudes[-1], altitudes[1]))
        standoff_failed = False
        terrain_failed = False
        for (start, end), (start_alt, end_alt) in zip(legs, alt_legs):
            samples = max(1, math.ceil(math.dist(start, end)))
            for step in range(samples + 1):
                fraction = step / samples
                east = start[0] + (end[0] - start[0]) * fraction
                north = start[1] + (end[1] - start[1]) * fraction
                sample_alt = start_alt + (end_alt - start_alt) * fraction
                clearance = minimum_distance_to_deployment_zone_nm(
                    zone_lat, zone_lon, width, height,
                    map_lat + north / 60, map_lon + east / longitude_scale,
                )
                if not standoff_failed and (clearance is None or clearance < CVBG_CAP_MIN_CLEARANCE_NM):
                    report.error(
                        f"{mission_path.name} [{name}]: Su-33 CAP orbit passes within "
                        f"{0.0 if clearance is None else clearance:.1f} NM of Zone_Deployment; "
                        f"minimum standoff is {CVBG_CAP_MIN_CLEARANCE_NM:g} NM"
                    )
                    standoff_failed = True
                if terrain is not None and not terrain_failed:
                    elevation = lowres_elevation(
                        terrain, map_lat + north / 60, map_lon + east / longitude_scale
                    )
                    if elevation is None or sample_alt < max(0, elevation) * 3.28084 + 1000:
                        report.error(
                            f"{mission_path.name} [{name}]: Su-33 CAP orbit lacks terrain clearance"
                        )
                        terrain_failed = True

    has_picket_surface_search = any(
        re.fullmatch(r"Taskforce2Vessel\d+", name)
        and "SurfaceSearch_On" in values.get("Waypoints", "")
        and "SurfaceSearch_Off" in values.get("Waypoints", "")
        for name, values in sections.items()
    )
    if not has_picket_surface_search:
        report.error(
            f"{mission_path.name}: Mission 10 forward picket must cycle SurfaceSearch_On and SurfaceSearch_Off"
        )


def check_military_civilian_routes(
    mission_path: Path,
    sections: dict[str, dict[str, str]],
    mission_number: int,
    anchor: tuple[float, float],
    map_lat: float,
    map_lon: float,
    longitude_scale: float,
    terrain: bytes | None,
    report: Report,
    *,
    asw_only: bool,
) -> None:
    routes = sorted(
        ((name, values) for name, values in sections.items()
         if re.fullmatch(r"CivilianRoute\d+", name)),
        key=lambda item: int(re.search(r"\d+$", item[0]).group()),
    )
    declared = as_int(sections.get("Mission", {}).get("NumberOfCivilianRoutes"), -1)
    if declared != len(routes):
        report.error(
            f"{mission_path.name}: NumberOfCivilianRoutes={declared}, but found {len(routes)} routes"
        )
    if not routes:
        report.error(f"{mission_path.name}: enemy airbase missions require military CivilianRoutes")
        return

    airbases = [
        name for name, values in sections.items()
        if re.fullmatch(r"Taskforce2LandUnit\d+", name)
        and values.get("Type") == ENEMY_AIRBASE_TYPE
    ]
    if len(airbases) != 1:
        report.error(f"{mission_path.name}: expected one enemy airbase for CivilianRoutes")
        return
    airbase_name = airbases[0]
    airbase = sections[airbase_name]
    airbase_nm: tuple[float, float] | None = None
    ab_geo = airbase.get("GeoPosition", "").split(",")
    if len(ab_geo) >= 2:
        ab_lat, ab_lon = as_float(ab_geo[0]), as_float(ab_geo[1])
        if ab_lat is not None and ab_lon is not None:
            airbase_nm = ((ab_lon - map_lon) * longitude_scale, (ab_lat - map_lat) * 60.0)
    stock = parse_custom_air_group_counts(airbase)
    demanded: dict[str, int] = {}
    by_time: dict[int, list[tuple[str, dict[str, str]]]] = defaultdict(list)
    bearings: list[float] = []
    altitudes: set[float] = set()

    for name, values in routes:
        location = f"{mission_path.name} [{name}]"
        if values.get("Taskforce") != "Taskforce2":
            report.error(f"{location}: military CivilianRoute must use Taskforce2")
        if values.get("UnitType") != "Aircraft":
            report.error(f"{location}: UnitType must be Aircraft")
        if values.get("SpawnFrom") != airbase_name or values.get("DespawnAt") != airbase_name:
            report.error(f"{location}: SpawnFrom/DespawnAt must reference {airbase_name}")
        allowed = [item.strip() for item in values.get("AllowedUnits", "").split(",") if item.strip()]
        for unit in allowed:
            if unit in VERY_LARGE_AIRCRAFT:
                report.error(
                    f"{location}: Size=VeryLarge aircraft {unit!r} cannot operate from {ENEMY_AIRBASE_TYPE}"
                )
        if not allowed or any(unit not in MILITARY_CIVROUTE_AIRCRAFT for unit in allowed):
            report.error(f"{location}: AllowedUnits must be military combat/ASW types only")
        if asw_only and any(unit not in ASW_AIRCRAFT_TYPES for unit in allowed):
            report.error(f"{location}: submarine-only CivilianRoute must launch ASW aircraft only")
        loadouts = [item.strip() for item in values.get("AllowedLoadouts", "").split(",") if item.strip()]
        if asw_only and not all(loadout.startswith("ASW") for loadout in loadouts):
            report.error(f"{location}: ASW CivilianRoute must use ASW loadouts")
        max_units = as_int(values.get("MaxUnits"), 0)
        if max_units <= 0:
            report.error(f"{location}: MaxUnits must be positive")
        for unit in allowed:
            demanded[unit] = demanded.get(unit, 0) + max_units
        start_time = as_int(values.get("StartTime"), -1)
        if start_time < 0:
            report.error(f"{location}: StartTime must be non-negative")
        spawn_interval = values.get("SpawnInterval", "").strip()
        interval_parts = [part.strip() for part in spawn_interval.split(",")]
        if (
            len(interval_parts) != 2
            or as_int(interval_parts[0], 0) <= 0
            or as_int(interval_parts[1], 0) <= 0
            or as_int(interval_parts[0], 0) > as_int(interval_parts[1], 0)
        ):
            report.error(
                f"{location}: SpawnInterval must be a positive min,max pair (found {spawn_interval!r})"
            )
        by_time.setdefault(start_time, []).append((name, values))
        raw_wp = values.get("Waypoints", "")
        if any(chunk.strip() == "Loop" for chunk in raw_wp.split("|")):
            report.error(f"{location}: CivilianRoute must not use |Loop")
        points = nm_positions(raw_wp)
        if len(points) < 2:
            report.error(f"{location}: CivilianRoute needs at least two waypoints")
            continue
        weapons_wp = as_int(values.get("EnableWeaponsAtWaypoint"), -1)
        if not (1 <= weapons_wp < len(points)):
            report.error(
                f"{location}: EnableWeaponsAtWaypoint={values.get('EnableWeaponsAtWaypoint', '')!r} "
                f"must be within 1..{len(points) - 1}"
            )
        wp_chunks = [chunk.strip() for chunk in raw_wp.split("|") if chunk.strip() and chunk.strip() != "Loop"]
        wp_altitudes: list[float] = []
        for chunk in wp_chunks:
            fields = chunk.split("/")[0].split(",")
            alt = as_float(fields[1]) if len(fields) >= 3 else None
            if alt is not None:
                wp_altitudes.append(alt)
        if len(wp_altitudes) != len(points):
            report.error(f"{location}: every CivilianRoute waypoint needs an altitude")
            continue
        altitudes.add(wp_altitudes[1] if len(wp_altitudes) >= 3 else wp_altitudes[0])
        if airbase_nm is not None:
            climb_dist = math.dist(airbase_nm, points[0])
            base_to_anchor = math.dist(airbase_nm, anchor)
            if climb_dist < 5.0 or climb_dist > 40.0 or climb_dist >= base_to_anchor:
                report.error(
                    f"{location}: WP1 climb-out distance {climb_dist:.1f} NM from airbase is out of bounds "
                    f"(expected 5..40 NM and closer than player anchor at {base_to_anchor:.1f} NM)"
                )
        bearing_point = points[1] if len(points) >= 3 else points[0]
        bearings.append(
            math.degrees(math.atan2(bearing_point[0] - anchor[0], bearing_point[1] - anchor[1])) % 360
        )
        if len(points) >= 3:
            if math.dist(points[2], anchor) >= math.dist(points[1], anchor):
                report.error(f"{location}: air-wave route does not approach the player")
        elif math.dist(points[1], anchor) >= math.dist(points[0], anchor):
            report.error(f"{location}: air-wave route does not approach the player")
        if terrain is not None:
            legs: list[tuple[tuple[float, float], tuple[float, float], float]] = []
            if airbase_nm is not None:
                legs.append((airbase_nm, points[0], wp_altitudes[0]))
            for idx in range(len(points) - 1):
                legs.append((points[idx], points[idx + 1], min(wp_altitudes[idx], wp_altitudes[idx + 1])))
            if airbase_nm is not None:
                legs.append((points[-1], airbase_nm, wp_altitudes[-1]))
            lacks_clearance = False
            for p_start, p_end, leg_alt in legs:
                samples = max(1, math.ceil(math.dist(p_start, p_end) / 2))
                for step in range(samples + 1):
                    fraction = step / samples
                    east = p_start[0] + (p_end[0] - p_start[0]) * fraction
                    north = p_start[1] + (p_end[1] - p_start[1]) * fraction
                    elevation = lowres_elevation(
                        terrain, map_lat + north / 60, map_lon + east / longitude_scale
                    )
                    if elevation is None or leg_alt < elevation * 3.28084 + 1000:
                        report.error(f"{location}: air-wave route lacks terrain clearance")
                        lacks_clearance = True
                        break
                if lacks_clearance:
                    break

    for unit_type, count in demanded.items():
        if stock.get(unit_type, 0) < count:
            report.error(
                f"{mission_path.name}: airbase CustomAirGroup understocks {unit_type} "
                f"(need {count}, have {stock.get(unit_type, 0)})"
            )

    if not asw_only:
        times = sorted(by_time)
        if len(times) < 2:
            report.error(f"{mission_path.name}: airbase CivilianRoutes need at least two distinct StartTimes")
        for start_time, group in by_time.items():
            total = sum(as_int(values.get("MaxUnits"), 0) for _, values in group)
            if total < 2:
                report.error(
                    f"{mission_path.name}: CivilianRoute wave at t={start_time} must launch at least two aircraft"
                )
            has_bomber = any(
                "pla_h-6d" in values.get("AllowedUnits", "")
                and "AntiShip" in values.get("AllowedLoadouts", "")
                for _, values in group
            )
            has_fighter = any(
                any(fighter in values.get("AllowedUnits", "") for fighter in FIGHTER_COVER_TYPES)
                for _, values in group
            )
            if has_bomber and not has_fighter:
                report.error(f"{mission_path.name}: anti-ship bomber CivilianRoute wave lacks fighter cover")
        if (len(altitudes) < 2 or len(bearings) < 2
                or not any(abs((a - b + 180) % 360 - 180) >= 30
                           for i, a in enumerate(bearings) for b in bearings[i + 1:])):
            report.error(
                f"{mission_path.name}: air waves require separated bearings and multiple altitude profiles"
            )


def check_waypoint_commands_and_heading(
    mission_path: Path,
    section_name: str,
    values: dict[str, str],
    report: Report,
) -> None:
    raw_waypoints = values.get("Waypoints", "").strip()
    unit_type = values.get("Type", "").strip()
    seen_sensor_tokens: set[str] = set()
    seen_telegraphs: list[int] = []
    init_telegraph = as_int(values.get("Telegraph"), -1)
    if init_telegraph >= 0:
        seen_telegraphs.append(init_telegraph)
    if raw_waypoints:
        for chunk in raw_waypoints.split("|"):
            if chunk.strip() == "Loop" or "/" not in chunk:
                continue
            for cmd in chunk.split("/")[1:]:
                parts = [item.strip() for item in cmd.split(",") if item.strip()]
                if parts and parts[0] == "SetTelegraph" and len(parts) == 2 and parts[1] in {"1", "2", "3", "4", "5"}:
                    seen_telegraphs.append(int(parts[1]))
                    continue
                if not parts or parts[0] != "SetSensors" or len(parts) < 2 or any(
                    token not in VALID_SET_SENSORS_TOKENS for token in parts[1:]
                ):
                    report.error(
                        f"{mission_path.name} [{section_name}]: invalid waypoint command {cmd!r}"
                    )
                else:
                    seen_sensor_tokens.update(parts[1:])

    towed_deployed = values.get("TowedArrayDeployed", "").casefold() == "true"
    has_towed_tokens = "Towed_On" in seen_sensor_tokens or "Towed_Off" in seen_sensor_tokens

    if re.fullmatch(r"Taskforce2Vessel\d+", section_name):
        if unit_type and unit_type not in TOWED_SONAR_SURFACE_TYPES:
            if towed_deployed or has_towed_tokens:
                report.error(
                    f"{mission_path.name} [{section_name}]: {unit_type} has no towed sonar array; "
                    "must not set TowedArrayDeployed=True or use Towed_On/Towed_Off"
                )
        if ("Sonar_On" in seen_sensor_tokens) != ("Sonar_Off" in seen_sensor_tokens):
            report.error(
                f"{mission_path.name} [{section_name}]: hostile vessel sonar commands must cycle both Sonar_On and Sonar_Off"
            )
        if ("Towed_On" in seen_sensor_tokens) != ("Towed_Off" in seen_sensor_tokens):
            report.error(
                f"{mission_path.name} [{section_name}]: hostile vessel towed-array commands must cycle both Towed_On and Towed_Off"
            )
        if is_submarine_only_mission(mission_path):
            if "Sonar_On" not in seen_sensor_tokens or "Sonar_Off" not in seen_sensor_tokens:
                report.error(
                    f"{mission_path.name} [{section_name}]: submarine-only hostile vessel must cycle Sonar_On and Sonar_Off"
                )
            if unit_type in TOWED_SONAR_SURFACE_TYPES:
                if "Towed_On" not in seen_sensor_tokens or "Towed_Off" not in seen_sensor_tokens:
                    report.error(
                        f"{mission_path.name} [{section_name}]: towed-array hostile vessel must cycle Towed_On and Towed_Off"
                    )

    if re.fullmatch(r"Taskforce2Submarine\d+", section_name):
        wp_pts_check = nm_positions(raw_waypoints)
        if not raw_waypoints.endswith("|Loop") or len(wp_pts_check) < 3:
            report.error(
                f"{mission_path.name} [{section_name}]: hostile submarine must use a closed |Loop patrol with at least 3 waypoints"
            )
        if "SurfaceSearch_On" not in seen_sensor_tokens or "SurfaceSearch_Off" not in seen_sensor_tokens:
            report.error(
                f"{mission_path.name} [{section_name}]: hostile submarine must cycle SurfaceSearch_On and SurfaceSearch_Off"
            )
        if "Sonar_On" not in seen_sensor_tokens or "Sonar_Off" not in seen_sensor_tokens:
            report.error(
                f"{mission_path.name} [{section_name}]: hostile submarine must cycle Sonar_On and Sonar_Off"
            )
        if unit_type in TOWED_SONAR_SUBMARINE_TYPES:
            if not towed_deployed:
                report.error(
                    f"{mission_path.name} [{section_name}]: towed-array submarine {unit_type} must set TowedArrayDeployed=True"
                )
            if "Towed_On" not in seen_sensor_tokens or "Towed_Off" not in seen_sensor_tokens:
                report.error(
                    f"{mission_path.name} [{section_name}]: towed-array submarine {unit_type} must cycle Towed_On and Towed_Off"
                )
            if any(t < 1 for t in seen_telegraphs):
                report.error(
                    f"{mission_path.name} [{section_name}]: towed-array submarine {unit_type} must maintain Telegraph >= 1 (MinDeploySpeed)"
                )
        elif unit_type:
            if towed_deployed or has_towed_tokens:
                report.error(
                    f"{mission_path.name} [{section_name}]: {unit_type} has no towed sonar array; "
                    "must not set TowedArrayDeployed=True or use Towed_On/Towed_Off"
                )
        if unit_type == "wp_ss_kilo":
            if init_telegraph < 1 or any(t > 2 for t in seen_telegraphs):
                report.error(
                    f"{mission_path.name} [{section_name}]: diesel-electric wp_ss_kilo must maintain stealth Telegraph 1-2"
                )

    start_pts = nm_positions(values.get("RelativePositionInNM", ""))
    wp_pts = nm_positions(raw_waypoints)
    heading = as_float(values.get("Heading"))
    if start_pts and wp_pts and heading is not None and math.dist(start_pts[0], wp_pts[0]) > 0.1:
        expected_bearing = math.degrees(
            math.atan2(wp_pts[0][0] - start_pts[0][0], wp_pts[0][1] - start_pts[0][1])
        ) % 360
        heading_diff = abs((heading % 360 - expected_bearing + 180) % 360 - 180)
        if heading_diff > MAX_INITIAL_HEADING_MISMATCH_DEG:
            report.error(
                f"{mission_path.name} [{section_name}]: initial Heading={heading:g} "
                f"differs from initial waypoint bearing {expected_bearing:.0f} by {heading_diff:.0f} deg"
            )


def check_surface_terrain(
    mission_path: Path,
    sections: dict[str, dict[str, str]],
    terrain: bytes | None,
    report: Report,
    hires_terrain: HighResTerrain | None = None,
) -> None:
    if terrain is None and (hires_terrain is None or not hires_terrain.available):
        return
    environment = sections.get("Environment", {})
    center_lat = as_float(environment.get("MapCenterLatitude"))
    center_lon = as_float(environment.get("MapCenterLongitude"))
    if center_lat is None or center_lon is None:
        report.error(f"{mission_path.name}: terrain validation requires a map center")
        return
    longitude_scale = 60 * math.cos(math.radians(center_lat))
    for section_name, values in sections.items():
        if re.fullmatch(r"Taskforce[12]Submarine\d+", section_name):
            check_waypoint_commands_and_heading(mission_path, section_name, values, report)
            positions = nm_positions(values.get("RelativePositionInNM", ""))
            positions += nm_positions(values.get("Waypoints", ""))
            if len(positions) < 2:
                report.error(f"{mission_path.name} [{section_name}]: missing submarine start or route")
                continue
            sub_segments = list(zip(positions, positions[1:]))
            if values.get("Waypoints", "").strip().endswith("|Loop") and len(positions) > 2:
                sub_segments.append((positions[-1], positions[1]))
            for start, end in sub_segments:
                samples = max(1, math.ceil(math.dist(start, end) * 2))
                for step in range(samples + 1):
                    fraction = step / samples
                    east = start[0] + (end[0] - start[0]) * fraction
                    north = start[1] + (end[1] - start[1]) * fraction
                    lat = center_lat + north / 60
                    lon = center_lon + east / longitude_scale
                    if terrain is not None:
                        elevation = lowres_elevation(terrain, lat, lon)
                        if elevation is None or elevation > -20:
                            report.error(
                                f"{mission_path.name} [{section_name}]: submarine route samples "
                                f"outside terrain or water shallower than 20 m ({elevation})"
                            )
                            break
                    if hires_terrain is not None and hires_terrain.available:
                        hr_elevation = hires_terrain.elevation(lat, lon)
                        if hr_elevation is None or hr_elevation > -20:
                            report.error(
                                f"{mission_path.name} [{section_name}]: submarine route samples "
                                f"high-res water shallower than 20 m ({hr_elevation})"
                            )
                            break
        elif re.fullmatch(r"NeutralBiologic\d+", section_name):
            bio_type = values.get("Type", "").strip()
            if bio_type not in VALID_BIOLOGIC_TYPES:
                report.error(
                    f"{mission_path.name} [{section_name}]: invalid biologic species {bio_type!r}; "
                    f"expected one of {sorted(VALID_BIOLOGIC_TYPES)}"
                )
            bio_positions = nm_positions(values.get("RelativePositionInNM", ""))
            if not bio_positions:
                report.error(
                    f"{mission_path.name} [{section_name}]: missing or invalid RelativePositionInNM for biologic"
                )
                continue
            east, north = bio_positions[0]
            lat = center_lat + north / 60
            lon = center_lon + east / longitude_scale
            if terrain is not None:
                elevation = lowres_elevation(terrain, lat, lon)
                if elevation is None or elevation > -20:
                    report.error(
                        f"{mission_path.name} [{section_name}]: biologic position samples "
                        f"outside terrain or water shallower than 20 m ({elevation})"
                    )
            if hires_terrain is not None and hires_terrain.available:
                hr_elevation = hires_terrain.elevation(lat, lon)
                if hr_elevation is None or hr_elevation > -20:
                    report.error(
                        f"{mission_path.name} [{section_name}]: biologic position samples "
                        f"high-res water shallower than 20 m ({hr_elevation})"
                    )
        elif re.fullmatch(r"(?:Taskforce[12]|Neutral)Vessel\d+", section_name):
            check_waypoint_commands_and_heading(mission_path, section_name, values, report)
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

            min_hires_shore = (
                MIN_HIRES_ANCHOR_SHORE_CLEARANCE_NM
                if section_name == "Taskforce1Vessel1"
                else MIN_HIRES_SURFACE_SHORE_CLEARANCE_NM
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
                    location = f"{mission_path.name} [{section_name}] {field} point {index}"
                    if terrain is not None:
                        elevation = lowres_elevation(terrain, latitude, longitude)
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
                        clearance = lowres_land_clearance_nm(terrain, latitude, longitude)
                        if clearance < MIN_SURFACE_SHORE_CLEARANCE_NM:
                            report.error(
                                f"{location}: only {clearance:.1f} NM from a land cell; "
                                f"minimum is {MIN_SURFACE_SHORE_CLEARANCE_NM:g} NM"
                            )
                    if hires_terrain is not None and hires_terrain.available:
                        hr_elev = hires_terrain.elevation(latitude, longitude)
                        if hr_elev is None or hr_elev >= 0:
                            report.error(
                                f"{location}: vessel position samples high-res land at {hr_elev} m"
                            )
                        elif hr_elev > -MIN_HIRES_SURFACE_WATER_DEPTH_M:
                            report.error(
                                f"{location}: high-res water is shallower than "
                                f"{MIN_HIRES_SURFACE_WATER_DEPTH_M:g} m ({hr_elev} m)"
                            )
                        hr_clr = hires_terrain.land_clearance_nm(latitude, longitude, min_hires_shore + 0.5)
                        if hr_clr < min_hires_shore:
                            report.error(
                                f"{location}: only {hr_clr:.1f} NM from high-res land; "
                                f"minimum is {min_hires_shore:g} NM"
                            )

            segments = list(zip(route_positions, route_positions[1:]))
            is_loop_closed = values.get("Waypoints", "").strip().endswith("|Loop") and len(route_positions) > 1
            for index, (start, end) in enumerate(segments, start=1):
                samples = max(1, math.ceil(math.dist(start, end) / SURFACE_ROUTE_SAMPLE_NM))
                for step in range(samples + 1):
                    fraction = step / samples
                    east = start[0] + (end[0] - start[0]) * fraction
                    north = start[1] + (end[1] - start[1]) * fraction
                    lat = center_lat + north / 60
                    lon = center_lon + east / longitude_scale
                    if terrain is not None:
                        elevation = lowres_elevation(terrain, lat, lon)
                        if elevation is None or elevation > -MIN_SURFACE_WATER_DEPTH_M:
                            report.error(
                                f"{mission_path.name} [{section_name}]: route leg {index} "
                                f"has less than {MIN_SURFACE_WATER_DEPTH_M:g} m water clearance "
                                f"({elevation} m)"
                            )
                            break
                        clearance = lowres_land_clearance_nm(terrain, lat, lon)
                        if clearance < MIN_SURFACE_SHORE_CLEARANCE_NM:
                            report.error(
                                f"{mission_path.name} [{section_name}]: route leg {index} "
                                f"passes within {clearance:.1f} NM of land; "
                                f"minimum is {MIN_SURFACE_SHORE_CLEARANCE_NM:g} NM"
                            )
                            break
                    if hires_terrain is not None and hires_terrain.available:
                        hr_elev = hires_terrain.elevation(lat, lon)
                        if hr_elev is None or hr_elev > -MIN_HIRES_SURFACE_WATER_DEPTH_M:
                            report.error(
                                f"{mission_path.name} [{section_name}]: route leg {index} "
                                f"has less than {MIN_HIRES_SURFACE_WATER_DEPTH_M:g} m high-res water clearance "
                                f"({hr_elev} m)"
                            )
                            break
                if hires_terrain is not None and hires_terrain.available:
                    shore_samples = max(1, math.ceil(math.dist(start, end)))
                    for step in range(shore_samples + 1):
                        fraction = step / shore_samples
                        east = start[0] + (end[0] - start[0]) * fraction
                        north = start[1] + (end[1] - start[1]) * fraction
                        hr_clr = hires_terrain.land_clearance_nm(
                            center_lat + north / 60,
                            center_lon + east / longitude_scale,
                            min_hires_shore + 0.5,
                        )
                        if hr_clr < min_hires_shore:
                            report.error(
                                f"{mission_path.name} [{section_name}]: route leg {index} "
                                f"passes within {hr_clr:.1f} NM of high-res land; "
                                f"minimum is {min_hires_shore:g} NM"
                            )
                            break
            if is_loop_closed:
                first, last = route_positions[1], route_positions[-1]
                samples = max(1, math.ceil(math.dist(last, first) / SURFACE_ROUTE_SAMPLE_NM))
                for step in range(samples + 1):
                    fraction = step / samples
                    east = last[0] + (first[0] - last[0]) * fraction
                    north = last[1] + (first[1] - last[1]) * fraction
                    lat = center_lat + north / 60
                    lon = center_lon + east / longitude_scale
                    if terrain is not None:
                        elevation = lowres_elevation(terrain, lat, lon)
                        if elevation is None or elevation > -MIN_SURFACE_WATER_DEPTH_M:
                            report.error(
                                f"{mission_path.name} [{section_name}]: patrol loop has less than "
                                f"{MIN_SURFACE_WATER_DEPTH_M:g} m water clearance ({elevation} m)"
                            )
                            break
                        clearance = lowres_land_clearance_nm(terrain, lat, lon)
                        if clearance < MIN_SURFACE_SHORE_CLEARANCE_NM:
                            report.error(
                                f"{mission_path.name} [{section_name}]: patrol loop passes within "
                                f"{clearance:.1f} NM of land; "
                                f"minimum is {MIN_SURFACE_SHORE_CLEARANCE_NM:g} NM"
                            )
                            break
                    if hires_terrain is not None and hires_terrain.available:
                        hr_elev = hires_terrain.elevation(lat, lon)
                        if hr_elev is None or hr_elev > -MIN_HIRES_SURFACE_WATER_DEPTH_M:
                            report.error(
                                f"{mission_path.name} [{section_name}]: patrol loop has less than "
                                f"{MIN_HIRES_SURFACE_WATER_DEPTH_M:g} m high-res water clearance ({hr_elev} m)"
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
            location = f"{mission_path.name} [{section_name}] GeoPosition"
            if terrain is not None:
                elevation = lowres_elevation(terrain, latitude, longitude)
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
            if hires_terrain is not None and hires_terrain.available:
                hr_elevation = hires_terrain.elevation(latitude, longitude)
                if hr_elevation is None or hr_elevation < 1:
                    report.error(
                        f"{location}: land unit requires at least 1 m high-res elevation, found {hr_elevation} m"
                    )

    deploy_zone_keys = (
        ("Zone_SubmarineDeployment",)
        if is_submarine_only_mission(mission_path)
        else ("Zone_Deployment", "Zone_SubmarineDeployment")
    )
    for deploy_zone_key in deploy_zone_keys:
        if deploy_zone_key not in sections:
            continue
        zone = sections.get(deploy_zone_key, {})
        point = zone.get("GeoPoint", "").split(",")
        latitude = as_float(point[0]) if len(point) >= 2 else None
        longitude = as_float(point[1]) if len(point) >= 2 else None
        width = as_float(zone.get("WidthNm"))
        height = as_float(zone.get("HeightNm"))
        if None in (latitude, longitude, width, height) or width <= 0 or height <= 0:
            report.error(f"{mission_path.name} [{deploy_zone_key}]: invalid deployment rectangle")
            continue
        longitude_scale = 60 * math.cos(math.radians(latitude))
        x_samples, z_samples = math.ceil(width), math.ceil(height)
        shallowest_lr = None
        shallowest_hr = None
        min_zone_lr_shore = math.inf
        outside_raster = False
        for x in range(x_samples + 1):
            for z in range(z_samples + 1):
                east = width * (x / x_samples - 0.5)
                north = height * (z / z_samples - 0.5)
                sample_lat = latitude + north / 60
                sample_lon = longitude + east / longitude_scale
                if terrain is not None:
                    elevation = lowres_elevation(terrain, sample_lat, sample_lon)
                    if elevation is None:
                        report.error(f"{mission_path.name} [{deploy_zone_key}]: deployment zone falls outside terrain raster")
                        outside_raster = True
                        break
                    if shallowest_lr is None or elevation > shallowest_lr:
                        shallowest_lr = elevation
                    min_zone_lr_shore = min(min_zone_lr_shore, lowres_land_clearance_nm(terrain, sample_lat, sample_lon))
                if hires_terrain is not None and hires_terrain.available:
                    hr_elev = hires_terrain.elevation(sample_lat, sample_lon)
                    if hr_elev is not None and (shallowest_hr is None or hr_elev > shallowest_hr):
                        shallowest_hr = hr_elev
            if outside_raster:
                break
        if outside_raster:
            continue
        if shallowest_lr is not None and shallowest_lr > -MIN_DEPLOYMENT_ZONE_WATER_DEPTH_M:
            report.error(
                f"{mission_path.name} [{deploy_zone_key}]: deployment zone has water shallower than "
                f"{MIN_DEPLOYMENT_ZONE_WATER_DEPTH_M:g} m ({shallowest_lr} m)"
            )
        if min_zone_lr_shore < MIN_DEPLOYMENT_ZONE_SHORE_CLEARANCE_NM:
            report.error(
                f"{mission_path.name} [{deploy_zone_key}]: deployment zone passes within {min_zone_lr_shore:.1f} NM of land; "
                f"minimum is {MIN_DEPLOYMENT_ZONE_SHORE_CLEARANCE_NM:g} NM"
            )
        if hires_terrain is not None and hires_terrain.available:
            if shallowest_hr is not None and shallowest_hr > -MIN_DEPLOYMENT_ZONE_WATER_DEPTH_M:
                report.error(
                    f"{mission_path.name} [{deploy_zone_key}]: deployment zone has high-res water shallower than "
                    f"{MIN_DEPLOYMENT_ZONE_WATER_DEPTH_M:g} m ({shallowest_hr} m)"
                )
            min_zone_hr_shore = math.inf
            for fx in (-0.5, -0.25, 0.0, 0.25, 0.5):
                for fz in (-0.5, -0.25, 0.0, 0.25, 0.5):
                    min_zone_hr_shore = min(
                        min_zone_hr_shore,
                        hires_terrain.land_clearance_nm(
                            latitude + height * fz / 60,
                            longitude + width * fx / longitude_scale,
                            MIN_DEPLOYMENT_ZONE_SHORE_CLEARANCE_NM + 0.5,
                        ),
                    )
            if min_zone_hr_shore < MIN_DEPLOYMENT_ZONE_SHORE_CLEARANCE_NM:
                report.error(
                    f"{mission_path.name} [{deploy_zone_key}]: deployment zone passes within {min_zone_hr_shore:.1f} NM of high-res land; "
                    f"minimum is {MIN_DEPLOYMENT_ZONE_SHORE_CLEARANCE_NM:g} NM"
                )


CUSTOM_AIR_GROUP_IGNORED_KEYS = {
    "Type", "VariantReference", "FlightDeckAIDisabled", "UnlimitedFuel", "Stores",
    "CrewSkill", "Morale", "GeoPosition", "Nation", "Heading", "CustomAirGroup",
    "FlightDeck_AmmoCapacity", "MissionType", "WeaponStatus", "RadarsActive",
    "Damage", "RelativePositionInNM", "Telegraph", "Waypoints",
    "ExcludeFromAIRadarRoutine", "TowedArrayDeployed", "StationRole",
    "TaskForceModeAnchor", "Disabled", "HomeBase", "CampaignTag",
}


def parse_custom_air_group_squadrons(values: dict[str, str]) -> dict[str, dict[str, int]]:
    squadrons: dict[str, dict[str, int]] = {}
    for key, raw in values.items():
        if key in CUSTOM_AIR_GROUP_IGNORED_KEYS or key.startswith("FlightDeck_"):
            continue
        unit_squadrons: dict[str, int] = {}
        for chunk in raw.split("|"):
            parts = [item.strip() for item in chunk.split(",") if item.strip()]
            if len(parts) >= 2 and parts[-1].isdigit():
                squadron = parts[0]
                unit_squadrons[squadron] = unit_squadrons.get(squadron, 0) + int(parts[-1])
            elif len(parts) == 1 and parts[0].isdigit():
                unit_squadrons["Squadron1"] = unit_squadrons.get("Squadron1", 0) + int(parts[0])
        if unit_squadrons:
            squadrons[key] = unit_squadrons
    return squadrons


def parse_custom_air_group_counts(values: dict[str, str]) -> dict[str, int]:
    return {
        unit_id: sum(sq_counts.values())
        for unit_id, sq_counts in parse_custom_air_group_squadrons(values).items()
    }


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
    coastal_land = [
        name for name in enemy_land
        if sections[name].get("Type", "") != ENEMY_AIRBASE_TYPE
    ]
    airbase_land = [
        name for name in enemy_land
        if sections[name].get("Type", "") == ENEMY_AIRBASE_TYPE
    ]
    if len(coastal_land) != len(expected_units):
        report.error(
            f"{mission_path.name}: expected {len(expected_units)} enemy coastal land units, "
            f"found {len(coastal_land)}"
        )
    expected_airbase = ENEMY_AIRBASE_EXPECTATIONS.get(mission_number)
    if mission_number in ENEMY_AIRBASE_MISSIONS:
        if len(airbase_land) != 1:
            report.error(
                f"{mission_path.name}: expected one enemy airbase land unit, found {len(airbase_land)}"
            )
    elif airbase_land:
        report.error(
            f"{mission_path.name}: enemy airbase land units are not allowed in this mission"
        )
    if any(
        sections[name].get("Type", "") in POST_2005_COASTAL_ASSETS
        for name in enemy_land
    ):
        report.error(f"{mission_path.name}: a post-2005 coastal asset is active")

    env = sections.get("Environment", {})
    center_lat = as_float(env.get("MapCenterLatitude"))
    center_lon = as_float(env.get("MapCenterLongitude"))
    shorad_sites: list[tuple[float, float]] = []
    protected_sites: list[tuple[str, float, float]] = []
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
        if values.get("Type", "") not in RADAR_EQUIPPED_COASTAL_ASSETS:
            report.error(
                f"{location}: coastal unit {values.get('Type', '')!r} lacks an active search radar"
            )
        if values.get("RadarsActive", "").casefold() != "true":
            report.error(f"{location}: coastal radar unit must have RadarsActive=True")
        if values.get("Waypoints", "").strip():
            report.error(f"{location}: stationary coastal land unit must not define Waypoints")
        telegraph = as_float(values.get("Telegraph"))
        if telegraph is not None and telegraph > 0:
            report.error(f"{location}: stationary coastal land unit must not have positive Telegraph")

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
        if values.get("Type") == "wp_sa-8_launcher":
            shorad_sites.append((latitude, longitude))
        elif values.get("Type") in {"wp_cross_slot", "wp_asc_rubezh"}:
            protected_sites.append((section_name, latitude, longitude))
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
        if unit_id in SOVIET_VARIANT_COASTAL_PROXIES:
            if "Soviet" not in variant_nations:
                report.error(
                    f"{location}: {unit_id} proxy must retain its explicitly Soviet base-game variant"
                )
        elif nation not in variant_nations:
            report.error(
                f"{location}: base-game {reference} is not indexed with Nation={nation}"
            )

    if expected_airbase and airbase_land:
        unit_id, reference, nation, expected_lat, expected_lon = expected_airbase
        section_name = airbase_land[0]
        values = sections[section_name]
        location = f"{mission_path.name} [{section_name}]"
        if values.get("Type") != unit_id:
            report.error(f"{location}: expected enemy airbase type {unit_id}")
        if values.get("VariantReference") != reference:
            report.error(f"{location}: expected {reference} for enemy airbase")
        if values.get("Nation") != nation:
            report.error(f"{location}: expected Nation={nation} for enemy airbase")
        if values.get("CustomAirGroup", "").casefold() != "true":
            report.error(f"{location}: enemy airbase must set CustomAirGroup=True")
        if values.get("FlightDeckAIDisabled", "").casefold() != "true":
            report.error(f"{location}: enemy airbase must set FlightDeckAIDisabled=True")
        position = values.get("GeoPosition", "").split(",")
        if len(position) >= 3:
            latitude, longitude = as_float(position[0]), as_float(position[1])
            if latitude is None or longitude is None:
                report.error(f"{location}: invalid enemy airbase GeoPosition")
            else:
                if abs(latitude - expected_lat) > 0.005 or abs(longitude - expected_lon) > 0.005:
                    report.error(
                        f"{location}: expected enemy airbase at {expected_lat},{expected_lon}, "
                        f"found {latitude},{longitude}"
                    )
                if position[2].strip().casefold() != "grounded":
                    report.error(f"{location}: enemy airbase must use grounded GeoPosition")
                protected_sites.append((section_name, latitude, longitude))
        stock = parse_custom_air_group_counts(values)
        for unit_type in stock:
            if unit_type in VERY_LARGE_AIRCRAFT:
                report.error(
                    f"{location}: Size=VeryLarge aircraft {unit_type!r} cannot operate from {ENEMY_AIRBASE_TYPE}"
                )
        if any(unit_type not in MILITARY_CIVROUTE_AIRCRAFT for unit_type in stock):
            report.error(f"{location}: CustomAirGroup may only stock military combat/ASW aircraft")
        if not stock:
            report.error(f"{location}: enemy airbase CustomAirGroup has no aircraft stock")

    if shorad_sites:
        for site_name, site_lat, site_lon in protected_sites:
            nearest = min(
                distance_nm(site_lat, site_lon, shorad_lat, shorad_lon)
                for shorad_lat, shorad_lon in shorad_sites
            )
            if nearest > SA8_MAX_LAUNCH_RANGE_NM:
                report.error(
                    f"{mission_path.name} [{site_name}]: nearest SA-8 SHORAD proxy is "
                    f"{nearest:.2f} NM away, beyond its {SA8_MAX_LAUNCH_RANGE_NM:.1f} NM envelope"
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

    sub_only = is_submarine_only_mission(mission_path)
    expected_anchor = "Taskforce1Submarine1" if sub_only else "Taskforce1Vessel1"
    anchor_sections = [
        name for name, values in sections.items()
        if values.get("TaskForceModeAnchor", "").casefold() == "true"
    ]
    if anchor_sections != [expected_anchor]:
        report.error(f"{mission_path.name}: expected only {expected_anchor} as anchor; found {anchor_sections}")
    player_anchor = sections.get(expected_anchor, {})
    if player_anchor.get("RadarsActive", "").casefold() != "false":
        report.error(f"{mission_path.name}: player task-force anchor must start with RadarsActive=False")
    if sub_only:
        has_sub_defeat = any(
            TRIGGER_RE.match(name)
            and values.get("Action_Victory", "").casefold() == "taskforce2"
            and values.get("Condition_Condition1_Type") == "HasNoUnitsOfType"
            and values.get("Condition_Condition1_Taskforce") == "Taskforce1"
            and values.get("Condition_Condition1_UnitType") == "Submarine"
            for name, values in sections.items()
        )
        if not has_sub_defeat:
            report.error(f"{mission_path.name}: submarine-only mission requires a HasNoUnitsOfType(Taskforce1, Submarine) defeat trigger")
    for section_name, values in sections.items():
        if re.fullmatch(r"Taskforce2(?:Vessel|Submarine)\d+", section_name):
            if values.get("RadarsActive", "").casefold() != "false":
                report.error(
                    f"{mission_path.name} [{section_name}]: hostile surface/submarine unit must start with RadarsActive=False"
                )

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
    mission_intro = campaign_values.get("MissionIntro_en", "").casefold()
    enemy_subs = [
        values for name, values in sections.items()
        if re.fullmatch(r"Taskforce2Submarine\d+", name)
    ]
    if enemy_subs:
        if "submarine kills are optional" in mission_intro or "submarine" not in mission_intro:
            report.error(
                f"{mission_path.name}: campaign.ini MissionIntro_en must reflect the required submarine kills"
            )
        elif not is_submarine_only_mission(mission_path):
            sub_types = {values.get("Type", "") for values in enemy_subs}
            expected_keywords = {
                "plan_ssn_han": "han",
                "wp_ss_kilo": "kilo",
                "wp_ssn_victor3_imp": "victor",
            }
            for sub_type, keyword in expected_keywords.items():
                if sub_type in sub_types and keyword not in mission_intro:
                    report.error(
                        f"{mission_path.name}: campaign.ini MissionIntro_en must reflect the required {keyword} submarine kill"
                    )


def check_player_roster(
    roster: dict[str, dict[str, str]],
    inventory: dict[tuple[str, str], list[dict[str, str]]],
    report: Report,
) -> None:
    for section_name in ("AllowedVessels", "AllowedSubmarines", "AllowedHelicopters", "AllowedAircraft"):
        for unit_id, raw_value in roster.get(section_name, {}).items():
            refs_part = raw_value.split("|", 1)[0]
            references = [item.strip() for item in refs_part.split(",") if item.strip()]
            if not references:
                report.error(f"player_task_force_roster.ini [{section_name}] {unit_id}: no variants/squadrons listed")
                continue
            for reference in references:
                matches = inventory.get((unit_id, reference), [])
                if not matches:
                    report.error(
                        f"player_task_force_roster.ini [{section_name}] {unit_id} / {reference}: missing from Unit-Inventory.csv"
                    )
                    continue
                if unit_id in PLAYER_ROSTER_LEGACY_AIRCRAFT_EXEMPTIONS:
                    continue
                if all(row.get("date_screen") == "2005 outside stated range" for row in matches):
                    report.error(
                        f"player_task_force_roster.ini [{section_name}] {unit_id} / {reference}: out of 2005 service-date range"
                    )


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
                if values.get("CustomAirGroup", "").casefold() == "true":
                    for air_type, sq_map in parse_custom_air_group_squadrons(values).items():
                        for squadron in sq_map:
                            actual_air.add((air_type, squadron))
            elif section_name.startswith("Taskforce2Submarine"):
                actual_subs[number].add((unit_id, reference))
            elif section_name.startswith(("Taskforce2Aircraft", "Taskforce2Helicopter")):
                actual_air.add((unit_id, reference))
            elif section_name.startswith("Taskforce2LandUnit"):
                actual_land[number].add((unit_id, reference))
                if values.get("Type") == ENEMY_AIRBASE_TYPE:
                    for air_type, sq_map in parse_custom_air_group_squadrons(values).items():
                        for squadron in sq_map:
                            actual_air.add((air_type, squadron))
        for route_name, route_values in sections.items():
            if not re.fullmatch(r"CivilianRoute\d+", route_name):
                continue
            for air_type in [
                item.strip()
                for item in route_values.get("AllowedUnits", "").split(",")
                if item.strip()
            ]:
                actual_air.add((air_type, "Squadron1"))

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
        3: {},
        4: {"plaaf_kj100a": 1},
        5: {"plaaf_kj100a": 1},
        6: {"plaaf_kj100a": 1},
        7: {"wp_tu-142m": 1},
        8: {"pla_j-7c": 4, "pla_h-6d": 2, "plaaf_j-10a": 2, "plaaf_kj100a": 1},
        9: {"plaaf_kj100a": 1},
        10: {"wp_su-33": 2},
    }
    expected_airbase_stock = {
        4: {"pla_j-7c": 6, "pla_h-6d": 2},
        5: {"pla_j-7c": 4},
        6: {"pla_j-7c": 4, "pla_h-6d": 2},
        9: {"pla_j-7c": 6, "pla_h-6d": 2, "plaaf_j-10a": 2},
    }
    expected_carrier_stock = {
        10: {"wp_su-33": 16, "wp_ka-27": 8},
    }
    expected_helicopter_counts = {
        2: {"plan_ka-28": 1},
        3: {"wp_ka-27": 1},
        4: {"wp_ka-27": 1, "plan_ka-28": 1},
        5: {"wp_ka-27": 1, "plan_ka-28": 1},
        6: {"wp_ka-27": 1, "plan_ka-28": 1},
        7: {"wp_ka-27": 1},
        8: {"wp_ka-27": 1, "plan_ka-28": 1},
        9: {"wp_ka-27": 1, "plan_ka-28": 1},
        10: {"wp_ka-27": 2},
    }
    for number, _, _ in mission_entries:
        sections = mission_sections.get(number, {})
        actual_counts: dict[str, int] = {}
        actual_helo_counts: dict[str, int] = {}
        for name, values in sections.items():
            if re.fullmatch(r"Taskforce2Aircraft\d+", name):
                unit_id = values.get("Type", "").strip()
                actual_counts[unit_id] = actual_counts.get(unit_id, 0) + 1
            elif re.fullmatch(r"Taskforce2Helicopter\d+", name):
                unit_id = values.get("Type", "").strip()
                actual_helo_counts[unit_id] = actual_helo_counts.get(unit_id, 0) + 1
        if actual_counts != expected_aircraft_counts.get(number, {}):
            report.error(
                f"mission {number}: enemy aircraft composition does not match the authored plan "
                f"(expected={expected_aircraft_counts.get(number, {})}, actual={actual_counts})"
            )
        if actual_helo_counts != expected_helicopter_counts.get(number, {}):
            report.error(
                f"mission {number}: enemy helicopter composition does not match the authored plan "
                f"(expected={expected_helicopter_counts.get(number, {})}, actual={actual_helo_counts})"
            )
        if number in expected_airbase_stock:
            airbase = next(
                (
                    values for name, values in sections.items()
                    if re.fullmatch(r"Taskforce2LandUnit\d+", name)
                    and values.get("Type") == ENEMY_AIRBASE_TYPE
                ),
                None,
            )
            stock = parse_custom_air_group_counts(airbase) if airbase else {}
            if stock != expected_airbase_stock[number]:
                report.error(
                    f"mission {number}: enemy airbase CustomAirGroup stock mismatch "
                    f"(expected={expected_airbase_stock[number]}, actual={stock})"
                )
        if number in expected_carrier_stock:
            carrier = next(
                (
                    values for name, values in sections.items()
                    if re.fullmatch(r"Taskforce2Vessel\d+", name)
                    and values.get("Type") == CVBG_CARRIER_TYPE
                ),
                None,
            )
            stock = parse_custom_air_group_counts(carrier) if carrier else {}
            if stock != expected_carrier_stock[number]:
                report.error(
                    f"mission {number}: enemy carrier CustomAirGroup stock mismatch "
                    f"(expected={expected_carrier_stock[number]}, actual={stock})"
                )


def check_campaign_structure(
    campaign: dict[str, dict[str, str]], report: Report
) -> None:
    if "File" not in campaign or not campaign["File"].get("Base", "").strip():
        report.error("campaign.ini: missing [File] section with Base= header")
    for number in range(1, 11):
        section_name = f"Mission{number}"
        values = campaign.get(section_name, {})
        if values.get("Type") != "Mission":
            report.error(f"[{section_name}]: expected Type=Mission")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    root = args.root.resolve()
    report = Report()
    campaign_dir = root / "campaigns" / "pacific-shield"
    campaign_path = campaign_dir / "campaign.ini"
    campaign = parse_ini(campaign_path, report)
    check_campaign_structure(campaign, report)
    if as_int(campaign.get("Campaign", {}).get("Difficulty"), -1) != 4:
        report.error("campaign.ini: expected campaign Difficulty=4")
    terrain = load_lowres_terrain(
        root.parent / "original" / "terrain" / "data" / "lowres.raw", report
    )
    hires_terrain = HighResTerrain(
        root.parent / "original" / "terrain" / "data", report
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
        else:
            expected_parent = (
                str(number - 2)
                if (number - 1) in SUBMARINE_ONLY_MISSIONS
                else str(number - 1)
            )
            if values.get("Parents") != expected_parent:
                report.error(f"[{section_name}]: expected Parents={expected_parent}")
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
        check_surface_terrain(mission_path, sections, terrain, report, hires_terrain=hires_terrain)
        check_air_operations(mission_path, sections, terrain, report)
        check_late_defensive_ecm(number, mission_path, sections, root, report)
        check_coastal_defense(number, mission_path, sections, inventory, report)
        check_deployment_assignment(mission_path, sections, campaign_values, report)
        check_submarine_deployment_zone(mission_path, sections, report)
        check_deployment_clearance(mission_path, sections, inventory, root, report)
        check_surface_deployment_bands(mission_path, sections, report)
        check_all_hostile_units_required(mission_path, sections, report)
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

    check_first_contact_variety(parsed_missions, root, report)

    roster_path = campaign_dir / "enemy_theater_roster.ini"
    if not roster_path.is_file():
        report.error("enemy_theater_roster.ini is missing")
    else:
        roster = parse_ini(roster_path, report)
        roster_text = roster_path.read_text(encoding="utf-8-sig")
        if STALE_ACTIVE_CONTENT.search(roster_text):
            report.error("enemy_theater_roster.ini contains an excluded or stale asset reference")
        check_roster(roster, mission_files, parsed_missions, report)

    player_roster_path = campaign_dir / "player_task_force_roster.ini"
    if not player_roster_path.is_file():
        report.error("player_task_force_roster.ini is missing")
    else:
        player_roster = parse_ini(player_roster_path, report)
        check_player_roster(player_roster, inventory, report)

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
