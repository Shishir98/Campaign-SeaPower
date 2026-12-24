#!/usr/bin/env python3
"""Desk-check planned 2025 Pacific Shield unit IDs against Unit-Inventory.csv.

This does not regenerate the inventory. Re-run it after you rebuild
Unit-Inventory.csv on the Windows PC that has the game install and Workshop mods.
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path

# Planned IDs from the 24 Dec 2026 conversion plan, plus confirmed inventory
# aliases where the plan used a shortened or guessed filename.
PLANNED_IDS = [
    "plan_cv_fujian_rsa",
    "plan_cv_type_003",
    "plan_cv_liaoning",
    "plan_type_055_2020",
    "plan_type_055_2026",
    "plan_type_052d_p3",
    "plan_type_052d_p4",
    "plan_type_052c",
    "plan_type_054a_p5",
    "plan_type_054b_p1",
    "plan_ffg_type_054b",
    "plan_type_056a",
    "plan_ssn_type_093a_rsa",
    "plan_ssn_type_093b_rsa",
    "plan_ss_type_039b",
    "wp_ss_improved_kilo",
    "plaaf_j-16",
    "plaaf_j-10c",
    "plaaf_j-11b",
    "plan_j-35",
    "plan_j-15t",
    "plan_j-15dt",
    "plaaf_h-6k_late",
    "plaaf_h-6j",
    "plaaf_h-6n",
    "plaaf_kj-500",
    "plan_kj-600",
    "plan_y-9fq",
    "plan_z-20f",
    "plan_z-9d",
    "pla_yj-12_tel",
    "pla_yj-62_tel",
    "pla_hq-9b_tel",
    "pla_hq-9c_tel",
    "pla_hq-16a_tel",
    "pla_hq-16b_tel",
    "pla_df-21d_tel",
    "pla_df-26b_tel",
    "pla_cj-10_tel",
    "china_small_airbase",
    "china_large_airbase",
    "china_yj12_launcher",
    "wp_rkr_varyag_12",
    "wp_rkr_slava_16",
    "wp_bpk_udaloy3",
    "wp_bpk_udaloy_98",
    "rfn_ffg_22350_1-4",
    "rfn_ffg_22350_5-8",
    "wp_skr_admiral_gorshkov_rsa",
    "rfn_cvt_20380_3-6",
    "rfn_cvt_20380_7-12",
    "rfn_cvt_20385",
    "wp_ssgn_yasen_m",
    "wp_ssgn_yasen",
    "wp_su-30sm",
    "wp_su-35s",
    "wp_mig-31k",
    "wp_ka_27m",
    "wp_mig-29kr",
    "wp_su-33",
    "wp_su-33m",
    "wp_bal",
    "ru_cv_kuznetsov",
    "usn_cvn_nimitz_2025",
    "usn_cvn_ford",
    "usn_cg_bunker_hill_vls_2024",
    "usn_ddg_burke_f2a_091_sewip",
    "usn_ddg_burke_f1_052_late",
    "usn_ddg_burke_f3_125",
    "usn_lcs_freedom_suw_late",
    "usn_lha_tripoli",
    "usn_lhd_wasp",
    "usn_ssn_virginia_block3",
    "usn_ssn_virginia_block4",
    "usn_fa-18e_blk3",
    "usn_fa-18f_blk3",
    "usn_f-35c",
    "usmc_f-35b",
    "usn_ea-18g",
    "usn_e-2d",
    "usn_p-8a",
    "usn_mh-60r",
    "usn_mh-60s",
    "usmc_mv-22b",
    "raaf_f-35a",
    "jmsdf_ddg_maya",
    "jmsdf_ddg_atago",
    "jmsdf_ffg_mogami",
    "jmsdf_dd_asahi",
    "jp_12ssmht",
    "ran_ddg_hobart",
    "ran_ffh_anzac",
    "ran_lhd_canberra",
    "usn_ddg_kidd",
    "usn_ffg_oliver_hazard_perry",
    "usn_ffg_oliver_hazard_perry_mlu",
    "rocn_ss_hai_shih",
    "usaf_f-16a",
    "usa_mim_104f_mse_tel",
    "usa_harpoon_launcher_RGM84D",
    "usa_airbase",
    "nato_small_airbase",
    "civ_ms_roro_a",
    "civ_ms_roro_ferry",
    "wp_tu-22m2",
]

# Guessed or shortened IDs from the plan that are not inventory filenames.
PLAN_ALIASES = {
    "plan_cv_shandong": "plan_cv_liaoning",
    "plan_type_055": "plan_type_055_2020 / plan_type_055_2026",
    "plan_type_052d": "plan_type_052d_p3 / plan_type_052d_p4",
    "plan_type_054a": "plan_type_054a_p5",
    "plan_type_054b": "plan_type_054b_p1 / plan_ffg_type_054b",
    "plan_ssn_type_093a": "plan_ssn_type_093a_rsa",
    "plan_ssn_type_093b": "plan_ssn_type_093b_rsa",
    "plaaf_h-6k": "plaaf_h-6k_late",
    "plan_y-9": "plan_y-9fq",
    "pla_hq-16_tel": "pla_hq-16a_tel / pla_hq-16b_tel",
    "rfn_ffg_22350_1": "rfn_ffg_22350_1-4",
    "rfn_cvt_20380": "rfn_cvt_20380_3-6 / rfn_cvt_20380_7-12",
    "wp_bastion": "(not indexed)",
}

EXPECTED_PROVIDERS = {
    "3629144864": "Euromod - Main Pack (weapons library; may have no unit rows)",
    "3390330875": "Euromod - Modern US Navy",
    "3737267013": "US Naval Aviation",
    "3413868677": "[RSA] Red Storm Arsenal",
    "3775128499": "Modern PLAN Systems",
    "3812111085": "Modern PLAAF Systems",
    "3733719765": "PLA Land Unit Pack",
    "3597650470": "Russian Navy 21",
    "3468260539": "Russian Submarines",
    "3695809489": "Euromod - Japan JMSDF Modern Navy",
    "3820759806": "Euromod - Modern Royal Australian Navy",
    "3470643173": "Type 12 SSM-ER Coastal Missile Complex",
    "3607989779": "F-35C Lightning II Alt. Loadouts",
    "3838296454": "Modern Russian Air & Naval Pack",
    "3418252667": "F-22 Raptor (by misaka)",
    "3726962737": "USAF Tanker Pack (KC series)",
    "3438479626": "Admiral Kuznetsov + Su-33 mod",
    "3416372890": "MiG-29A & F-16A pack",
}


def load_inventory(path: Path) -> tuple[dict[str, list[dict[str, str]]], set[str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    by_id: dict[str, list[dict[str, str]]] = defaultdict(list)
    providers: set[str] = set()
    for row in rows:
        by_id[row["unit_id"]].append(row)
        providers.add(row["variant_provider"])
    return by_id, providers


def year_in_range(service_date: str, year: int) -> str:
    raw = (service_date or "").strip()
    if not raw:
        return "unknown"
    start_s, _, end_s = raw.partition("|")
    try:
        start = int(start_s) if start_s else 0
    except ValueError:
        return "unknown"
    try:
        end = int(end_s) if end_s else 0
    except ValueError:
        end = 0
    if start and start > year:
        return "outside"
    if end and end < year:
        return "outside"
    if start or end:
        return "in_range"
    return "unknown"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
    )
    parser.add_argument("--year", type=int, default=2025)
    args = parser.parse_args()
    inventory_path = args.root / "Unit-Inventory.csv"
    if not inventory_path.is_file():
        print(f"ERROR: missing {inventory_path}", file=sys.stderr)
        return 1

    by_id, providers = load_inventory(inventory_path)
    missing = [unit_id for unit_id in PLANNED_IDS if unit_id not in by_id]
    print(f"Inventory rows: {sum(len(v) for v in by_id.values())}")
    print(f"Unique unit IDs: {len(by_id)}")
    print(f"Screen year: {args.year}")
    print()
    print("== Planned providers ==")
    for provider, name in EXPECTED_PROVIDERS.items():
        status = "PRESENT" if provider in providers else "ABSENT"
        print(f"{status:7} {provider}  {name}")
    print()
    print("== Confirmed planned IDs ==")
    for unit_id in PLANNED_IDS:
        records = by_id.get(unit_id)
        if not records:
            continue
        refs = ",".join(sorted({row["reference"] for row in records}))
        mods = ",".join(sorted({row["variant_provider"] for row in records}))
        dates = ",".join(
            sorted({row["service_date"] or row["general_service_date"] or "?" for row in records})
        )
        screens = ",".join(
            sorted({year_in_range(row["service_date"] or row["general_service_date"], args.year) for row in records})
        )
        print(f"{unit_id}  provider={mods}  refs={refs}  dates={dates}  {args.year}={screens}")
    print()
    print("== Planned IDs not found ==")
    if missing:
        for unit_id in missing:
            print(unit_id)
    else:
        print("(none)")
    print()
    print("== Plan aliases / guessed IDs ==")
    for guessed, actual in PLAN_ALIASES.items():
        found = guessed in by_id
        print(f"{guessed}  inventory_exact={found}  use={actual}")
    f22 = [unit_id for unit_id in by_id if "f-22" in unit_id.lower() or "f22" in unit_id.lower()]
    tankers = [
        unit_id
        for unit_id in by_id
        if any(token in unit_id.lower() for token in ("kc-46", "kc-135", "kc46", "kc135"))
    ]
    print()
    print("== F-22 / tanker filename scan ==")
    print("F-22 IDs:", ", ".join(f22) if f22 else "(none)")
    print("KC tanker IDs:", ", ".join(tankers) if tankers else "(none)")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
