# Pacific Shield campaign 2.0 tasks

Execution checklist for [plan2.0.md](./plan2.0.md). The existing four-mission [Tasks.md](./Tasks.md) is historical context, not progress toward this redesign.

**Status:** Ten distinct mission INIs and briefings, the enemy roster, active design/capability notes, and a standard-library static validator are authored. Static checks pass with evidence warnings. Briefing maps now include outlined estimated ship deployment spreads, asset-definition range estimates and sourced facility reference points; rendered appearance and runtime behavior are not verified. The validator now screens vessel starts/routes and land-unit locations against the installed 0.05-degree terrain raster when available; this is not in-game confirmation. Missions 1-4 scale from one to four coastal units; Mission 5 is sensor-focused with one radar; Missions 6, 7, 9 and 10 scale from four to seven units. Mission ratings are 3/5 for Missions 1-2, 4/5 for Missions 3-8, and 5/5 for Missions 9-10 (campaign rating 4/5). Mission 8 remains outside plausible mainland coverage. Radar/weapon behavior, terrain appearance, actual difficulty balance and mission playability remain unverified. The campaign is **not accepted or runtime-verified**: the game has not been launched or play-tested, and purchased-submarine persistence remains an open blocker.

**Current progress:**
- Updated the asset/weapons matrix with selected hull dates and excluded late/uncertain Type 052C and Project 956EM variants.
- Audited the base game and enabled Workshop land-unit inventory for Chinese coastal radar, anti-ship, SAM and point-defence candidates; documented selected proxies, exclusions, date/source uncertainty and mission coordinates in `mainland-coastal-defence-assets.md`.
- Authored ten distinct fixed enemy orders of battle, neutral/support traffic, briefing geometry, objectives and trigger sections; all mission aircraft are finite, pre-positioned flights.
- Added light-to-layered enemy land profiles and shore-threat descriptions in missions with geographically plausible coastal sectors. Mission 8 uses a friendly Kadena land-unit asset as a protected objective only; it receives no out-of-range mainland batteries.
- Fixed vessel and coastal-unit coordinates identified as land/water conflicts by sampling the installed terrain raster; reconciled affected convoy-arrival markers/triggers. Updated mission ratings and late-campaign threat profiles to increase the intended escalation.
- Added briefing-only estimated ship deployment spreads and low-fill coastal radar, HY-2, SA-2 proxy and Type 65 outlines where those assets are staged. Added Shanghai and neutral Taipei reference points from installed port data; Kadena remains a facility point. Briefing text explicitly says outlines are estimates, not engine-enforced boundaries; no unverified short-range SAM or facility-defense radius is drawn.
- Added `validate_pacific_shield.py`; it checks campaign paths/sequence, INI sections/counts, objectives/triggers, briefing XML/dates, unit variants against `Unit-Inventory.csv`, map alignment, airbase references, roster agreement, threat profiles, difficulty ratings, stale assets, and optional low-resolution terrain placement.
- Run static checks with `python validate_pacific_shield.py`. The check has no static errors; warnings for units with year-only/unknown metadata remain documented and need evidence review.
- Purchased-submarine deployment, in-game trigger/airbase behavior, sea/editor geometry, player anchor freedom, balance and all mission playtests remain unresolved. No game runtime verification has been performed.

## 1. Prepare the 2005 asset and weapons matrix

This work can proceed alongside Tasks 2, 3 and 5. Produce the matrix before editing mission files.

- [ ] Research period-appropriate U.S., Chinese, Japanese and Australian ships, submarines, aircraft and supporting land assets using dated, cited sources.
- [ ] Check individual hull commissioning dates, fleet assignments and actual 2005 configurations; do not rely on year-only mod metadata.
- [ ] Record candidate game IDs, variants, providers, dependencies, service dates, sensors, weapons, ammunition and aircraft loadouts, separating historical, installed-file and runtime evidence.
- [x] Audit Chinese coastal anti-ship systems, radar, SAM and point-defence candidates; label uncertain locations and deployment assumptions.
  - [PARTIAL] Selected and staged notional networks for Missions 1-7, 9 and 10. Exact historical battery locations, 2005 readiness and runtime behavior remain unknown; Mission 8 remains outside the selected mainland assets' configured ranges.
