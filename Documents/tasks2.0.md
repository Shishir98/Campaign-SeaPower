# Pacific Shield campaign 2.0 tasks

Execution checklist for [plan2.0.md](./plan2.0.md). The existing four-mission [Tasks.md](./Tasks.md) is historical context, not progress toward this redesign.

**Status:** The redesign plan is approved; the work below is not yet complete. The user's game and Workshop installation are unavailable on this laptop, and in-game testing will occur later. Record unavailable evidence as unknown; static validation is not a playtest.

## 1. Prepare the 2005 asset and weapons matrix

This work can proceed alongside Tasks 2, 3 and 5. Produce the matrix before editing mission files.

- [ ] Research period-appropriate U.S., Chinese, Japanese and Australian ships, submarines, aircraft and supporting land assets using dated, cited sources.
- [ ] Check individual hull commissioning dates, fleet assignments and actual 2005 configurations; do not rely on year-only mod metadata.
- [ ] Record candidate game IDs, variants, providers, dependencies, service dates, sensors, weapons, ammunition and aircraft loadouts, separating historical, installed-file and runtime evidence.
- [ ] Audit Chinese coastal anti-ship systems, radar, SAM and point-defence candidates; label uncertain locations and deployment assumptions.
- [ ] Audit player-purchased ship and carrier stores, `MaxLoadoutYear`, loadout overrides and supported stores editing. Do not assume the year limit controls all ammunition.
- [ ] Reassess the existing mod set and documented prices; remove unused dependencies and propose additional mods only when genuinely needed and their dependencies and licensing are acceptable.
- [ ] Inspect actual game and Workshop files when available; identify missing or conflicting definitions and effective versions.
- [ ] Publish an evidence-labeled matrix; explicitly mark unverified game files, loadouts and runtime behavior as unknown.

## 2. Prepare the Sea Power capability matrix

This work can proceed alongside Tasks 1, 3 and 5. Produce the matrix before editing mission files.

- [ ] Document supported and unverified mechanics for persistent ships and submarines, deployment, air operations, land units, objectives, triggers and zones; cite sources and game versions.
- [ ] Distinguish player Air Tasking and Airbase Preparation from enemy AI airbase operations and sortie generation.
- [ ] Investigate aircraft spawn, launch, tasking, fuel, recovery, rearming, sortie limits and tanker behavior separately for each side.
- [ ] Investigate radar detection/cueing, SAM acquisition and firing, coastal missile targeting and launch, and land-unit damage, destruction and triggers.
- [ ] Classify deployment and patrol mechanics, map graphics, and estimated air-defence, SAM, coastal-missile, radar, search and exclusion areas; do not treat drawings as automatic game logic.
- [ ] Record preconditions, evidence level, fallbacks and blockers for each feature. Verify guide claims against the actual game build when available.

## 3. Design the ten-mission operation

This work can proceed alongside Tasks 1, 2 and 5. Produce the design document before editing mission files.

- [ ] Develop the ten-mission narrative and campaign-wide chronological timeline, including escalation, political permissions and the reasons for each operation.
- [ ] For every mission, define one operating area and a 2005 date/time, objectives, victory and defeat conditions, neutral rules and expected pacing.
- [ ] Document friendly and enemy orders of battle, fleet assignments, origins, roles, supporting units and reasons for deployment.
- [ ] Account for transit, readiness, aircraft sorties, ammunition, damage, repairs, reinforcements and logistics across missions.
- [ ] Define land-based radars, air defences and coastal missiles around selected sites and sectors, with meaningful gaps and no assumed omniscient coverage.
- [ ] Define Chinese mainland, U.S. carrier and land-based, and any coalition air operations, including roles, basing, endurance, support and recovery or stated abstractions.
- [ ] Define Australian participation: proposed mission-2 escort subject to verification and an optional purchased escort in mission 6. Do not require the player to purchase a specific unit.
- [ ] Define classified zones, search areas, approximate ranges and intended contact windows; check geography, navigable water and airbase reach when the editor is available.
- [ ] Design varied, accessible objectives and moderate difficulty growth without requiring a carrier, aircraft or submarine purchase.
- [ ] Publish all ten mission sheets and the timeline with `[DOCUMENTED]`, `[ASSESSMENT]`, `[GAMEPLAY]` and `[UNKNOWN]` labels where appropriate.

## 4. Review the design gate

Depends on the three deliverables in Tasks 1-3. Submarine investigation runs independently and does not by itself block unrelated design or authoring.

- [ ] Review the asset/weapons matrix, capability matrix and operational design together before modifying mission files.
- [ ] Resolve essential asset, date and engine-mechanics uncertainties where evidence is available; clearly escalate remaining essential unknowns to the user rather than presenting assumptions as facts.
- [ ] Confirm the intended ten-mission sequence, dependency changes and documented abstractions are internally consistent.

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

- [ ] Replace the four example missions with ten mission files and corresponding briefings based on the reviewed operational design.
- [ ] Configure mission count, unique paths, chronological parent links, final-mission flag, threat profiles and truthful deployment options.
- [ ] Implement coherent formations, routes, limited air operations, land assets, classified map elements, neutral traffic and supported objective triggers.
- [ ] Configure player task force generation, eligible deployment zones, airbase preparation and air-tasking slots only where supported.
- [ ] Update player and enemy rosters, commander settings and dependencies as needed; retain player fleet flexibility and period-appropriate choices.
- [ ] Ensure each mission has clear success and failure paths without prescribing a player flagship or specific purchase.

## 7. Balance and update documentation

Depends on authored campaign content; in-game balance confirmation requires the user's later testing.

- [ ] Recalculate starting funds, nine rewards and point-cap increases using actual costs, repair/rearm behavior and intended progression.
- [ ] Maintain Easy, Moderate and Difficult presets and test reasonable starting, carrier-heavy and surface-heavy builds, including recovery after losses.
- [ ] Tune distances, detection windows, timing, threat levels and staggered attacks using observed outcomes; target about 45-60 minutes for typical missions.
- [ ] Update the campaign design, unit audit, dependency and installation guidance, roster comments and relevant metadata for the ten-mission premise.
- [ ] Document tested versions, fresh-save requirement, known limitations, historical sources and any remaining assumptions; preserve the user's source-of-truth document.

## 8. Validate and accept

Depends on authored content and balance; final acceptance also depends on the completed submarine investigation in Task 5.

- [ ] Statically check mission count and links, section counts, paths, unique keys, objectives, triggers, XML, zones, rewards and threat-profile consistency.
- [ ] Check unit IDs, variants, sensors, weapons, loadouts and purchased stores against dated evidence and actual installed definitions.
- [ ] In-game, verify aircraft spawn, launch, tasking, fuel, recovery and sortie limits; separately verify radar, SAM, coastal-missile and land-destruction behavior.
- [ ] Play all ten missions on a fresh save, verifying mission launch, placements, briefings, objectives, neutral handling, victory/defeat and progression.
- [ ] Verify purchased-submarine identity, control, placement, loadout, loss and persistence in eligible missions.
- [ ] Verify damage, repair, rearm, ammunition, rewards, unlocks and save/reload; test representative difficulty presets and fleet compositions.
- [ ] Record actual mission times and outcomes; adjust difficulty and pacing until the campaign meets the plan's acceptance criteria.
- [ ] Record exact game/mod versions, unresolved issues and any untested checks. Do not declare the campaign functional or complete based only on static checks.
