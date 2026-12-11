---
name: sea-power-mission-author
description: Author and edit Sea Power Task Force Mode mission INIs, tactical groups, EMCON waypoints, triggers, and campaign config for the 2005 Pacific Shield campaign. Use when creating, modifying, or debugging mission .ini files, surface_tactical_groups.ini, or campaign.ini.
---

# Sea Power Mission Author

## Authority & Design Rules

Follow this authority order when editing missions:
1. Campaign premise (`2005` Western Pacific, China-focused with alternate-history Soviet surface group from Mission 3; no North Korean forces).
2. Local Sea Power / Workshop database (`Unit-Inventory.csv`).
3. `Documents/Campaign-Design.md` and `Documents/sea_power_2005_campaign_source_of_truth.md`.

Key invariants:
- No post-2005 platforms or weapons (e.g. Type 052C, Project 956EM, YJ-62, HY-3).
- Use `;` for INI comments (not `#`).
- Every hostile surface ship belongs to one 2–4 ship tactical group in `campaigns/pacific-shield/surface_tactical_groups.ini`, with echelon bands from the player anchor: `FirstContact` >= 85 NM, `SecondEchelon` >= 110 NM, `Rear` >= 150 NM. Keep `wp_rkr_slava` rearmost in its `Rear` group.
- All hostile surface ships and submarines start in EMCON (`RadarsActive=False`). Forward pickets cycle radar via waypoint `/SetSensors,SurfaceSearch_On` and `/SetSensors,AirSearch_Off,SurfaceSearch_Off`.
- Player Air Tasking slots (`Slot=1` CAP and `Slot=1` Recon) start 15–55 NM forward/flank of `Taskforce1Vessel1` with `RadarsActive=False`.
- Victory triggers require destroying every hostile surface ship (plus the Han submarine in Missions 3, 9, and 10) and player surface-ship arrival in escort missions. Neutral traffic, enemy aircraft, and land units are optional.

## Editing Workflow

1. Inspect the target mission in `campaigns/pacific-shield/missions/`, its entry in `campaigns/pacific-shield/campaign.ini`, and its group definition in `campaigns/pacific-shield/surface_tactical_groups.ini`.
2. Make edits to mission entities, waypoints, triggers, or tactical groups. Keep `[Mission]` counts (`NumberOfTaskforce*`, `NumberOfNeutral*`, `NumberOfTriggers`) exact.
3. **Validate immediately:**
   ```bash
   python validate_pacific_shield.py
   python -m unittest discover -s tests -v
   ```
4. Fix any static errors before finishing. Do not claim runtime behavior is verified unless observed in-game.
