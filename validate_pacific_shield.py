#!/usr/bin/env python3
"""Static consistency checks for the 2025 Pacific Shield campaign."""

from __future__ import annotations

import argparse
import csv
import math
import re
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import date
from pathlib import Path

ENTITY_RE = re.compile(
    r"^(?P<side>Taskforce[123]|Neutral)"
    r"(?P<kind>Vessel|Submarine|Aircraft|Helicopter|LandUnit|Biologic)"
    r"(?P<number>\d+)$"
)
SECTION_RE = re.compile(r"^\[([^\]]+)\]\s*$")
MISSION_RE = re.compile(r"^Mission(\d+)$")
TRIGGER_RE = re.compile(r"^Trigger\d+$")

UNLOCK_PARENTS = {
    1: None,
    2: "1",
    3: "2",
    4: "3",
    5: "3",
    6: "3",
    7: "6",
    8: "7",
    9: "7",
    10: "9",
}
OPTIONAL_MISSIONS = {4, 8}
SUBMARINE_ONLY_MISSIONS = {4}
MISSION_DATES = {
    1: date(2025, 11, 10),
    2: date(2025, 11, 15),
    3: date(2025, 11, 20),
    4: date(2025, 11, 24),
    5: date(2025, 11, 28),
    6: date(2025, 12, 3),
    7: date(2025, 12, 8),
    8: date(2025, 12, 11),
    9: date(2025, 12, 15),
    10: date(2025, 12, 20),
}
ECHELON_BANDS_NM = {
    "FirstContact": (180.0, 250.0),
    "SecondEchelon": (250.0, 350.0),
    "Rear": (350.0, 500.0),
}
TAIWAN_PROXY_IDS = {
    "usn_ddg_kidd",
    "usn_ffg_oliver_hazard_perry",
    "usn_ffg_oliver_hazard_perry_mlu",
    "rocn_ss_hai_shih",
    "usaf_f-16a",
}
UNCONFIRMED_IDS = {"usaf_f-22a"}
BALLISTIC_IDS = {"pla_df-21d_tel", "pla_df-26b_tel", "pla_cj-10_tel"}
SURFACE_TACTICAL_GROUPS_FILE = "surface_tactical_groups.ini"
YEAR = 2025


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
            continue
        key, value = (part.strip() for part in line.split("=", 1))
        if key in sections[section]:
            report.error(f"{path}:{line_number}: duplicate key {key!r} in [{section}]")
        sections[section][key] = value
    return sections


def as_int(value: str | None, default: int = 0) -> int:
    try:
        return int(value) if value is not None else default
    except ValueError:
        return default


def parse_inventory(path: Path, report: Report) -> dict[tuple[str, str], list[dict[str, str]]]:
    records: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    try:
        with path.open(encoding="utf-8-sig", newline="") as stream:
            for row in csv.DictReader(stream):
                status = row.get("load_order_status", "").strip().casefold()
                if status and status not in {"base_game", "enabled"}:
                    continue
                records[(row.get("unit_id", ""), row.get("reference", ""))].append(row)
    except (OSError, UnicodeError, csv.Error) as exc:
        report.error(f"{path}: cannot read inventory CSV: {exc}")
    return records


def year_window(raw: str) -> tuple[int, int]:
    parts = (raw or "").split("|", 1)
    try:
        start = int(parts[0]) if parts[0] else 0
    except ValueError:
        start = 0
    try:
        end = int(parts[1]) if len(parts) > 1 and parts[1] else 0
    except ValueError:
        end = 0
    return start, end


def in_year(raw: str, year: int = YEAR) -> str:
    if not (raw or "").strip():
        return "unknown"
    start, end = year_window(raw)
    if start and start > year:
        return "outside"
    if end and end < year:
        return "outside"
    if start or end:
        return "in_range"
    return "unknown"


def nm_xy(value: str) -> tuple[float, float] | None:
    parts = [part.strip() for part in value.split(",")]
    if len(parts) < 3:
        return None
    try:
        return float(parts[0]), float(parts[2])
    except ValueError:
        return None


def distance(a: tuple[float, float], b: tuple[float, float]) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def geo_to_nm(lat: float, lon: float, map_lat: float, map_lon: float) -> tuple[float, float]:
    north = (lat - map_lat) * 60.0
    east = (lon - map_lon) * 60.0 * math.cos(math.radians(map_lat))
    return east, north


