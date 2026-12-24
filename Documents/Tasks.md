# Pacific Shield 2025 tasks

Running checklist for the 2025 conversion on `feature/2025-conversion`. `main` remains the 2005 campaign.

## Done on this branch

- [x] Phase 0: tag `v2005`, create `feature/2025-conversion`
- [x] Phase 1 desk: [Campaign-Reference-2025.md](Campaign-Reference-2025.md)
- [x] Phase 2 sandbox missions and [Sandbox-Test-Guide.md](Sandbox-Test-Guide.md)
- [x] Phase 3: 2025 validator and tests; missing game install skips terrain and unit-file reads
- [x] Phase 4: 2025 source of truth, mission sheets, Northern Fleet timeline
- [x] Phase 5: campaign shell, roster, airbases, Nimitz override stub
- [x] Phases 6-9: ten mission INIs, briefings, enemy roster notes, tactical groups

## TODO-PC: verify or run on the Windows PC

- [ ] Enable the recommended 2025 mods, including F-22 `3418252667`
- [ ] Regenerate `Unit-Inventory.csv` with a 2025 date screen and re-run `python tools/check_2025_inventory.py --year 2025`
- [ ] Record the real F-22 unit ID and replace placeholder `usaf_f-22a`
- [ ] Open Nimitz / Wasp / Tripoli `AircraftSupported` lists and fill `overrides/usn_cvn_nimitz_2025.ini`
- [ ] Confirm 0.9.0 override / file-layer syntax
- [ ] Audit YJ-21, YJ-18, SM-6, LRASM, NSM, Zircon, DF-21D, DF-26B ammunition IDs and ranges
- [ ] Search for a Bastion launcher ID
- [ ] Confirm Shandong stand-in and JMSDF Kongo / Izumo / Soryu availability
- [ ] Set play areas in the Mission Editor, especially Guam at about 2,500 nm
- [ ] Confirm Taskforce3 / RoC alliance behaviour
- [ ] Confirm terrain clearance of authored land coordinates
- [ ] Run every sandbox mission and fill the results table
- [ ] Load the campaign, check Builder prices and flags
- [ ] Play each mission once, then a fresh-save campaign run
- [ ] Ask Euromod's author before publishing the Nimitz override

## Open runtime blockers

- [ ] ASBM / hypersonic hits on moving ships
- [ ] Purchased-submarine persistence
- [ ] F-22 radar after 0.9.0
- [ ] F-35B launch and recovery on Nimitz
- [ ] Mixed-mod balance
