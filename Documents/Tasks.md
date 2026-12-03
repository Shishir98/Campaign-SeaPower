# Pacific Shield campaign tasks

## Project scope

Build a complete, four-mission linear Task Force Mode campaign set in a fictional early-2000s Western Pacific crisis. The player commands a persistent U.S.-led coalition force against China and North Korea. Selected mods will be required; a vanilla version is not planned.

Do not edit base-game or Workshop files. Tasks 1 and 2 (audit and design) are complete: the dependency set, roster, prices, mission orders of battle and economy are decided (see `Mod-Unit-Audit.md` and `Campaign-Design.md`). All four mission files are authored; the latest briefing, force, traffic and convoy revisions require in-game verification and balancing.

## 1. Audit game, mods and units

- [x] Record the installed game version and inspect the base-game Pacific Strike Task Force campaign and relevant installed mod campaigns as read-only examples.
- [x] Confirm the campaign is discovered and launches from the current local mod folder. (User playtest, 1 December 2026.)
- [ ] Record which Workshop mods are active and their effective load order during a reproducible playtest.
- [x] Investigate candidate mods and decide the final six-pack dependency set: Euromod Modern US Navy, Euromod Main Pack, US Naval Aviation, PLAN Pack, PLAAF Aircraft Pack, Korean Crisis (`3390330875`, `3629144864`, `3737267013`, `3775128499`, `3812111085`, `3596064869`).
- [ ] Test the required set loading together in-game with a reproducible load order; do not assume installed/enabled means it loads correctly.
- [x] Record each selected mod's Workshop link, manifest/version identifier, purpose and prerequisites (`Mod-Unit-Audit.md` dependency table).
- [x] Select a consistent early-2000s campaign date based on available units.
- [x] Create a source-linked screening inventory and document date, source-collision, missing-definition and pricing limitations.
- [x] Decide the exact unit IDs, variants/squadrons, nations and service dates for the coalition roster and enemy/neutral order of battle, cross-checked against source files. Actual loadout contents, weapons and in-game appearance still need in-game confirmation (tracked under Task 4).
- [x] Decide Task Force costs for every purchasable modded unit (explicit campaign overrides) and rely on the game's computed price for base-game units, matching the reference campaign's approach.
- [x] Identify gaps (North Korea, Australia, JMSDF helicopters) and resolve them with documented decisions rather than leaving them open.

## 2. Design campaign and progression

Depends on the unit and mod audit.

- [x] Define campaign narrative, rules of engagement and geographic progression using the existing four-mission arc.
- [x] Draft each mission's geometry, enemy and neutral contacts, objectives and timing, now using the decided order of battle (not placeholder unit IDs).
- [x] For each mission, specify briefing, date, location, starting geometry, task force anchor, orders of battle, neutral traffic, timing, objectives and failure conditions. (Actual mission-file triggers are built in Task 4.)
- [x] Define the coalition roster, prices, commander settings, starting points and point cap in `player_task_force_roster.ini`, `enemy_theater_roster.ini` and `commander_settings.ini`; no mission prescribes particular ships.
- [x] Design mission rewards, cap increases, unlocks, repair and rearm availability, Builder access and three difficulty presets, matching the reference campaign's per-difficulty structure.
- [ ] Confirm in-game which missions actually support aircraft, submarines and optional air tasking/airbase preparation (the roster includes all three; runtime deployment behavior is untested).
- [ ] Check that mission threats and objectives remain achievable with a player-built force and with losses carried forward (play-testing, Task 4 onward).

### Mission outlines

- [x] **1. Contact in the South China Sea:** patrol, identify contacts and handle a dangerous Chinese encounter.
- [x] **2. Lifeline to the North:** protect a regional convoy against North Korean threats.
- [x] **3. Northern Warning:** respond to a Sea of Japan incursion amid rising submarine and air threats.
- [x] **4. Pacific Shield:** protect coalition forces during the decisive Chinese-led escalation and resolve the crisis.

## 3. Establish campaign structure

Depends on confirming local mod discovery and the design.

