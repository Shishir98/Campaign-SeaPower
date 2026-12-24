---
name: sea-power-briefing-polish
description: Synchronize and polish Sea Power mission briefings (BriefingText_en.xml), campaign.ini descriptions, and mission INI popup messages so player-facing text matches actual mission forces, dates, and objectives. Use when editing briefings, MissionIntro_en, Taskforce1StartMessage, or preparing release copy.
---

# Sea Power Briefing Polish

## Synchronization Rules

Every mission's player-facing text spans three places that must agree on date, operating area, required kills, escort arrival, and coastal presence:
1. `campaigns/pacific-shield/campaign.ini` (`Name_en`, `Description_en`, `MissionIntro_en`)
2. `campaigns/pacific-shield/missions/<NN Name>.ini` (`[Language_en]` `Name`, `Description`, `Taskforce1StartMessage`, `Objective_*`)
3. `campaigns/pacific-shield/missions/<NN Name>_briefing/BriefingText_en.xml`

## Polish Guidelines

- **Match actual mission forces:** Only describe coastal systems, submarines, or facilities that actually appear in that mission (avoid copying late-campaign `Rubezh`/`SA-2`/`SA-8` boilerplate into early missions that only have a `Cross Slot` radar).
- **Separate dev notes from player copy:** Keep `[UNKNOWN]` / *"runtime behavior unverified"* caveats in `Documents/` rather than in-universe naval briefings when preparing player-facing releases.
- **Preserve validator requirements:**
  - `BriefingText_en.xml` must be valid XML (`<Grid><TextBlock>...</TextBlock></Grid>`).
  - Include the mission's exact date in a format recognized by `check_briefing_date`.
  - State the required hostile kill policy accurately and only name objectives that the mission triggers enforce: Mission 1 neutrals survive; Mission 3 convoy arrival and Taiwan survive; Mission 5 Kadena and Type 12 survive; Mission 6 Guam survive; Mission 10 Taiwan survive. Flagship survival is required on every mission.
  - Do not leave player-facing `TODO-PC` notes in briefings.

## Verification

After editing any briefing or `[Language_en]` entry, run:
```bash
python validate_pacific_shield.py
python -m unittest discover -s tests -v
```