def game_install_present(root: Path) -> bool:
    return (root.parent / "original").is_dir() or (root / "original").is_dir()


def check_unit(
    unit_id: str,
    reference: str,
    location: str,
    inventory: dict[tuple[str, str], list[dict[str, str]]],
    report: Report,
) -> None:
    if unit_id in UNCONFIRMED_IDS:
        report.warn(f"{location}: {unit_id} is an unconfirmed TODO ID")
        return
    matches = inventory.get((unit_id, reference), [])
    if not matches:
        if any(candidate == unit_id for candidate, _ in inventory):
            report.error(f"{location}: {unit_id} exists, but {reference} is unavailable")
        else:
            report.error(f"{location}: {unit_id} / {reference} missing from Unit-Inventory.csv")
        return
    if unit_id in TAIWAN_PROXY_IDS:
        return
    screens = {in_year(row.get("service_date") or row.get("general_service_date") or "") for row in matches}
    if screens == {"outside"}:
        report.error(f"{location}: {unit_id} / {reference} is outside the 2025 service window")
    elif "unknown" in screens and "in_range" not in screens:
        report.warn(f"{location}: {unit_id} / {reference} has no 2025 service date")


def check_campaign(campaign: dict[str, dict[str, str]], report: Report) -> None:
    if campaign.get("TaskForceMode", {}).get("MaxLoadoutYear") != "2025":
        report.error("campaign.ini: MaxLoadoutYear must be 2025")
    if as_int(campaign.get("Missions", {}).get("NumberOfMissions"), -1) != 10:
        report.error("campaign.ini: expected NumberOfMissions=10")
    for number, parent in UNLOCK_PARENTS.items():
        section = campaign.get(f"Mission{number}")
        if not section:
            report.error(f"campaign.ini: missing [Mission{number}]")
            continue
        if number == 1:
            if section.get("IsUnlocked", "").casefold() != "true":
                report.error("[Mission1]: must start unlocked")
            if section.get("Parents"):
                report.error("[Mission1]: must not have Parents")
        else:
            if section.get("Parents") != parent:
                report.error(f"[Mission{number}]: expected Parents={parent}")
        if number == 10 and section.get("TaskForceModeFinalMission", "").casefold() != "true":
            report.error("[Mission10]: final mission flag is missing")
        if number in SUBMARINE_ONLY_MISSIONS:
            if section.get("MinVessels") != "0" or section.get("MaxVessels") != "0":
                report.error(f"[Mission{number}]: submarine-only mission must set MaxVessels=0")