- [ ] Audit player-purchased ship and carrier stores, `MaxLoadoutYear`, loadout overrides and supported stores editing. Do not assume the year limit controls all ammunition.
- [ ] Reassess the existing mod set and documented prices; remove unused dependencies and propose additional mods only when genuinely needed and their dependencies and licensing are acceptable.
- [ ] Inspect actual game and Workshop files when available; identify missing or conflicting definitions and effective versions.
- [x] Publish an evidence-labeled matrix; explicitly mark unverified game files, loadouts and runtime behavior as unknown.
  - [ASSESSMENT/UNKNOWN] Delivered in `2005-asset-and-weapons-matrix.md`; unit, loadout and runtime details remain incomplete.

## 2. Prepare the Sea Power capability matrix

This work can proceed alongside Tasks 1, 3 and 5. Produce the matrix before editing mission files.

- [x] Document supported and unverified mechanics for persistent ships and submarines, deployment, air operations, land units, objectives, triggers and zones; cite sources and game versions.
- [x] Distinguish player Air Tasking and Airbase Preparation from enemy AI airbase operations and sortie generation.
- [ ] Investigate aircraft spawn, launch, tasking, fuel, recovery, rearming, sortie limits and tanker behavior separately for each side.
- [ ] Investigate radar detection/cueing, SAM acquisition and firing, coastal missile targeting and launch, and land-unit damage, destruction and triggers.
- [PARTIAL] Classify deployment and patrol mechanics, map graphics, and estimated air-defence, SAM, coastal-missile, radar, search and exclusion areas; do not treat drawings as automatic game logic.
  - [FILE] Briefing-only estimates are authored from mission start placements and installed asset-definition maxima; in-game rendering and behavior remain [UNKNOWN].
- [x] Record preconditions, evidence level, fallbacks and blockers for each feature. Verify guide claims against the actual game build when available.
  - [UNKNOWN] Runtime guide verification and per-feature testing remain open.
  - Delivered in `sea-power-capability-matrix.md`.

## 3. Design the ten-mission operation

This work can proceed alongside Tasks 1, 2 and 5. Produce the design document before editing mission files.

- [x] Develop the ten-mission narrative and campaign-wide chronological timeline, including escalation, political permissions and the reasons for each operation.
- [x] For every mission, define one operating area and a 2005 date/time, objectives, victory and defeat conditions, neutral rules and expected pacing.
- [x] Document friendly and enemy orders of battle, fleet assignments, origins, roles, supporting units and reasons for deployment.
- [ ] Account for transit, readiness, aircraft sorties, ammunition, damage, repairs, reinforcements and logistics across missions.
- [PARTIAL] Define light early coastal presence and progressively layered radar, coastal missile, legacy SAM proxy and local AAA in selected sectors, with geographic gaps and no assumed omniscient coverage.
  - Delivered in `mainland-coastal-defence-assets.md`; map placement, detection, cueing and engagement still need in-game verification.
- [ ] Define Chinese mainland, U.S. carrier and land-based, and any coalition air operations, including roles, basing, endurance, support and recovery or stated abstractions.
- [x] Define Australian participation: neutral relief/support auxiliaries appear in missions 3, 4 and 7; the player roster retains an optional Adelaide-class purchase, but no Australian combat escort is scripted or required.
- [PARTIAL] Define classified zones, search areas, approximate ranges and intended contact windows; check geography, navigable water and airbase reach when the editor is available.
  - [FILE] Ship spreads and asset-range overlays are mapped; visual/editor verification remains [UNKNOWN].
- [ ] Design varied, accessible objectives and moderate difficulty growth without requiring a carrier, aircraft or submarine purchase.
- [x] Publish all ten mission sheets and the timeline with `[DOCUMENTED]`, `[ASSESSMENT]`, `[GAMEPLAY]` and `[UNKNOWN]` labels where appropriate.
  - Delivered in `ten-mission-operational-design.md`.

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
- [ ] Identify and implement a supported persistent-submarine deployment mechanism; do not treat `TaskForceModeIncludesSubmarine` as an operational fix because it is display-only.
- [ ] Test one and multiple purchased submarines, representative base-game and modded variants, eligible deployment zones, loadouts, losses and carryover.
- [ ] If unsupported by the engine, document the limitation and ask the user before substituting detached missions or removing purchase options. Do not replace a purchased submarine with a free fixed unit.