- [x] Investigate the intended local mod root: guide text is split between `StreamingAssets/<ModName>/` (matches current placement, used twice in the guide and by `original`) and `StreamingAssets/user/<ModName>/` (one checklist line; conflicts with the real `user` folder's documented save-sync purpose). Decision: keep current placement.
- [x] Confirm in-game that the campaign appears in the selection list and launches. (User playtest, 1 December 2026.)
- [x] Create campaign metadata and the campaign folder structure using working local examples and the official guide.
- [x] Create campaign configuration (`campaign.ini`), commander settings and purchase roster with verified references and modded-unit prices.
- [x] Configure Task Force Mode, difficulty presets, progression (4 linear missions with `Parents`/`RequiredResult=CostlyVictory`) and correctly rooted mission paths.
- [ ] Add localization or art only where needed and supported by verified examples. (Not needed yet: English-only, no custom art/ribbons added.)

## 4. Build and validate the first playable mission

Depends on campaign structure and the mission design.

- [x] Implement mission 1 (`missions/01 Contact in the South China Sea.ini`) with verified units, briefing, objectives, triggers and a valid player anchor on `Taskforce1Vessel1`. Victory trigger on destroying both `plan_type_053h3_p1` frigates; defeat trigger uses `HasNoUnitsOfType` (Taskforce1, Vessel) rather than a flagship-only check.
- [x] Configure the campaign entry (`[Mission1]`), threat display, Builder, repair, rearm and completion rewards (250 points/cap).
- [x] Launch the campaign with the selected mods and verify campaign discovery, asset loading, Builder use and task force deployment. (User playtest, 1 December 2026: chose Moderate, built a task force, and engaged two Chinese ships and two fighters; reported Mission 1 worked well.)
- [ ] Confirm the debrief, rewards and save/reload behavior. The user reported fighting off the threats, but did not report these specific checks.

### User playtest feedback (1 December 2026)

- The map did not show the engagement area or possible enemy locations. Make the operational area and likely contact areas legible on the map without exposing exact hostile positions; first verify which map annotations the game supports, and use briefing/map geometry as a clear fallback.
- Mission 1's ships were already in engagement range at the start. Give future missions a modest detection/classification window before ships can immediately engage; set distances against actual weapon ranges and avoid making contacts excessively far away. Revisit Mission 1's starting range during balancing.
- Add more variety to enemy ships and aircraft across the campaign, using only audited assets.
- Provide airbases from Mission 2 onward and a map that makes their location and force deployment clear. Verify the supported airbase/aircraft workflow in-game; record any limitation rather than implying untested deployment works.
- At the time of this playtest Mission 2 and later had not yet been implemented; they have since been authored and await play-testing.

## 5. Complete missions and progression

Mission 1 was played successfully by the user, who also reports that Missions 2 and 3 were too easy. The latest revisions to the authored missions have not yet been verified in-game.

- [x] Author Mission 2, its convoy arrival/loss objectives, raiders, air threat, rewards and progression.
- [x] Author Mission 3, its surface objectives, mixed Chinese/North Korean forces, submarine, air threat, rewards and progression.
- [x] Author Mission 4, its fixed seven-ship surface force, air/submarine threats, objectives and final-mission setting.
- [x] Add campaign/briefing-map operating and estimated contact areas, deployment zones and airbase markers; modestly increase Mission 1 surface starting distance.
- [x] Configure airbase preparation and CAP/recon tasking for Missions 2-4 using the installed Pacific Strike examples, with unique flight keys and matching aircraft slots.
- [x] Add pre-mission briefing panes and generated briefing maps for all four missions; add Chinese ships in Missions 2 and 3, spread surface approaches, add neutral ships and aircraft, and reduce the designated Mission 2 convoy to one merchant.
- [ ] Confirm the briefing panes and generated maps appear in the Task Force campaign menu, and verify identification of the designated convoy merchant versus other neutral traffic.
- [ ] Play-test the revised Mission 1 map and range, and Missions 2-4, including generation, objective ordering, convoy attacks and arrival, loss/retry, rewards and progression.
- [ ] Verify map symbols, safe deployment positions, airbase placement, preparation and aircraft launch in-game. Check carrier/ship-assigned and unassigned aircraft, submarines and empty tasking slots.
- [ ] Tune starting distances and enemy strength against real weapon ranges, detection, the varied force builds and playtime; the authored geometry is not a verified balance pass.
- [ ] Check that displayed threat profiles and available air/submarine options match observed behavior.

### Further user feedback

- Briefings appeared only after mission start, not in the Task Force campaign menu.
- Missions 2 and 3 felt too easy with North Korean ships; add Chinese ships to the mix.
- Ships approached from one direction; spread approaches and add neutral ships and aircraft.
- The convoy had too many cargo ships; one designated cargo ship is enough.

The changes above are authored responses, not confirmation of campaign-menu rendering or balanced gameplay. The separate neutral merchants in Mission 2 are background traffic, not convoy objectives.

## 6. Balance and document

Depends on the full campaign being playable.

- [ ] Tune unit and loadout prices, points, cap increases, rewards, repair costs and difficulty presets against gameplay.
- [ ] Test starting-force affordability and the intended repair economy for each offered difficulty.
- [ ] Document installation, activation, required mod IDs and links, verified prerequisites and load order, and tested game/mod versions.
- [ ] Document the fictional setting, player instructions, known conflicts and any period-accuracy or carrier-stores limitations.

## 7. Final validation

Depends on all missions and balancing.

- [ ] Check INI structure, file paths, mission count, unique keys, unlocks, rewards, awards and roster references.
- [ ] Verify every referenced unit, variant, squadron, loadout and modded-unit cost against the selected mod set.
- [ ] Start a fresh save and play all four missions on the documented setup through final completion.
- [ ] Test representative defeat and retry paths, objectives and triggers, debriefs, and mission unlocks.
- [ ] Verify persistence of surviving units, damage, ammunition and points, plus repair, rearm, rewards and unlocks.
- [ ] Record exact tested versions and any blocked or untested checks; never describe static validation as a completed playthrough.

## References

- [Task Force Mode campaign guide](https://steamcommunity.com/sharedfiles/filedetails/?id=3756769210)
- Original concept: `D:\SteamLibrary\steamapps\common\Sea Power\Sea Power_Data\StreamingAssets\USAvChinaNKCustomCampaign\plan.md`. Its references to a Northern Watch scaffold and postponing mission scripting are superseded by this task list.
- Installed base-game example: `D:\SteamLibrary\steamapps\common\Sea Power\Sea Power_Data\StreamingAssets\original\campaigns\pacific-strike-task-force`
- Installed Workshop content: `D:\SteamLibrary\steamapps\workshop\content\1286220`
