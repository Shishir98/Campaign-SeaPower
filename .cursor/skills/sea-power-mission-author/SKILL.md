---
name: sea-power-mission-author
description: Author and edit Sea Power Task Force Mode mission INIs, tactical groups, EMCON waypoints, triggers, and campaign config for the 2025 Pacific Shield campaign. Use when creating, modifying, or debugging mission .ini files, surface_tactical_groups.ini, or campaign.ini.
---

# Sea Power Mission Author

## Authority & Design Rules

Follow this authority order when editing missions:
1. Campaign premise (`2025` Taiwan crisis, U.S.-led coalition against the PLA and a Russian Pacific plus Northern Fleet force).
2. Local Sea Power / Workshop database (`Unit-Inventory.csv`) and the required Workshop IDs in `Documents/README.md`.
3. `Documents/Campaign-Design.md` and `Documents/sea_power_2025_campaign_source_of_truth.md`.
4. Hand-edited files under `campaigns/pacific-shield/`. Do not re-run `tools/generate_2025_campaign.py`.

Key invariants:
- Use 2025-capable platforms from the required mods. F-22 is `usaf_f-22_s5` from Workshop `3418252667`. Do not use `usaf_f-22_s6`; that airframe starts in 2026.
- Use `;` for INI comments (not `#`).
- Every hostile surface ship belongs to one 1–4 ship tactical group in `campaigns/pacific-shield/surface_tactical_groups.ini`.
- All hostile surface ships and submarines start in EMCON (`RadarsActive=False`).
- Player Air Tasking slots (`Slot=1` CAP and `Slot=1` Recon) start with `RadarsActive=False`. E-2D airborne aircraft use `LoadoutVariant=AEW` while RSA wins the current load order.
- Named `[Taskforce1_Objectives]` replace the old `Main` kill-box. Missions 1, 3, 5, 6, and 10 enforce survive/arrive/neutral rules. Missions 3 and 10 declare Taskforce3 Friendly/Hostile relations.
- Sea Power 0.9 auto-generates play areas; do not restore the old play-area TODO comment.

## Editing Workflow

1. Inspect the target mission in `campaigns/pacific-shield/missions/`, its entry in `campaigns/pacific-shield/campaign.ini`, and its group definition in `campaigns/pacific-shield/surface_tactical_groups.ini`.
2. Make edits to mission entities, waypoints, triggers, or tactical groups. Keep `[Mission]` counts (`NumberOfTaskforce*`, `NumberOfNeutral*`, `NumberOfTriggers`) exact.
3. **Validate immediately:**
   ```bash
   python validate_pacific_shield.py
   python -m unittest discover -s tests -v
   ```
4. Fix any static errors before finishing. Do not claim runtime behavior is verified unless observed in-game.
