---
name: sea-power-unit-auditor
description: Audit Sea Power units, variants, service dates, weapon/magazine/ammunition links, Workshop dependencies, and Task Force Builder pricing against Unit-Inventory.csv. Use when adding or reviewing units in player_task_force_roster.ini, enemy_theater_roster.ini, or Campaign-Reference.md.
---

# Sea Power Unit Auditor

## Audit Workflow

When adding, replacing, or auditing a unit for the 2025 Pacific Shield campaign:

1. **Check `Unit-Inventory.csv`** for exact `unit_id`, `reference` (`Variant*` or `Squadron*`), `variant_provider`, `load_order_status` (`base_game` or `enabled`), and stated service dates.
2. **Verify 2025 eligibility:**
   - Reject variants whose service window ends before 2025 or starts after the mission date, except documented Taiwan proxies such as Kidd and OHP MLU.
   - Required Workshop IDs are listed in `Documents/README.md`. F-22 Raptor `3418252667` ships `usaf_f-22` (2005), `usaf_f-22_s5` (2017), and `usaf_f-22_s6` (2026). The 2025 campaign uses `usaf_f-22_s5`.
3. **Inspect the unit definition `.ini`:**
   - Confirm every `WeaponSystem` links to a valid magazine and resolvable ammunition `.ini` (catch unlinked magazines like `usn_dd_spruance_vls_lamps-3`).
   - Record missile `MaxLaunchRange` (NM), torpedo run ranges, and gun `MaxRange` (converted at `1 NM = 1,852 m`).
   - Check whether `[TaskForce] TaskForceCost` exists; if absent on a modded player unit, assign an explicit `|<points_cost>` override in `campaigns/pacific-shield/player_task_force_roster.ini`.
4. **Update documentation & validate:**
   - Record findings in `Documents/Campaign-Reference.md` using evidence labels: `[DOCUMENTED]`, `[FILE]`, `[RUNTIME]`, `[UNKNOWN]`.
   - Document any new Workshop package ID in the dependency table.
   - Run:
     ```bash
     python validate_pacific_shield.py
     python -m unittest discover -s tests -v
     ```
