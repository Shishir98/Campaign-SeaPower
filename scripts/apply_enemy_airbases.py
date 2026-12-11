#!/usr/bin/env python3
"""Apply enemy airbase + military CivilianRoute conversion for M4-M7, M9-M10."""

from __future__ import annotations

import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MISSIONS = ROOT / "campaigns" / "pacific-shield" / "missions"

ENEMY_AIRBASE_MISSIONS = {4, 5, 6, 7, 9, 10}
AIRBASE_COORDS = {
    4: (36.118, 120.415),
    5: (30.035, 122.250),
    6: (20.015, 110.250),
    7: (36.118, 120.415),
    9: (26.070, 119.475),
    10: (30.035, 122.250),
}
# M5 upgrade to the same 4-unit M4/M6 coastal set (coords reused from proven Zhejiang sites).
M5_COASTAL = [
    ("wp_cross_slot", 30.025, 122.175),
    ("wp_asc_rubezh", 30.055, 122.235),
    ("wp_sam_site_sa-2", 29.975, 122.275),
    ("wp_sa-8_launcher", 30.030, 122.260),
]
AIRBASE_NAMES = {
    4: ("Qingdao PLAN airfield", "Qingdao airfield"),
    5: ("Zhoushan PLAN airfield", "Zhoushan airfield"),
    6: ("Hainan PLAN airfield", "Hainan airfield"),
    7: ("Qingdao PLAN airfield", "Qingdao airfield"),
    9: ("Fuzhou PLAN airfield", "Fuzhou airfield"),
    10: ("Zhejiang PLAN airfield", "Zhejiang airfield"),
}
SECTION_RE = re.compile(r"^\[([^\]]+)\]\s*$")
ENTITY_AIR_RE = re.compile(r"^Taskforce2Aircraft(\d+)$")
TRIGGER_RE = re.compile(r"^Trigger(\d+)$")
LAND_RE = re.compile(r"^Taskforce2LandUnit(\d+)$")


def parse_sections(text: str) -> dict[str, dict[str, str]]:
    sections: dict[str, dict[str, str]] = {}
    section = ""
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith((";", "#")):
            continue
        match = SECTION_RE.match(line)
        if match:
            section = match.group(1)
            sections.setdefault(section, {})
            continue
        if "=" not in line or not section:
            continue
        key, value = (part.strip() for part in line.split("=", 1))
        sections[section][key] = value
    return sections


def land_unit_block(index: int, unit_type: str, lat: float, lon: float) -> str:
    return "\n".join(
        [
            f"[Taskforce2LandUnit{index}]",
            f"Type={unit_type}",
            "VariantReference=Variant1",
            "UnlimitedFuel=False",
            "WeaponStatus=Free",
            "RadarsActive=True",
            "CrewSkill=Trained",
            "Morale=3",
            f"GeoPosition={lat:.3f},{lon:.3f},grounded",
            "Nation=China",
            "Heading=90",
            "",
        ]
    )


def airbase_block(index: int, lat: float, lon: float, stock: dict[str, int]) -> str:
    lines = [
        f"[Taskforce2LandUnit{index}]",
        "Type=airfield_small_1",
        "VariantReference=Variant3",
        "FlightDeckAIDisabled=True",
        "UnlimitedFuel=False",
        "Stores=Full",
        "CrewSkill=Trained",
        "Morale=3",
        f"GeoPosition={lat:.3f},{lon:.3f},grounded",
        "Nation=China",
        "Heading=90",
        "CustomAirGroup=True",
        "FlightDeck_AmmoCapacity=1000000/1000000",
    ]
    for unit_type, count in sorted(stock.items()):
        lines.append(f"{unit_type}=Squadron1,{count}")
    lines.append("")
    return "\n".join(lines)


