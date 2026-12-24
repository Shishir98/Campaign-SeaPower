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

- [x] F-22 Raptor `3418252667` is installed. Campaign ID is locked to `usaf_f-22_s5` (ServiceDate 2017). `usaf_f-22_s6` starts in 2026 and is unused.
- [ ] Enable Workshop `3418252667` in Sea Power Mod Manager. The folder is downloaded, but `usersettings.ini` currently has no load-order entry.
- [ ] Regenerating `Unit-Inventory.csv` with a 2025 date screen remains later work
- [ ] Run `missions/test_f35b_nimitz.ini`. Installed Nimitz `AircraftSupported` is commented out; ship the override only if F-35B is ignored
- [ ] Confirm 0.9.0 override / file-layer syntax only if the F-35B test requires it
- [ ] Audit YJ-21, YJ-18, SM-6, LRASM, NSM, Zircon, DF-21D, DF-26B ammunition IDs and ranges
- [ ] Search for a Bastion launcher ID
- [ ] Confirm Shandong stand-in and JMSDF Kongo / Izumo / Soryu availability
- [ ] Confirm the 0.9 auto play area, especially Mission 6 Guam / DF-26
- [ ] Confirm Taskforce3 / RoC alliance behaviour in-game
- [ ] Confirm terrain clearance of authored land coordinates
- [ ] Run every sandbox mission and fill the results table
- [ ] Load the campaign, check Builder prices and flags
- [ ] Play each mission once, then a fresh-save campaign run
- [ ] Ask Euromod's author before publishing any Nimitz override

## Open runtime blockers

- [ ] ASBM / hypersonic hits on moving ships
- [ ] Purchased-submarine persistence
- [ ] F-22 radar after 0.9.0
- [ ] F-35B launch and recovery on Nimitz
- [ ] Mixed-mod balance
