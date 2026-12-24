---
name: sea-power-playtest-triage
description: Plan, record, and triage in-game Sea Power playtests on a fresh save, including purchased-submarine persistence, triggers, airbase operations, EMCON, and economy balance. Use when logging runtime observations, investigating in-game bugs, or updating Tasks.md and Campaign-Reference.md with [RUNTIME] results.
---

# Sea Power Playtest Triage

## Pre-Test Setup

- Always test on a **fresh campaign save**.
- Record exact game version, build number, and active Workshop load order before logging results.
- Never upgrade `[FILE]` or `[UNKNOWN]` claims to `[RUNTIME]` without direct in-game observation.

## Priority Verification Checklist

1. **Purchased-submarine persistence (Release Blocker):**
   - Check separately: (a) UI exposes submarine placement in `Zone_SubmarineDeployment`, (b) purchased submarine spawns in-mission, (c) player has control, (d) losses/damage/loadouts carry over across missions.
   - Test both base-game (`jmsdf_ss_yushio`) and modded (`usn_ssn_*`, `ran_ssg_collins`) hulls.
2. **Objectives & triggers:**
   - Verify named objectives: Mission 1 neutrals, Mission 3 convoy arrival and Taiwan survive, Mission 5 Kadena/Type 12 survive, Mission 6 Guam survive, Mission 10 Taiwan survive, and flagship loss on every mission.
3. **EMCON, AI & coastal proxies:**
   - Check whether generated player ships inherit `RadarsActive=False`, whether `Nation=China` overrides work on `wp_asc_rubezh`, `wp_sam_site_sa-2`, and `wp_sa-8_launcher`, and whether KJ-100A / staged air waves activate as timed.
4. **Airbase prep, Air Tasking & economy:**
   - Verify `TaskForceModeAirbaseSection` prep/launch/recovery, `Slot=1` CAP/Recon placement, `MaxLoadoutYear=2025` enforcement, E-2D `AEW` loadouts, and Easy/Moderate/Difficult point progression.

## Logging Results

1. Update `Documents/Tasks.md` checkboxes and status notes with observed outcomes.
2. Move verified mechanics from "Still unverified in-game" to `[RUNTIME]` in `Documents/Campaign-Reference.md`.
3. If an INI or roster fix is applied, re-run `python validate_pacific_shield.py` and `python -m unittest discover -s tests -v`.
