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
    7: "5,6",
    8: "7",
    9: "7",
    10: "9",
}
EXPIRES_AFTER = {4: "7", 8: "9"}
REQUIRED_WORKSHOP_IDS = (
    "3629144864",
    "3390330875",
    "3737267013",
    "3413868677",
    "3775128499",
    "3812111085",
    "3733719765",
    "3597650470",
    "3468260539",
    "3695809489",
    "3820759806",
    "3470643173",
    "3838296454",
    "3438479626",
    "3434072450",
    "3416372890",
    "3418252667",
)
DEFAULT_WORKSHOP_ROOT = Path(r"D:\SteamLibrary\steamapps\workshop\content\1286220")
NAMED_OBJECTIVES = {
    1: ("DestroySurface", "AvoidNeutrals", "FlagshipMustSurvive"),
    2: ("DestroyHostiles", "FlagshipMustSurvive"),
    3: ("DestroySurface", "ConvoyArrive", "TaiwanSurvive", "FlagshipMustSurvive"),
    4: ("DestroyHostiles", "FlagshipMustSurvive"),
    5: ("DestroySurface", "KadenaSurvive", "Type12Survive", "FlagshipMustSurvive"),
    6: ("DestroySub", "GuamSurvive", "FlagshipMustSurvive"),
    7: ("DestroyHostiles", "FlagshipMustSurvive"),
    8: ("DestroyHostiles", "FlagshipMustSurvive"),
    9: ("DestroyHostiles", "FlagshipMustSurvive"),
    10: ("DestroySurface", "TaiwanSurvive", "FlagshipMustSurvive"),
}
BRIEFING_PROMISES = {
    1: ("Neutral", "flagship"),
    3: ("convoy", "survive"),
    5: ("Kadena", "Type 12"),
    6: ("Guam", "survive"),
    10: ("Taiwanese", "survive"),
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
UNCONFIRMED_IDS: set[str] = set()
F22_ID = "usaf_f-22_s5"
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
        if number in EXPIRES_AFTER and section.get("ExpiresAfterMissionComplete") != EXPIRES_AFTER[number]:
            report.error(
                f"[Mission{number}]: expected ExpiresAfterMissionComplete={EXPIRES_AFTER[number]}"
            )
        if number not in OPTIONAL_MISSIONS and section.get("MissionType") != "Main":
            report.error(f"[Mission{number}]: expected MissionType=Main")
        if not section.get("MissionSequenceName_en"):
            report.error(f"[Mission{number}]: missing MissionSequenceName_en")
        for key in (
            "TaskForceModeThreatProfileShip",
            "TaskForceModeThreatProfileAir",
            "TaskForceModeThreatProfileSub",
            "TaskForceModeThreatProfileLand",
        ):
            if key not in section:
                report.error(f"[Mission{number}]: missing {key}")
        if number == 4 and "submarine" not in section.get("MissionSpecialNote_en", "").casefold():
            report.error("[Mission4]: MissionSpecialNote_en must describe the detached submarine operation")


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
        ("Taskforce1LandUnit", "NumberOfTaskforce1LandUnits"),
        ("Taskforce3Vessel", "NumberOfTaskforce3Vessels"),
        ("NeutralVessel", "NumberOfNeutralVessels"),
        ("CivilianRoute", "NumberOfCivilianRoutes"),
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
            if "TODO-PC" in text or "TODO-PC" in path.read_text(encoding="utf-8-sig"):
                # Player-facing TODO notes are removed; remaining TODO-PC comments stay in unit sections.
                briefing_has_todo = "TODO-PC" in text
                if briefing_has_todo:
                    report.error(f"{briefing_path.name}: player-facing TODO-PC note remains")
            for promise in BRIEFING_PROMISES.get(number, ()):
                if promise.casefold() not in text.casefold():
                    report.error(f"{briefing_path.name}: briefing is missing promised objective text {promise!r}")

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

    raw_text = path.read_text(encoding="utf-8-sig")
    if "TODO-PC: set play area" in raw_text:
        report.error(f"{path.name}: play-area TODO comment is still present")
    if "Play area is auto-generated by Sea Power 0.9" not in raw_text:
        report.error(f"{path.name}: missing 0.9 auto play-area note")

    language = sections.get("Language_en", {})
    objectives = sections.get("Taskforce1_Objectives", {})
    for objective_id in NAMED_OBJECTIVES[number]:
        if objective_id not in objectives:
            report.error(f"{path.name}: missing named objective {objective_id}")
        if f"Objective_{objective_id}" not in language:
            report.error(f"{path.name}: missing Objective_{objective_id}")
    if "StartmessageForecast" not in language:
        report.error(f"{path.name}: missing StartmessageForecast")
    if "Main" in objectives:
        report.error(f"{path.name}: generic Objective Main should be replaced by named objectives")

    if "Sides" not in sections or "Relations" not in sections:
        report.error(f"{path.name}: missing [Sides] or [Relations]")
    elif sections.get("Relations", {}).get("Taskforce1,Taskforce2") != "Hostile":
        report.error(f"{path.name}: Taskforce1 and Taskforce2 must be Hostile")
    if number in (3, 10):
        relations = sections.get("Relations", {})
        if relations.get("Taskforce1,Taskforce3") != "Friendly":
            report.error(f"{path.name}: Taskforce3 must be Friendly to Taskforce1")
        if relations.get("Taskforce2,Taskforce3") != "Hostile":
            report.error(f"{path.name}: Taskforce3 must be Hostile to Taskforce2")
    if number == 1:
        if as_int(mission.get("NumberOfNeutralVessels"), 0) < 3:
            report.error(f"{path.name}: Mission 1 needs neutral fishing/coastal traffic")
        if as_int(mission.get("NumberOfCivilianRoutes"), 0) < 2:
            report.error(f"{path.name}: Mission 1 reef bases must launch CivilianRoute raids")
        if any(values.get("FlightDeckAIDisabled", "").casefold() == "true" for values in sections.values()):
            report.error(f"{path.name}: reef bases must not keep FlightDeckAIDisabled=True")

    for name, values in sections.items():
        if values.get("Type") == "usn_e-2d" and values.get("LoadoutVariant") != "AEW":
            report.error(f"{path.name} [{name}]: E-2D must use LoadoutVariant=AEW for the current RSA-winning load order")
        if values.get("Type") == "wp_bal" and values.get("Nation") != "Soviet":
            report.error(f"{path.name} [{name}]: Bal battery must use Nation=Soviet")
        if values.get("Type") in {"civ_ms_roro_a", "civ_ms_roro_ferry"} and values.get("Nation") != "China":
            report.error(f"{path.name} [{name}]: ro-ro lift must keep Nation=China")

    if number == 9:
        for carrier_name in ("Taskforce2Vessel1", "Taskforce2Vessel2"):
            carrier = sections.get(carrier_name, {})
            if carrier.get("CustomAirGroup", "").casefold() != "true":
                report.error(f"{path.name} [{carrier_name}]: enemy carrier needs CustomAirGroup")
            if "plan_j-15t" not in carrier or "plan_j-35" not in carrier:
                report.error(f"{path.name} [{carrier_name}]: enemy carrier needs a 2025 PLAN wing")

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
        F22_ID,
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
    if "usaf_f-22a" in found:
        report.error("roster still uses placeholder usaf_f-22a")
    elif F22_ID not in found:
        report.error(f"roster must use confirmed F-22 ID {F22_ID}")


def workshop_root(explicit: Path | None = None) -> Path | None:
    if explicit is not None:
        return explicit
    if DEFAULT_WORKSHOP_ROOT.is_dir():
        return DEFAULT_WORKSHOP_ROOT
    return None


def squadron_start_year(squadron_path: Path) -> int | None:
    if not squadron_path.is_file():
        return None
    for raw in squadron_path.read_text(encoding="utf-8-sig", errors="ignore").splitlines():
        line = raw.strip()
        if line.startswith("ServiceDate="):
            value = line.split("=", 1)[1].split("|", 1)[0].strip()
            try:
                return int(value)
            except ValueError:
                return None
    return None


def discover_f22_id(workshop: Path) -> str | None:
    aircraft = workshop / "3418252667" / "aircraft"
    if not aircraft.is_dir():
        return None
    eligible: list[tuple[int, str]] = []
    for path in aircraft.glob("*.ini"):
        name = path.stem.casefold()
        if "squadron" in name or "variant" in name:
            continue
        if "f-22" not in name and "f22" not in name:
            continue
        start = squadron_start_year(path.with_name(f"{path.stem}_squadrons.ini"))
        if start is None or start <= YEAR:
            eligible.append((start or 0, path.stem))
    if not eligible:
        return None
    eligible.sort()
    return eligible[-1][1]


def check_required_mods(report: Report, workshop: Path | None) -> str | None:
    if workshop is None:
        report.warn("Workshop folder not found; required-mod checks are skipped")
        return None
    missing = [mod_id for mod_id in REQUIRED_WORKSHOP_IDS if not (workshop / mod_id).is_dir()]
    for mod_id in missing:
        report.error(f"required Workshop folder missing: {workshop / mod_id}")
    return discover_f22_id(workshop) if "3418252667" not in missing else None


def check_f22_placeholder(root: Path, report: Report, real_id: str | None) -> None:
    placeholder_hits = []
    search_roots = [
        root / "campaigns" / "pacific-shield",
        root / "missions",
    ]
    for folder in search_roots:
        if not folder.exists():
            continue
        for path in folder.rglob("*"):
            if path.suffix.lower() not in {".ini", ".csv"}:
                continue
            text = path.read_text(encoding="utf-8-sig", errors="ignore")
            if "usaf_f-22a" in text:
                placeholder_hits.append(str(path.relative_to(root)))
    if real_id:
        if placeholder_hits:
            report.error(
                f"F-22 Workshop folder is present as {real_id}; replace placeholder usaf_f-22a in {placeholder_hits}"
            )
        roster = (root / "campaigns" / "pacific-shield" / "player_task_force_roster.ini").read_text(
            encoding="utf-8-sig"
        )
        if real_id not in roster:
            report.error(f"roster must use confirmed F-22 ID {real_id}")
        if real_id != F22_ID:
            report.error(f"discovered F-22 ID {real_id} does not match locked campaign ID {F22_ID}")
    elif placeholder_hits:
        report.warn("F-22 Workshop 3418252667 is not installed; placeholder usaf_f-22a remains")


def check_e2d_and_nimitz(root: Path, report: Report) -> None:
    workshop = workshop_root()
    if workshop is None:
        return
    rsa = workshop / "3413868677" / "aircraft" / "usn_e-2d.ini"
    usna = workshop / "3737267013" / "aircraft" / "usn_e-2d.ini"
    if rsa.is_file() and "AvailableLoadouts=AEW" not in rsa.read_text(encoding="utf-8", errors="ignore"):
        report.warn("RSA usn_e-2d no longer advertises AEW; re-check the locked E-2D loadout")
    if usna.is_file() and "AvailableLoadouts=Recon" not in usna.read_text(encoding="utf-8", errors="ignore"):
        report.warn("US Naval Aviation usn_e-2d no longer advertises Recon")
    nimitz = workshop / "3390330875" / "vessels" / "usn_cvn_nimitz_2025.ini"
    if nimitz.is_file():
        text = nimitz.read_text(encoding="utf-8", errors="ignore")
        if "usmc_f-35b" in text and "AircraftSupported=" in text and "#AircraftSupported=" not in text:
            report.warn("Nimitz AircraftSupported is active; confirm whether usmc_f-35b is listed")
        elif "#AircraftSupported=" in text:
            report.warn(
                "Nimitz AircraftSupported is commented out; F-35B embark still needs an in-game check before shipping an override"
            )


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
    parser.add_argument("--workshop-root", type=Path, default=None)
    args = parser.parse_args(argv)
    root = args.root.resolve()
    report = Report()
    campaign_dir = root / "campaigns" / "pacific-shield"
    campaign = parse_ini(campaign_dir / "campaign.ini", report)
    check_campaign(campaign, report)
    inventory = parse_inventory(root / "Unit-Inventory.csv", report)
    workshop = workshop_root(args.workshop_root)
    real_f22 = check_required_mods(report, workshop)
    check_f22_placeholder(root, report, real_f22)

    if not game_install_present(root):
        report.warn("game install not found; terrain, AircraftSupported file reads, and unit .ini inspection are skipped")
    else:
        check_e2d_and_nimitz(root, report)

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
