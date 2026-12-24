#!/usr/bin/env python3
"""Replace placeholder usaf_f-22a with the real F-22 unit ID after Workshop 3418252667 is installed."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLACEHOLDER = "usaf_f-22a"
WORKSHOP_ID = "3418252667"
DEFAULT_WORKSHOP_ROOT = Path(r"D:\SteamLibrary\steamapps\workshop\content\1286220")
TARGETS = [
    ROOT / "campaigns" / "pacific-shield" / "player_task_force_roster.ini",
    ROOT / "campaigns" / "pacific-shield" / "missions" / "05 Kadena Under Fire.ini",
    ROOT / "campaigns" / "pacific-shield" / "missions" / "06 Second Island Chain.ini",
    ROOT / "campaigns" / "pacific-shield" / "missions" / "09 Philippine Sea Carrier Battle.ini",
    ROOT / "missions" / "test_f22_radar.ini",
    ROOT / "tools" / "generate_2025_campaign.py",
]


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


def discover_f22_id(workshop_root: Path, year: int = 2025) -> str:
    aircraft = workshop_root / WORKSHOP_ID / "aircraft"
    if not aircraft.is_dir():
        raise SystemExit(f"F-22 Workshop folder is missing: {aircraft}")
    eligible: list[tuple[int, str]] = []
    for path in aircraft.glob("*.ini"):
        name = path.stem.casefold()
        if "squadron" in name or "variant" in name:
            continue
        if "f-22" not in name and "f22" not in name:
            continue
        start = squadron_start_year(path.with_name(f"{path.stem}_squadrons.ini"))
        if start is None or start <= year:
            eligible.append((start or 0, path.stem))
    if not eligible:
        raise SystemExit(f"No {year}-legal F-22 aircraft INI found in {aircraft}")
    eligible.sort()
    return eligible[-1][1]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workshop-root", type=Path, default=DEFAULT_WORKSHOP_ROOT)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    real_id = discover_f22_id(args.workshop_root)
    print(f"Confirmed F-22 unit ID: {real_id}")
    for path in TARGETS:
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        if PLACEHOLDER not in text:
            continue
        print(f"{'would replace' if args.dry_run else 'replacing'} {PLACEHOLDER} in {path.relative_to(ROOT)}")
        if not args.dry_run:
            path.write_text(text.replace(PLACEHOLDER, real_id), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
