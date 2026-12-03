# Sea Power Campaign Plan: Pacific Coalition (Early 2000s)

> **Superseded:** The current campaign design is in [Campaign-Design.md](Campaign-Design.md). It designs all four campaign missions for a 2005 setting and player-chosen forces; the latest revisions require play-testing. The configuration-only and separate mission-scripting restrictions below are historical planning notes, not current requirements.

## Current status and playtest handoff

The user reports that a Moderate Mission 1 playthrough worked well: they built a task force and fought off two Chinese ships and two fighters. They also report that Missions 2 and 3 were too easy. See [Tasks.md](Tasks.md) for updated completion status and the full feedback record.

Map annotations, deployment zones, menu briefing files, dispersed enemy forces, neutral ships and aircraft, a single designated convoy merchant and airbases have been authored in response to feedback. Validate menu briefing and map visibility, convoy objectives, balance, deployment and airbase/aircraft workflows in-game. Mission 1 debrief, reward and save/reload checks also remain outstanding.

## Problem and proposed approach

Replace the existing Northern Watch/Soviet-themed scaffold with a four-mission, linear Task Force Mode campaign for a U.S.-led Pacific coalition facing a fictional escalation involving China and North Korea in the early 2000s. This section records the original planning proposal; it is superseded by the implementation status and current task list above. Keep all work within the mod workspace and do not edit base-game or Workshop files.

## Campaign concept

- **Working title:** Pacific Shield (placeholder; settle the name before implementation).
- **Period/theatre:** Early 2000s, Western Pacific and Sea of Japan.
- **Player force:** U.S. Navy-led task force. Pacific allies participate as partners and may appear in the purchase roster only when their unit IDs, variants, and period availability can be verified from game data.
- **Opposition:** Chinese and North Korean forces, within a fictional crisis and campaign narrative; avoid asserting that the fictional events are historical.
- **Campaign mode:** Linear, four missions, Task Force Mode, primarily Generated missions with a single valid player anchor in each mission once scripts are commissioned.
- **Mission scripting boundary:** No enemy groups, triggers, objectives, waypoints, or playable mission INI content in this phase. Existing three stub mission files remain unchanged.

## Four-mission narrative arc

1. **Contact in the East China Sea** — Establish the coalition patrol and investigate a dangerous encounter involving Chinese forces near an allied maritime operation. Introduce the task force and low-to-moderate surface/air threats.
2. **Lifeline to the North** — Protect a regional convoy as North Korean forces threaten shipping. Expand the roster and introduce airwing options if verified game assets and mission intent support them.
3. **Northern Warning** — Respond to a North Korean maritime incursion in the Sea of Japan while maintaining coalition coordination and watching for Chinese involvement. Raise the air and submarine threat; make campaign repairs and force preservation matter.
4. **Pacific Shield** — Face the decisive escalation: protect coalition forces and deter a larger Chinese-led surface/air operation without turning the campaign into an implausibly broad war. Resolve the crisis and mark this as the final mission.

Mission names, geography, objectives, force composition, and rewards are concept-level proposals, not scripted content. Confirm or revise them with the user before authoring mission INIs.

## Planned implementation boundaries

- Update the existing campaign configuration to the four-mission Pacific coalition concept and remove the obsolete Soviet/North Atlantic descriptions and mission count.
- Keep Task Force Mode enabled; retain the three difficulty presets as a baseline, then rebalance starting/cap points and mission rewards for four missions.
- Review the roster and commander settings. Preserve only unit IDs and variants verified against available game data or explicitly supplied references. Include Pacific-allied units only where valid assets and period-appropriate variants can be confirmed; otherwise report the limitation rather than inventing IDs.
- Add campaign-level mission names, descriptions, capability/threat displays, unlock progression, and sensible repair/rearm/Builder settings. Avoid claiming a mission file is complete when only an outline exists.
- Check the existing mod layout and available metadata examples before creating `_info.ini` or localization files; do not guess undocumented formats.
- Do not create or edit mission scripts in this implementation phase. If the campaign configuration must refer to mission paths, document that mission files remain pending rather than fabricating functional scenarios.
- Validate INI structure, referenced paths, mission count, progression, and every roster ID against available evidence. Report any checks blocked by the absence of an installed game-data tree.

## Files and areas

- `/root/Sea Power Mods/Northern Watch/campaigns/northern-watch/campaign.ini` — campaign rules, mission progression, campaign-level descriptions/rewards.
- `/root/Sea Power Mods/Northern Watch/campaigns/northern-watch/player_task_force_roster.ini` — verified purchasable units and variants.
- `/root/Sea Power Mods/Northern Watch/campaigns/northern-watch/commander_settings.ini` — U.S. lead commander setup, adjusted only where needed.
- Existing `missions/01 Picket Line.ini`, `02 Gap Crossing.ini`, and `03 Last Light.ini` — read-only placeholders during this phase; no mission scripting.
- Optional campaign metadata/descriptions — inspect examples before adding.

## Todos

1. Confirm the campaign concept and the boundary that mission scripts remain untouched.
2. Verify available Sea Power unit IDs, variants, roster conventions, and mod metadata examples.
3. Update campaign-level configuration to four missions with a coherent Task Force Mode progression.
4. Update commander and roster files using only verified, period-appropriate units.
5. Validate campaign structure and report unresolved dependencies or missing mission scripts.

## Notes and considerations

- The working title is provisional.
- The prior scaffold contains only three mission stubs, uses Soviet/North Atlantic descriptions, and has no confirmed coalition roster. Its mission files must not be silently treated as completed scenarios.
- The guide supplied by the user gives Task Force Mode syntax and examples, but does not confirm the full installed unit database or `_info.ini` format.
- User approval is required before implementation in plan mode; mission scripting remains explicitly out of scope until separately requested.