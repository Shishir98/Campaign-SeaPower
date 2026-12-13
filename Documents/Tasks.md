# Pacific Shield campaign tasks

Single checklist for the current ten-mission campaign. Campaign scope and authored force details are in [Campaign-Design.md](./Campaign-Design.md); asset, dependency and engine evidence is in [Campaign-Reference.md](./Campaign-Reference.md).

**Status:** Ten mission files and briefings, a fixed enemy roster, mission design and a static validator are present. Map graphics, EMCON/detection pacing, high-resolution terrain/deployment-zone placements, enemy airbases with military `CivilianRoute` launches in Missions 4–6 and 9 (Mission 7 keeps `wp_tu-142m` airborne; Mission 10 is now a free-steaming Soviet Kuznetsov CVBG finale with autonomous Flight Deck AI from `t=0`, 18 Su-33s, and a thin four-unit coastal tier), forward-deployed enemy submarines across Missions 2–10, shipborne ASW helicopters and escort sonar cycling, and neutral underwater whale biologics across all ten missions are implemented. The current static validator (`0 errors`) and unit-test suite (`43 tests`) pass; runtime appearance and behavior are not verified. No complete ten-mission playthrough or current runtime acceptance has been recorded. Purchased-submarine persistence remains an open blocker.

**Current progress:**
- Updated the asset/weapons reference with selected hull dates and excluded late/uncertain Type 052C and Project 956EM variants.
- Expanded the player roster with older Japanese hulls and Australian vessel/submarine options whose installed variant dates include the 2005 campaign year; retained the 2005 loadout-year cap and documented the Collins refit dates and Workshop dependencies.
- Audited the base game and enabled Workshop land-unit inventory for Chinese coastal radar, anti-ship, SAM and point-defence candidates; documented selected proxies, exclusions, date/source uncertainty and mission coordinates in [Campaign-Design.md](./Campaign-Design.md).
- Authored ten distinct fixed enemy orders of battle, neutral/support traffic, briefing geometry, objectives and trigger sections; Missions 4–6 and 9–10 launch finite military combat sorties from enemy airfields via `CivilianRoute`, while Missions 1–2, 7, and 8 keep pre-positioned airborne aircraft and Mission 8 remains a defensive Kadena mission with no enemy airfield.
- Added light-to-layered enemy land profiles and shore-threat descriptions in missions with geographically plausible coastal sectors. Mission 8 uses a friendly Kadena land-unit asset as a protected objective only; it receives no out-of-range mainland batteries.
- Fixed vessel and coastal-unit coordinates identified as land/water conflicts by sampling the installed terrain raster; reconciled affected convoy-arrival markers/triggers. Updated mission ratings and late-campaign threat profiles to increase the intended escalation.
- Simplified all ten map views: campaign maps show the operating area, surface deployment zone, objective markers and one broad estimated enemy surface-activity area; briefing maps add the submarine deployment zone and useful friendly airbase/facility references. Sensor and weapon range circles, AWACS patrol areas and air approach arrows are omitted from both maps. Map shapes remain planning graphics, not engine-enforced boundaries.
- Assigned each hostile surface ship to a mission-specific 2-4 ship tactical group; varied the Type 052B first-contact role (only Missions 5 and 7) and kept the Slava rearmost in Rear groups without changing ship counts, variants or IDs. Added `surface_tactical_groups.ini` and validator checks for exact membership, cohesion, 85/110/150 NM echelon minima, route travel, Slava rear position and consecutive first-contact variety. The active finite-fuel KJ-100A patrol starts on an inbound transit leg (95-260 NM from the deployment zone) into a rear patrol loop (95-185 NM at 7,500-14,000 ft) under an existing rear surface group or coastal SAM umbrella. All hostile surface ships and submarines start in EMCON (`RadarsActive=False`) with intermittent `/SetSensors` surface-search sweeps on forward pickets, while player Air Tasking slots (`Slot=1` for the 2-ship CAP flight and `Slot=1` for Recon) start 15-55 NM forward/flank of the anchor with `RadarsActive=False`. Documented formations and EMCON in [Campaign-Design.md](./Campaign-Design.md).
- Added `validate_pacific_shield.py`; it checks campaign paths/sequence, INI sections/counts, objectives/triggers, localization keys, destination-symbol-to-trigger alignment, briefing XML/dates, unit and player-roster variants against `Unit-Inventory.csv`, map alignment, airbase references, roster agreement, threat profiles, difficulty ratings, EMCON/sensor commands, heading alignment, stale assets, and both low-resolution (`0.05-degree`) and high-resolution (`0.5-NM` `.lz4`) terrain placement.
- Added complete tactical-group membership, group-size and formation-cohesion checks, plus rear-hosted KJ-100A transit/loop standoff, fire-control horizon, terrain-clearance and air-defense umbrella checks. All player, hostile and civilian surface starts, routes, patrol loops and surface deployment rectangles (`Zone_Deployment`) are now verified against both the 0.05-degree low-resolution raster (10 NM land-cell clearance and 50 m route / 35 m deployment-zone depth) and Sea Power's 0.5-NM high-resolution `.lz4` tiles (eliminating narrow-island route crossings such as the Kerama Islands in Mission 8 and peninsula deployment overlaps in Missions 2 and 7); in-game terrain and autonomous movement remain unverified.
- Static acceptance is current after replacing passive coastal ASHM/AAA postings with radar-equipped `wp_asc_rubezh` and `wp_sa-8_launcher` proxies, adding enemy airbases with military `CivilianRoute` launches in Missions 4–6 and 9–10 (keeping Mission 7's `wp_tu-142m` airborne), enforcing bilateral EMCON + `/SetSensors` cycling, synchronizing `campaign.ini` `MissionIntro_en` and Air Tasking `Slot=1`/loadouts, aligning Mission 3 and Mission 9 destination symbols/triggers, and passing high-resolution `.lz4` terrain screening: `python -m unittest discover -s tests -v` passes 40 tests, and `python validate_pacific_shield.py` passes with no static errors. The validator reports inventory/evidence and low-resolution-terrain warnings that remain for review.
- Purchased-submarine persistence and runtime deployment-zone behavior (including `Generated` submarine-only spawning in Missions 3 and 7), in-game trigger/airbase behavior, sea/editor geometry, player anchor freedom, balance and all current-campaign playtests remain unresolved.
- Converted Missions 3 (easier) and 7 (harder) to optional `Generated` submarine-only side missions (`Parents=2` on Missions 3 & 4; `Parents=6` on Missions 7 & 8; `TaskForceModeMissionGenerationType=Generated`, `MinVessels=0`, `MaxVessels=0`, `MinSubmarines=1`, `MaxSubmarines=6`, `TaskForceModeDeploymentOptions=True`, `TaskForceModeEnableTaskForceBuilder=True`, `TaskForceModeIncludesTaskForce=False`, `TaskForceModeIncludesAirwing=False`, `TaskForceModeIncludesSubmarine=True`, `TaskForceModePlaceholderUnit=True` on `Taskforce1Submarine1`) so players can deploy any owned submarine(s) or skip to the next main mission. Reduced surface contacts and ASW air, and added phased sensor cycles to hostile submarines: Mission 3 features 2 surface ships (`Udaloy`, `052B`), 1 `Kilo` SSK, 1 ASW helicopter (`wp_ka-27`), 2 neutral vessels, and 4 whale biologics (3 required kills); Mission 7 features 3 surface ships (`052B`, `Udaloy`, `Sovremenny`), 2 subs (`wp_ssn_victor3_imp`, `wp_ss_kilo`), 2 ASW flights (`wp_tu-142m`, `wp_ka-27`), 2 neutral vessels, and 6 whale biologics (5 required kills).
- Added forward-deployed enemy submarines (`plan_ssn_han`, `wp_ss_kilo`, `wp_ssn_victor3_imp`) with closed `|Loop` patrols and hardware-matched phased sensor cycling (`Sonar_On/Off`, `SurfaceSearch_On/Off`, and `Towed_On/Off` strictly on towed-equipped hulls; stealth Telegraph 1–2 on diesel-electric `wp_ss_kilo`) across surface Missions 2, 4–6, and 8–10 (scaling from 1 submarine in M2/M4/M5/M6 to 2 in M8–M9 and 3 in M10), shipborne ASW helicopters (`wp_ka-27`, `plan_ka-28`, `plan_z-9c`) and surface escort sonar/towed-array cycling across M2, M4–M6, and M8–M10, and `NeutralBiologic` whale pods (`bio_fin_whale`, `bio_humpback_whale`, `bio_blue_whale`) across all ten missions. Hardened `validate_pacific_shield.py` and expanded `tests/test_pacific_shield_validation.py` to 37 passing unit tests covering closing loop terrain, towed-array hardware/speed checks, helicopter FlightDeck/loadout/sonobuoy compatibility, biologic deep-water screening, and pre-Mission-3 Soviet faction isolation.
- Rebuilt Mission 10 (`10. Pacific Shield`) per [Mission10-Soviet-CVBG-Plan.md](./Mission10-Soviet-CVBG-Plan.md) as a five-ship Soviet Kuznetsov CVBG finale (`ru_cv_kuznetsov` Variant1 with `ExcludeFromAIRadarRoutine=True` + `wp_rkr_slava` Variant1 & Variant2 in Rear; `wp_bpk_udaloy` Variant2 + `wp_em_sovremenny` Variant6 in FirstContact with picket surface-search and `Start_ECM`; two native `Loose|1.5` formations; autonomous Flight Deck AI from `t=0` with 18 total Su-33 = 2 airborne CAP `>= 95 NM` standoff + 16 hangar, mixed AA/`AntiShipHeavy` ready-ups, `SovietAdvancedASM 6/6` + `AirTorpedo 80/80`, 8 hangar + 2 airborne `wp_ka-27`, `NumberOfCivilianRoutes=0`; thin four-unit coastal tier; 3 required subs, `MinimumUnits=8`; preserved Kadena prep + Air Tasking). Rewrote validator and tests (`TC-S01`–`TC-S12`, 43 passing tests, 0 static errors) and documented Workshop `3438479626` requirement and `3790775879` overlap. Fresh-save runtime playtests `TC-R01`–`TC-R08` remain open.

## 1. Prepare the 2005 asset and weapons matrix

This work can proceed alongside Tasks 2, 3 and 5. Produce the matrix before editing mission files.

- [ ] Research period-appropriate U.S., Chinese, Japanese and Australian ships, submarines, aircraft and supporting land assets using dated, cited sources.
- [ ] Check individual hull commissioning dates, fleet assignments and actual 2005 configurations; do not rely on year-only mod metadata.
- [ ] Record candidate game IDs, variants, providers, dependencies, service dates, sensors, weapons, ammunition and aircraft loadouts, separating historical, installed-file and runtime evidence.
- [x] Audit Chinese coastal anti-ship systems, radar, SAM and point-defence candidates; label uncertain locations and deployment assumptions.
  - [PARTIAL] Selected and staged notional networks for Missions 1-7, 9 and 10. Exact historical battery locations, 2005 readiness and runtime behavior remain unknown; Mission 8 remains outside the selected mainland assets' configured ranges.
- [ ] Audit player-purchased ship and carrier stores, `MaxLoadoutYear`, loadout overrides and supported stores editing. Do not assume the year limit controls all ammunition.
- [x] Compare active roster and mission references with the earlier mod set; mark Korean Crisis as unused by the current campaign and retain only content-based package dependencies in the reference. Actual load order and effective package compatibility remain unverified.
- [ ] Inspect actual game and Workshop files when available; identify missing or conflicting definitions and effective versions.
- [x] Publish an evidence-labeled matrix; explicitly mark unverified game files, loadouts and runtime behavior as unknown.
  - [ASSESSMENT/UNKNOWN] Delivered in [Campaign-Reference.md](./Campaign-Reference.md); unit, loadout and runtime details remain incomplete.

## 2. Maintain the Sea Power capability reference

This work can proceed alongside Tasks 1, 3 and 5. Produce the matrix before editing mission files.

- [x] Document supported and unverified mechanics for persistent ships and submarines, deployment, air operations, land units, objectives, triggers and zones; cite sources and game versions.
- [x] Distinguish player Air Tasking and Airbase Preparation from enemy AI airbase operations and sortie generation.
- [PARTIAL] Authored enemy airbases + military CivilianRoutes for Missions 4–6 and 9–10; Mission 7 uses pre-positioned airborne `wp_tu-142m` and Mission 8 has no enemy airfield. Runtime takeoff/recovery still open.
- [ ] Investigate aircraft spawn, launch, tasking, fuel, recovery, rearming, sortie limits and tanker behavior separately for each side.
- [ ] Investigate radar detection/cueing, SAM acquisition and firing, coastal missile targeting and launch, and land-unit damage, destruction and triggers.
- [PARTIAL] Classify deployment and patrol mechanics, map graphics, and estimated air-defence, SAM, coastal-missile, radar, search and exclusion areas; do not treat drawings as automatic game logic.
  - [FILE] One broad enemy surface-activity estimate is based on hostile non-escort ship starts; tactical range and patrol overlays are omitted. In-game rendering remains [UNKNOWN].
- [x] Record preconditions, evidence level, fallbacks and blockers for each feature. Verify guide claims against the actual game build when available.
  - [UNKNOWN] Runtime guide verification and per-feature testing remain open.
  - Delivered in [Campaign-Reference.md](./Campaign-Reference.md).

## 3. Design the ten-mission operation

This work can proceed alongside Tasks 1, 2 and 5. Produce the design document before editing mission files.

- [x] Develop the ten-mission narrative and campaign-wide chronological timeline, including escalation, political permissions and the reasons for each operation.
- [x] For every mission, define one operating area and a 2005 date/time, objectives, victory and defeat conditions, neutral rules and expected pacing.
- [x] Document friendly and enemy orders of battle, fleet assignments, origins, roles, supporting units and reasons for deployment.
- [ ] Account for transit, readiness, aircraft sorties, ammunition, damage, repairs, reinforcements and logistics across missions.
- [PARTIAL] Define light early coastal presence and progressively layered radar, coastal missile, legacy SAM proxy and short-range SHORAD proxy in selected sectors, with geographic gaps and no assumed omniscient coverage.
  - Delivered in [Campaign-Design.md](./Campaign-Design.md); map placement, detection, cueing and engagement still need in-game verification.
- [ ] Define Chinese mainland, U.S. carrier and land-based, and any coalition air operations, including roles, basing, endurance, support and recovery or stated abstractions.
- [x] Define Australian participation: neutral relief/support auxiliaries appear in missions 3, 4 and 7; the player roster retains an optional Adelaide-class purchase, but no Australian combat escort is scripted or required.
- [PARTIAL] Define classified zones, search areas, approximate ranges and intended contact windows; check geography, navigable water and airbase reach when the editor is available.
  - [FILE] The broad estimated enemy surface-activity area and deployment zones are mapped; visual/editor verification remains [UNKNOWN].
- [ ] Design varied, accessible objectives and moderate difficulty growth without requiring a carrier, aircraft or submarine purchase.
- [x] Publish all ten mission sheets and the timeline with `[DOCUMENTED]`, `[ASSESSMENT]`, `[GAMEPLAY]` and `[UNKNOWN]` labels where appropriate.
  - Delivered in [Campaign-Design.md](./Campaign-Design.md).

## 4. Review the design gate

Depends on the three deliverables in Tasks 1-3. Submarine investigation runs independently and does not by itself block unrelated design or authoring.

- [x] Review the asset/weapons matrix, capability matrix and operational design together before modifying mission files.
- [PARTIAL] Replaced uncertain/late PLAN hulls with variants dated before 2005 and documented commissioned Type 054 hulls. Purchased-submarine behavior, player anchor freedom, and runtime mechanics remain unresolved and are not represented as working.
- [x] Confirm the ten-mission sequence, fixed OOB, no-land-threat fallback, neutral policy and documented runtime abstractions are internally consistent.

## 5. Investigate purchased-submarine deployment

Start early and independently of Tasks 1-4. The confirmed fix and in-game persistence remain release acceptance requirements.

- [ ] Obtain the game and Workshop paths, game version, affected missions, difficulty and submarine type when the user can test.
- [ ] Reproduce the reported issue on a fresh save and compare the official reference campaign, generated mission and logs.
- [ ] Determine separately whether the UI exposes placement, whether the purchased submarine is generated, and whether it is visible and controllable in the mission.
- [PARTIAL] Added separate submarine-only deployment zones in all ten missions; verify that the game honors overlapping typed zones and permits purchased-submarine placement across navigable water. Do not treat `TaskForceModeIncludesSubmarine` as an operational fix because it is display-only.
- [ ] Test one and multiple purchased submarines, representative base-game and modded variants, eligible deployment zones, loadouts, losses and carryover.
- [ ] If unsupported by the engine, document the limitation and ask the user before substituting detached missions or removing purchase options. Do not replace a purchased submarine with a free fixed unit.

## 6. Author campaign content

Depends on the design gate in Task 4. Do not wait for Task 5 merely to begin unrelated authoring; retain the unresolved submarine requirement as a release blocker.

- [x] Replace the four example missions with ten mission files and corresponding briefings based on the reviewed operational design.
- [x] Configure mission count, unique paths, chronological parent links, final-mission flag, threat profiles and truthful deployment options; fixed OHP anchor remains required in every mission.
- [PARTIAL] Authored distinct formations, routes, enemy airfield-launched military sorties (M4–6/M9–10), pre-positioned airborne aircraft (M1–2/M7–8), one protected friendly airbase entity, neutral traffic, arrival/destruction triggers, and notional enemy coastal land units in Missions 1–7, 9 and 10. Enemy attack packages launch in staggered groups of at least two; anti-ship bomber waves are paired with fighter cover. Coastal centers were adjusted against file-defined limits; terrain, radar/weapon, trigger and air behavior remain runtime-unverified.
- [ ] Configure player task force generation, eligible deployment zones, airbase preparation and air-tasking slots only where supported.
- [PARTIAL] Updated the fixed enemy roster and documented current asset choices. Expanded the player roster with date-screened historical Japanese and Australian hulls; commander settings are unchanged and added Workshop dependencies are documented. Optional/player-purchased submarine deployment is unresolved.
- [x] Authored explicit mission success/failure paths: every hostile surface ship is required in all missions, all hostile submarines are additionally required in Missions 2–10, and escort arrivals remain required where applicable. Neutral/support traffic, aircraft, biologics and land units remain optional. Runtime trigger behavior remains untested.

## 7. Balance and update documentation

Depends on authored campaign content; in-game balance confirmation requires the user's later testing.

- [ ] Recalculate starting funds, nine rewards and point-cap increases using actual costs, repair/rearm behavior and intended progression.
- [ ] Maintain Easy, Moderate and Difficult presets and test reasonable starting, carrier-heavy and surface-heavy builds, including recovery after losses.
- [PARTIAL] Raised authored mission ratings to 3/5 early, 4/5 mid-campaign, and 5/5 for Missions 9-10; campaign rating is 4/5 and late threat profiles are stronger. Actual star presentation and playable balance still require in-game testing.
- [PARTIAL] Reorganized hostile surface ships into compact formations without changing ship totals. Formation movement, detection windows, mission pacing and playable balance still need in-game observation; target about 45-60 minutes for typical missions.
- [x] Consolidate overlapping plans, task lists, mission enemy-force notes and coastal-defence notes into [Campaign-Design.md](./Campaign-Design.md); consolidate asset, mod and capability evidence into [Campaign-Reference.md](./Campaign-Reference.md). Keep historical sources and runtime limitations explicit.
- [ ] Document tested versions, fresh-save requirement, known limitations, historical sources and any remaining assumptions; preserve the user's source-of-truth document.

## 8. Validate and accept

Depends on authored content and balance; final acceptance also depends on the completed submarine investigation in Task 5.

- [PARTIAL] Formation membership/cohesion, echelon separation, approach travel, Slava rear position, Type 052B role variety, all-hostile victory conditions, and one active, finite-fuel rear-hosted KJ-100A reconnaissance patrol per mission are authored and validator-checked. In-game patrol, formation movement and terrain behavior remain unverified.
- [PARTIAL] Unit IDs and variants are checked against the local inventory, with missing indexed units distinguished from inaccessible definition files; selected-hull history is documented where verified. Coastal runtime sensor/weapon behavior, aircraft stores and purchased stores are not fully audited.
- [ ] In-game, verify aircraft spawn, launch, tasking (including confirming both CAP fighters spawn under `TaskForceModeAirTaskingSlot=1`, matching `pacific-strike-task-force`, vs the Dec 2026 guide's `Slot=1`/`Slot=2` convention), fuel, recovery and sortie limits; separately verify radar, SAM, coastal-missile and land-destruction behavior.
- [ ] Play all ten missions on a fresh save, verifying mission launch, placements, briefings, objectives, neutral handling, victory/defeat and progression.
- [ ] Run Mission 10 Kuznetsov CVBG fresh-save runtime playtest gates (`TC-R01`–`TC-R08` in [Mission10-Soviet-CVBG-Plan.md](./Mission10-Soviet-CVBG-Plan.md)):
  - `TC-R01`: Load with Workshop `3438479626` enabled; verify models/textures and inspect Unity `Player.log` for any `LaunchPoint9` / Elevator 2 `NullReferenceException`.
  - `TC-R02`: Observe first 20 min of autonomous Flight Deck AI launching mixed AA / `AntiShipHeavy` Su-33 and ASW Ka-27 sorties with `NumberOfCivilianRoutes=0`.
  - `TC-R03`: Track pre-placed Su-33 CAP (`>= 95 NM` standoff, no free `t=0` CAP datalink tracks) and Ka-27 buoy drops/RTB over 30+ min.
  - `TC-R04`: Verify EMCON silence at start, `ExcludeFromAIRadarRoutine=True` holding on Kuznetsov's `Sky_Watch`, Sovremenny picket surface-search cycling, and no soft-lock between `BlockedByFlightDeck=True` SS-N-19 and flight-deck cycles.
  - `TC-R05`: Verify surface formation cohesion across `FirstContact` (`Udaloy + Sovremenny`) and `Rear` (`Kuznetsov + 2× Slava`) with zero groundings.
  - `TC-R06`: Verify partial-kill boundaries (Kuznetsov-only or 5 ships + 2 subs does not win), full 8-unit victory with aircraft/coastal alive, defeat on all player vessels lost, and `TaskForceModeFinalMission=True` campaign close.
  - `TC-R07`: Full combat pacing playtest on expected carrier-equipped player task force + Kadena Air Tasking (~45–90 min).
  - `TC-R08`: Verify Workshop `3438479626` requirement and safe Su-33 loadout behavior with `3790775879` enabled and disabled.
- [ ] Verify purchased-submarine identity, control, placement, loadout, loss and persistence in eligible missions.
- [ ] Verify damage, repair, rearm, ammunition, rewards, unlocks and save/reload; test representative difficulty presets and fleet compositions.
- [ ] Record actual mission times and outcomes; adjust difficulty and pacing until the campaign meets the plan's acceptance criteria.
- [PARTIAL] Record observed game/mod versions, unresolved issues and untested checks; the available game version is an earlier local snapshot, not a verified current test configuration. The README recommends a fresh save for acceptance play-tests. Reconfirm exact versions and record test outcomes before declaring the campaign functional or complete.