def civ_route_block(
    index: int,
    start_time: int,
    airbase_section: str,
    unit_type: str,
    loadout: str,
    max_units: int,
    waypoints: str,
) -> str:
    return "\n".join(
        [
            f"[CivilianRoute{index}]",
            f"StartTime={start_time}",
            "Taskforce=Taskforce2",
            f"SpawnFrom={airbase_section}",
            f"DespawnAt={airbase_section}",
            "UnitType=Aircraft",
            f"AllowedUnits={unit_type}",
            "AllowedNations=all",
            f"AllowedLoadouts={loadout}",
            "EnableWeaponsAtWaypoint=2",
            f"MaxUnits={max_units}",
            f"SpawnInGroupsOf={max_units}",
            "SpawnInterval=1",
            f"Waypoints={waypoints}",
            "",
        ]
    )


def remove_sections(text: str, names: set[str]) -> str:
    lines = text.splitlines(keepends=True)
    out: list[str] = []
    i = 0
    while i < len(lines):
        match = SECTION_RE.match(lines[i].strip())
        if match and match.group(1) in names:
            i += 1
            while i < len(lines) and not SECTION_RE.match(lines[i].strip()):
                i += 1
            continue
        out.append(lines[i])
        i += 1
    return "".join(out)


def set_mission_key(text: str, key: str, value: str) -> str:
    pattern = re.compile(rf"(^\[Mission\]\s*(?:\n(?!\[).*)*?^{re.escape(key)}=)(.*)$", re.M)
    if pattern.search(text):
        return pattern.sub(rf"\g<1>{value}", text, count=1)
    # Insert before closing of [Mission] — after first Mission key block by adding after Difficulty or at end of Mission section.
    mission_match = re.search(r"^\[Mission\]\s*$", text, re.M)
    if not mission_match:
        raise RuntimeError("missing [Mission]")
    insert_at = mission_match.end()
    return text[:insert_at] + f"\n{key}={value}" + text[insert_at:]


def upsert_language_overrides(text: str, land_index: int, long_name: str, short_name: str) -> str:
    long_key = f"Taskforce2LandUnit{land_index}NameOverride"
    short_key = f"Taskforce2LandUnit{land_index}ShortNameOverride"
    for key, value in ((long_key, long_name), (short_key, short_name)):
        pattern = re.compile(rf"^{re.escape(key)}=.*$", re.M)
        line = f"{key}={value}"
        if pattern.search(text):
            text = pattern.sub(line, text, count=1)
        else:
            text = re.sub(
                r"^(\[Language_en\])\s*$",
                rf"\1\n{line}",
                text,
                count=1,
                flags=re.M,
            )
    return text


def build_routes_from_waves(
    sections: dict[str, dict[str, str]],
    airbase_section: str,
) -> tuple[list[str], dict[str, int]]:
    aircraft = {
        name: values
        for name, values in sections.items()
        if ENTITY_AIR_RE.match(name)
    }
    waves: list[tuple[int, list[str]]] = []
    for name, values in sections.items():
        if not TRIGGER_RE.match(name):
            continue
        if values.get("Condition_Condition1_Type") != "Time":
            continue
        if values.get("Action_SetEnabledStatus") != "True":
            continue
        units = [u.strip() for u in values.get("Action_Units", "").split(",") if u.strip()]
        waves.append((int(values["Condition_Condition1_Time"]), units))
    waves.sort(key=lambda item: item[0])

    route_blocks: list[str] = []
    stock: Counter[str] = Counter()
    route_index = 1
    for start_time, unit_names in waves:
        grouped: dict[tuple[str, str], list[str]] = defaultdict(list)
        for unit_name in unit_names:
            unit = aircraft[unit_name]
            key = (unit["Type"], unit["LoadoutVariant"])
            grouped[key].append(unit_name)
        for (unit_type, loadout), names in grouped.items():
            lead = aircraft[names[0]]
            start = lead["RelativePositionInNM"]
            dest = lead.get("Waypoints", "").split("|")[0]
            waypoints = f"{start}|{dest}"
            count = len(names)
            stock[unit_type] += count
            route_blocks.append(
                civ_route_block(
                    route_index,
                    start_time,
                    airbase_section,
                    unit_type,
                    loadout,
                    count,
                    waypoints,
                )
            )
            route_index += 1
    return route_blocks, dict(stock)