def check_mission(
    number: int,
    path: Path,
    inventory: dict[tuple[str, str], list[dict[str, str]]],
    report: Report,
) -> dict[str, dict[str, str]]:
    sections = parse_ini(path, report)
    env_date = sections.get("Environment", {}).get("Date", "")
    expected = MISSION_DATES[number]
    if env_date != f"{expected.year},{expected.month},{expected.day}":
        report.error(f"{path.name}: expected Date={expected.year},{expected.month},{expected.day}")
    mission = sections.get("Mission", {})
    for prefix, key in (
        ("Taskforce1Vessel", "NumberOfTaskforce1Vessels"),
        ("Taskforce2Vessel", "NumberOfTaskforce2Vessels"),
        ("Taskforce2Submarine", "NumberOfTaskforce2Submarines"),
        ("Taskforce2LandUnit", "NumberOfTaskforce2LandUnits"),
        ("Trigger", "NumberOfTriggers"),
    ):
        declared = as_int(mission.get(key), 0)
        actual = sum(1 for name in sections if re.fullmatch(rf"{prefix}\d+", name))
        if declared != actual:
            report.error(f"{path.name}: {key}={declared} but found {actual}")

    briefing = sections.get("Language_en", {}).get("MissionBriefingLeftPane", "").replace("\\", "/")
    briefing_path = path.parents[3] / briefing if briefing else None
    # Mission files live at campaigns/pacific-shield/missions; briefing paths are repo-relative.
    root = path.parents[3]
    if briefing:
        briefing_path = root / briefing
        if not briefing_path.is_file():
            report.error(f"{path.name}: missing briefing {briefing}")
        else:
            try:
                text = " ".join(ET.parse(briefing_path).getroot().itertext())
            except ET.ParseError as exc:
                report.error(f"{briefing_path}: invalid XML: {exc}")
                text = ""
            stamp = expected.strftime("%-d %B %Y") if sys.platform != "win32" else expected.strftime("%#d %B %Y")
            alt = f"{expected.day} {expected.strftime('%B %Y')}"
            if alt not in text and stamp not in text:
                report.error(f"{briefing_path.name}: briefing date {alt} is missing")

    anchors = [
        name
        for name, values in sections.items()
        if values.get("TaskForceModeAnchor", "").casefold() == "true"
    ]
    if len(anchors) != 1:
        report.error(f"{path.name}: expected exactly one TaskForceModeAnchor")

    for name, values in sections.items():
        if not ENTITY_RE.match(name):
            continue
        unit_id = values.get("Type", "")
        reference = values.get("VariantReference") or values.get("SquadronReference") or ""
        check_unit(unit_id, reference, f"{path.name} [{name}]", inventory, report)
        if name.startswith("Taskforce2") and name[-1].isdigit() and (
            "Vessel" in name or "Submarine" in name
        ):
            if values.get("RadarsActive", "").casefold() != "false":
                report.error(f"{path.name} [{name}]: hostile ships and submarines must start RadarsActive=False")

    if number in (3, 10):
        roc_units = [
            name
            for name, values in sections.items()
            if name.startswith("Taskforce3") and values.get("Nation") == "RoC"
        ]
        if len(roc_units) < 2:
            report.error(f"{path.name}: Taiwan missions need allied RoC proxy ships")
        if not any(
            values.get("Nation") == "RoC" and "LandUnit" in name
            for name, values in sections.items()
        ):
            report.error(f"{path.name}: Taiwan missions need a RoC airbase")

    if number == 7 and not any(values.get("Type") == "ru_cv_kuznetsov" for values in sections.values()):
        report.error(f"{path.name}: Northern Fleet mission must include ru_cv_kuznetsov")

    return sections


def player_anchor_xy(sections: dict[str, dict[str, str]]) -> tuple[float, float] | None:
    for values in sections.values():
        if values.get("TaskForceModeAnchor", "").casefold() == "true":
            return nm_xy(values.get("RelativePositionInNM", ""))
    return None


def check_groups(number: int, path: Path, sections: dict[str, dict[str, str]], root: Path, report: Report) -> None:
    group_path = path.parent.parent / SURFACE_TACTICAL_GROUPS_FILE
    groups = parse_ini(group_path, report).get(f"Mission{number}", {})
    members: list[str] = []
    anchor = player_anchor_xy(sections)
    hostile = [name for name in sections if re.fullmatch(r"Taskforce2Vessel\d+", name)]
    for key, value in groups.items():
        if not re.fullmatch(r"Group\d+", key):
            continue
        parts = value.split("|", 2)
        if len(parts) != 3:
            report.error(f"{path.name}: {key} must be Echelon|label|members")
            continue
        echelon, _, member_text = parts
        group_members = [item.strip() for item in member_text.split(",") if item.strip()]
        if not 1 <= len(group_members) <= 4:
            report.error(f"{path.name}: {key} must contain 1-4 ships")
        members.extend(group_members)
        if anchor and echelon in ECHELON_BANDS_NM and number not in (4, 10):
            low, high = ECHELON_BANDS_NM[echelon]
            for member in group_members:
                pos = nm_xy(sections.get(member, {}).get("RelativePositionInNM", ""))
                if not pos:
                    continue
                dist = distance(anchor, pos)
                if dist < low - 15 or dist > high + 40:
                    report.error(
                        f"{path.name}: {member} is {dist:.1f} NM from the anchor; "
                        f"{echelon} band is {low:.0f}-{high:.0f} NM"
                    )
    if sorted(members) != sorted(hostile):
        report.error(f"{path.name}: tactical groups must list every hostile surface ship")