## 6. Author campaign content

Depends on the design gate in Task 4. Do not wait for Task 5 merely to begin unrelated authoring; retain the unresolved submarine requirement as a release blocker.

- [x] Replace the four example missions with ten mission files and corresponding briefings based on the reviewed operational design.
- [x] Configure mission count, unique paths, chronological parent links, final-mission flag, threat profiles and truthful deployment options; fixed OHP anchor remains required in every mission.
- [PARTIAL] Authored distinct formations, routes, finite pre-positioned aircraft, one protected friendly airbase entity, neutral traffic, arrival/destruction triggers, and notional enemy coastal land units in Missions 1-7, 9 and 10. Coastal centers were adjusted against file-defined limits; terrain, radar/weapon, trigger and air behavior remain runtime-unverified.
- [ ] Configure player task force generation, eligible deployment zones, airbase preparation and air-tasking slots only where supported.
- [PARTIAL] Updated the fixed enemy roster and documented the current asset choices. Player roster, commander settings and installed dependency list were not changed; optional/player-purchased submarine deployment is unresolved.
- [x] Authored explicit mission success/failure paths without prescribing a player purchase. Runtime trigger behavior remains untested.

## 7. Balance and update documentation

Depends on authored campaign content; in-game balance confirmation requires the user's later testing.

- [ ] Recalculate starting funds, nine rewards and point-cap increases using actual costs, repair/rearm behavior and intended progression.
- [ ] Maintain Easy, Moderate and Difficult presets and test reasonable starting, carrier-heavy and surface-heavy builds, including recovery after losses.
- [PARTIAL] Raised authored mission ratings to 3/5 early, 4/5 mid-campaign, and 5/5 for Missions 9-10; campaign rating is 4/5 and late threat profiles are stronger. Actual star presentation and playable balance still require in-game testing.
- [ ] Tune distances, detection windows, timing, threat levels and staggered attacks using observed outcomes; target about 45-60 minutes for typical missions.
- [PARTIAL] Updated the active operational design, asset/capability matrices, enemy roster, campaign metadata and `_info.ini`. Older `Campaign-Design.md` and `Mod-Unit-Audit.md` are marked superseded; dependency/installation decisions and costs still need runtime confirmation.
- [ ] Document tested versions, fresh-save requirement, known limitations, historical sources and any remaining assumptions; preserve the user's source-of-truth document.

## 8. Validate and accept

Depends on authored content and balance; final acceptance also depends on the completed submarine investigation in Task 5.

- [x] Statically check mission count and links, section counts, paths, unique keys, objectives, triggers, XML dates, map alignment, threat profiles, difficulty ratings, roster consistency, coastal unit/faction/coordinate/range expectations, and optional installed-terrain screening with `python validate_pacific_shield.py`.
- [PARTIAL] Unit IDs and variants are checked against the local inventory, with missing indexed units distinguished from inaccessible definition files; selected-hull history is documented where verified. Coastal runtime sensor/weapon behavior, aircraft stores and purchased stores are not fully audited.
- [ ] In-game, verify aircraft spawn, launch, tasking, fuel, recovery and sortie limits; separately verify radar, SAM, coastal-missile and land-destruction behavior.
- [ ] Play all ten missions on a fresh save, verifying mission launch, placements, briefings, objectives, neutral handling, victory/defeat and progression.
- [ ] Verify purchased-submarine identity, control, placement, loadout, loss and persistence in eligible missions.
- [ ] Verify damage, repair, rearm, ammunition, rewards, unlocks and save/reload; test representative difficulty presets and fleet compositions.
- [ ] Record actual mission times and outcomes; adjust difficulty and pacing until the campaign meets the plan's acceptance criteria.
- [ ] Record exact game/mod versions, unresolved issues and any untested checks. Do not declare the campaign functional or complete based only on static checks.