def transform_surface_mission(path: Path, mission_number: int) -> None:
    text = path.read_text(encoding="utf-8-sig")
    sections = parse_sections(text)

    # Remove enable-wave triggers and staged aircraft (keep KJ-100A).
    remove: set[str] = set()
    for name, values in sections.items():
        if TRIGGER_RE.match(name) and values.get("Action_SetEnabledStatus") == "True":
            remove.add(name)
        if ENTITY_AIR_RE.match(name) and values.get("Type") != "plaaf_kj100a":
            remove.add(name)
    text = remove_sections(text, remove)
    sections = parse_sections(text)

    # Renumber remaining Taskforce2Aircraft (KJ only) to Aircraft1.
    kj_names = sorted(
        (name for name in sections if ENTITY_AIR_RE.match(name)),
        key=lambda name: int(ENTITY_AIR_RE.match(name).group(1)),
    )
    if len(kj_names) != 1:
        raise RuntimeError(f"{path.name}: expected one KJ-100A, found {kj_names}")
    if kj_names[0] != "Taskforce2Aircraft1":
        text = text.replace(f"[{kj_names[0]}]", "[Taskforce2Aircraft1]", 1)

    # Renumber triggers after removals.
    sections = parse_sections(text)
    trigger_names = sorted(
        (name for name in sections if TRIGGER_RE.match(name)),
        key=lambda name: int(TRIGGER_RE.match(name).group(1)),
    )
    # Two-pass rename avoids Trigger7->Trigger6 colliding with existing Trigger6.
    temp_map = {old: f"__TriggerTmp{i}__" for i, old in enumerate(trigger_names, start=1)}
    final_map = {
        temp: f"Trigger{i}" for i, temp in enumerate(temp_map.values(), start=1)
    }
    for old, temp in temp_map.items():
        text = text.replace(f"[{old}]", f"[{temp}]", 1)
        text = re.sub(rf"\b{re.escape(old)}\b", temp, text)
    for temp, final in final_map.items():
        text = text.replace(f"[{temp}]", f"[{final}]", 1)
        text = re.sub(rf"\b{re.escape(temp)}\b", final, text)

    sections = parse_sections(text)
    land_indices = [
        int(LAND_RE.match(name).group(1))
        for name in sections
        if LAND_RE.match(name)
    ]
    next_land = max(land_indices, default=0) + 1
    airbase_section = f"Taskforce2LandUnit{next_land}"
    lat, lon = AIRBASE_COORDS[mission_number]

    # Rebuild routes from ORIGINAL file waves before removal — re-parse original.
    original = parse_sections(path.read_text(encoding="utf-8-sig"))
    route_blocks, stock = build_routes_from_waves(original, airbase_section)
    if not stock:
        raise RuntimeError(f"{path.name}: no combat stock derived from waves")

    long_name, short_name = AIRBASE_NAMES[mission_number]
    text = upsert_language_overrides(text, next_land, long_name, short_name)

    # Append airbase + routes at end of file.
    text = text.rstrip() + "\n\n" + airbase_block(next_land, lat, lon, stock)
    text += "\n".join(route_blocks)

    text = set_mission_key(text, "NumberOfTaskforce2Aircraft", "1")
    text = set_mission_key(text, "NumberOfTaskforce2LandUnits", str(next_land))
    sections = parse_sections(text)
    trigger_count = sum(1 for name in sections if TRIGGER_RE.match(name))
    text = set_mission_key(text, "NumberOfTriggers", str(trigger_count))
    text = set_mission_key(text, "NumberOfCivilianRoutes", str(len(route_blocks)))

    # Soft-update start message wording if present.
    text = text.replace("finite pre-positioned flights", "finite airfield-launched military sorties")
    text = text.replace("finite staged air waves", "finite airfield-launched military sorties")
    text = text.replace(
        "Enemy aircraft are finite pre-positioned flights.",
        "Enemy combat aircraft launch from a mainland PLAN airfield under coastal SAM cover; land units and aircraft are optional kills.",
    )

    path.write_text(text if text.endswith("\n") else text + "\n", encoding="utf-8")