def check_ranges(number: int, path: Path, sections: dict[str, dict[str, str]], report: Report) -> None:
    anchor = player_anchor_xy(sections)
    if not anchor:
        return
    map_lat = float(sections.get("Environment", {}).get("MapCenterLatitude", "0") or 0)
    map_lon = float(sections.get("Environment", {}).get("MapCenterLongitude", "0") or 0)
    for name, values in sections.items():
        if re.fullmatch(r"Taskforce2Submarine\d+", name):
            pos = nm_xy(values.get("RelativePositionInNM", ""))
            if not pos:
                continue
            dist = distance(anchor, pos)
            low, high = (30.0, 80.0) if number == 4 else (40.0, 150.0)
            if dist < low - 5 or dist > high + 20:
                report.error(f"{path.name} [{name}]: submarine start {dist:.1f} NM is outside {low:.0f}-{high:.0f}")
        if re.fullmatch(r"Taskforce2LandUnit\d+", name) and values.get("Type") in BALLISTIC_IDS:
            geo = values.get("GeoPosition", "").split(",")
            if len(geo) < 2:
                continue
            pos = geo_to_nm(float(geo[0]), float(geo[1]), map_lat, map_lon)
            dist = distance(anchor, pos)
            low, high = (450.0, 1800.0)
            if dist < low - 30 or dist > high + 80:
                report.warn(
                    f"{path.name} [{name}]: ballistic launcher is {dist:.1f} NM from the anchor; "
                    f"plan band is {low:.0f}-{high:.0f} NM"
                )


def check_roster(path: Path, inventory: dict[tuple[str, str], list[dict[str, str]]], report: Report) -> None:
    roster = parse_ini(path, report)
    required = {
        "usn_cvn_nimitz_2025",
        "usmc_f-35b",
        "raaf_f-35a",
        "usn_ddg_kidd",
        "usaf_f-16a",
        "jmsdf_ddg_maya",
        "ran_ddg_hobart",
    }
    found: set[str] = set()
    for section in ("AllowedVessels", "AllowedSubmarines", "AllowedAircraft", "AllowedHelicopters"):
        for unit_id, value in roster.get(section, {}).items():
            found.add(unit_id)
            refs = value.split("|", 1)[0]
            for reference in refs.split(","):
                check_unit(unit_id, reference.strip(), f"roster [{section}] {unit_id}", inventory, report)
    missing = required - found
    if missing:
        report.error(f"player_task_force_roster.ini missing required units: {sorted(missing)}")
    if "usaf_f-22a" not in found and not any("f-22" in item for item in found):
        report.warn("roster has no confirmed F-22 ID; placeholder or TODO remains")


def check_override(root: Path, report: Report) -> None:
    template = root / "overrides" / "usn_cvn_nimitz_2025.ini.template"
    live = root / "vessels" / "usn_cvn_nimitz_2025.ini"
    if not template.is_file() and not live.is_file():
        report.error("Nimitz F-35B override template is missing")
        return
    text = (live if live.is_file() else template).read_text(encoding="utf-8")
    if "usmc_f-35b" not in text:
        report.error("Nimitz override must mention usmc_f-35b")
    if "AircraftSupported" not in text:
        report.warn("Nimitz override does not yet contain a filled AircraftSupported line")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args(argv)
    root = args.root.resolve()
    report = Report()
    campaign_dir = root / "campaigns" / "pacific-shield"
    campaign = parse_ini(campaign_dir / "campaign.ini", report)
    check_campaign(campaign, report)
    inventory = parse_inventory(root / "Unit-Inventory.csv", report)

    if not game_install_present(root):
        report.warn("game install not found; terrain, AircraftSupported file reads, and unit .ini inspection are skipped")

    for number in range(1, 11):
        section = campaign.get(f"Mission{number}", {})
        raw = section.get("MissionFile", "").replace("\\", "/")
        path = root / raw
        if not path.is_file():
            report.error(f"[Mission{number}]: missing {raw}")
            continue
        sections = check_mission(number, path, inventory, report)
        check_groups(number, path, sections, root, report)
        check_ranges(number, path, sections, report)

    check_roster(campaign_dir / "player_task_force_roster.ini", inventory, report)
    check_override(root, report)

    print("Pacific Shield 2025 static validation")
    print(f"Unit inventory records: {sum(len(rows) for rows in inventory.values())}")
    for warning in report.warnings:
        print(f"WARNING: {warning}")
    for error in report.errors:
        print(f"ERROR: {error}")
    if report.errors:
        print(f"FAILED: {len(report.errors)} error(s), {len(report.warnings)} warning(s)")
        return 1
    print(f"PASSED: no static errors; {len(report.warnings)} warning(s) remain for PC/runtime review")
    return 0


if __name__ == "__main__":
    sys.exit(main())