def transform_m5(path: Path) -> None:
    """Replace single Cross Slot with full M4/M6 coastal set, then apply airbase conversion."""
    text = path.read_text(encoding="utf-8-sig")
    # Replace existing LandUnit1 block and ensure LU2-4 coastal units exist before airbase transform.
    coastal_text = "".join(
        land_unit_block(index, unit_type, lat, lon)
        for index, (unit_type, lat, lon) in enumerate(M5_COASTAL, start=1)
    )
    text = re.sub(
        r"\[Taskforce2LandUnit1\]\n(?:(?!\[).*\n)*",
        coastal_text,
        text,
        count=1,
    )
    # Language overrides for new coastal units.
    overrides = {
        1: ("Zhoushan coastal surveillance radar", "Cross Slot radar"),
        2: ("Zhoushan coastal missile proxy", "Rubezh ASHM proxy"),
        3: ("Zhoushan legacy SAM proxy", "SA-2 proxy"),
        4: ("Zhoushan short-range SAM proxy", "SA-8 SHORAD proxy"),
    }
    for index, (long_name, short_name) in overrides.items():
        text = upsert_language_overrides(text, index, long_name, short_name)
    text = set_mission_key(text, "NumberOfTaskforce2LandUnits", "4")
    # Update description snippets.
    text = text.replace(
        "one notional coastal radar site",
        "a layered coastal-defence group protecting a PLAN airfield",
    )
    path.write_text(text if text.endswith("\n") else text + "\n", encoding="utf-8")
    transform_surface_mission(path, 5)


def transform_m7(path: Path) -> None:
    text = path.read_text(encoding="utf-8-sig")
    sections = parse_sections(text)
    tu = sections.get("Taskforce2Aircraft1")
    if not tu or tu.get("Type") != "wp_tu-142m":
        raise RuntimeError("M7 missing Tu-142")
    land_indices = [
        int(LAND_RE.match(name).group(1))
        for name in sections
        if LAND_RE.match(name)
    ]
    next_land = max(land_indices) + 1
    airbase_section = f"Taskforce2LandUnit{next_land}"
    lat, lon = AIRBASE_COORDS[7]
    stock = {"wp_tu-142m": 1}
    waypoints = f"{tu['RelativePositionInNM']}|{tu['Waypoints']}"
    # Remove Tu-142 aircraft section.
    text = remove_sections(text, {"Taskforce2Aircraft1"})
    long_name, short_name = AIRBASE_NAMES[7]
    text = upsert_language_overrides(text, next_land, long_name, short_name)
    text = text.rstrip() + "\n\n" + airbase_block(next_land, lat, lon, stock)
    text += civ_route_block(
        1,
        60,
        airbase_section,
        "wp_tu-142m",
        "ASW",
        1,
        waypoints,
    )
    text = set_mission_key(text, "NumberOfTaskforce2Aircraft", "0")
    # Remove NumberOfTaskforce2Aircraft key if 0? Keep explicit 0 or remove — declared sections allow 0 with key.
    text = set_mission_key(text, "NumberOfTaskforce2LandUnits", str(next_land))
    text = set_mission_key(text, "NumberOfCivilianRoutes", "1")
    text = text.replace("two finite ASW air flights", "one airfield-launched Tu-142 ASW sortie and one shipborne Ka-27")
    path.write_text(text if text.endswith("\n") else text + "\n", encoding="utf-8")


def main() -> None:
    transform_m5(MISSIONS / "05 Sensor Shadow.ini")
    for number, filename in [
        (4, "04 Island Screen.ini"),
        (6, "06 Coastal Spear.ini"),
        (9, "09 Strait Pressure.ini"),
        (10, "10 Pacific Shield.ini"),
    ]:
        transform_surface_mission(MISSIONS / filename, number)
    transform_m7(MISSIONS / "07 Northern Intercept.ini")
    print("Applied enemy airbase conversion to M4-M7, M9-M10")


if __name__ == "__main__":
    main()
