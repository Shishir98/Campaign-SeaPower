# Pacific Shield: modded Sea Power campaign plan

## Goal and scope

Create a complete, playable, four-mission linear Task Force Mode campaign in a fictional early-2000s Western Pacific crisis. The player commands a persistent U.S.-led coalition task force against Chinese and North Korean forces. Keep the existing narrative; mission titles and details remain working names. Required selected mods are part of the campaign, not an optional vanilla edition. Include mission scripting, progression, balancing, documentation, and in-game validation; no longer defer mission scripts to a separate project.

Mission 1 was played by the user on Moderate, who built a task force, engaged two Chinese ships and two fighters, and reported that it worked well. The user also reports that Missions 2 and 3 were too easy. Subsequent revisions need in-game validation. Preserve the existing campaign and do not alter base-game or Workshop files.

## Latest user playtest and priorities

- The mission map did not communicate the engagement area or possible enemy locations. Investigate supported map annotations; ensure the operational/contact areas are understandable without revealing exact hostile positions, using briefing/map geometry if direct overlays are unavailable.
- Mission 1 began with enemy ships already in engagement range. For upcoming missions, provide a modest detection/classification window based on actual weapon ranges; do not push contacts excessively far away. Revisit Mission 1 range during balance work.
- Increase variety in enemy ships and aircraft using audited assets.
- Airbases are requested from Mission 2 onward, with clear map visibility and deployment. Verify the supported airbase and aircraft workflow before claiming it works.
- The user reports briefings missing from the Task Force menu, weak Mission 2/3 opponents, one-direction ship approaches and too many convoy cargo ships; they requested Chinese ships, more neutral ships and aircraft, and one convoy merchant.
- Authored follow-up adds menu briefing files, split approaches, Chinese surface ships in Missions 2 and 3, neutral traffic and one designated Mission 2 merchant. Play-test these revisions and the maps, deployment zones, convoy attack/arrival and loss triggers, airbase preparation, air tasking, submarines, progression and balance. Mission 1 debrief, rewards and save/reload checks remain unconfirmed.

## Original evidence and dependency strategy

These are historical planning notes; the selected dependency set and later findings are recorded in [Mod-Unit-Audit.md](Mod-Unit-Audit.md).

- The installed Workshop directory contains **Euromod - Modern US Navy** (`3390330875`), **PLAN Pack** (`3775128499`), **US Naval Aviation** (`3737267013`), and **PLAAF Aircraft Pack** (`3812111085`). These are candidates, not a confirmed final dependency list. A folder being installed does not prove that the mod is enabled, compatible, or loaded successfully.
- Examples that merit investigation include `usn_cg_bunker_hill_vls_2004` in the US Navy mod and `plan_956e_2000` in PLAN Pack. Their variant files show default service dates of 2005 and 2000 respectively; confirm actual hull, loadout, weapon availability, and selected campaign date before use. Do not equate filenames with full historical validation.
- Build a dependency manifest listing each actually used mod's Workshop ID and link, version or observed build identifier where available, role, prerequisites, and tested load order. Inspect mod documentation and game settings for transitive requirements and conflicts; do not assume the Euromod Main Pack or Anchor Chain is required without evidence. Only require additional aircraft, land-unit, or support mods when selected assets or documented dependencies justify them.
- Audit every used unit ID and provider, ship variant, aircraft squadron, loadout, weapons, asset references, and the 2000s service date. Enemy mission units need the same provider and compatibility checks as purchasable units. Avoid relying on updates remaining unchanged; record the tested game/mod versions and retest after changes.
- Confirm each buyable modded unit has a suitable nonzero Task Force cost. Where necessary use campaign roster price overrides, rather than editing Workshop units; check loadout costs separately. Balance prices against available points, actual capability, discounts and repairs, not the example guide's placeholder numbers.

## Original campaign outline

1. **Contact in the East China Sea** — Establish the coalition patrol, identify contacts, and respond to a dangerous Chinese encounter. Introduce surface/air threats and rules of engagement without immediately committing to all-out war.
2. **Lifeline to the North** — Escort regional shipping threatened by North Korean forces. Test convoy protection and introduce additional air operations if verified assets and the mission design support them.
3. **Northern Warning** — Respond to an incursion in the Sea of Japan. Increase the submarine and air threat, account for force preservation and repairs, and foreshadow Chinese involvement.
4. **Pacific Shield** — Protect coalition forces against the decisive Chinese-led surface/air escalation and resolve the fictional crisis. Mark this final mission appropriately.

For each mission, define briefing, map location and date, starting situation and anchor, coalition and opposing order of battle, neutral traffic where useful, triggers and win/loss conditions, mission timing, threat displays, points/cap rewards and unlocked capabilities. Derive these from verified units and editor/reference patterns, not guessed INI syntax. Keep scope and difficulty achievable for a surviving, player-built task force; make player choices and persistent damage meaningful.

## Original implementation approach and todos

1. **Audit assets and compatibility.** Inspect the installed base-game Pacific Strike Task Force example and relevant installed mod campaigns read-only. Determine the actual game version, mod activation, dependency and conflict rules, unit costs, valid variants/squadrons/loadouts, date availability, North Korean assets, and optional coalition assets. Choose a consistent early-2000s campaign date based on available units. Identify missing prerequisites before implementation and ask the user if a needed asset or setup choice cannot be resolved.
2. **Confirm discovery and layout.** Use the current `USAvChinaNKCustomCampaign` directory as the intended mod workspace, subject to verifying how this installation discovers local mods. The guide recommends a user/mod location; verify the correct root and activation workflow before creating files or relocating anything. Model `_info.ini`, `campaigns/<campaign>/campaign.ini`, commander settings, roster, mission files and optional localization/art on working local examples. Keep all references rooted correctly for the game's INI conventions; never edit `original` or Workshop folders.
3. **Design the playable campaign.** Specify four mission briefs, objectives and failure states, map geometry, escalation and pacing; map every unit to an audited source. Define starting/cap points, mission completion rewards, difficulty presets, repair/rearm/Builder availability, air and submarine participation, and a tested affordable starting force. Use the existing three-preset idea as a baseline only, not as pre-validated balance.
4. **Create and test a vertical slice.** Author campaign metadata, minimal roster and commander setup, and mission 1 with a valid player anchor and working objectives. Launch with the selected mods enabled; verify discovery, asset loading, Builder purchases, generation, completion, debrief and a save/reload. Fix compatibility issues before expanding the campaign.
5. **Build the remaining missions and progression.** Implement missions 2–4 and their campaign entries, rewards, unlocks and final-mission setting. Default to Generated missions with the anchor on `Taskforce1Vessel1`; use Replaced only if fixed positions or slot-dependent triggers are necessary, following the guide's slot rules. Ensure mission threat indicators correspond to actual content; they are display-only. Add air tasking or airbase prep only if the corresponding slots, roles, loadouts and airbase requirements are implemented and tested.
6. **Balance and document.** Tune points, price overrides, difficulty and repairs against real gameplay. Document the fictional setting, installation location, required mod IDs/links and verified prerequisites, activation/load order, tested versions, instructions, and any known compatibility or period limitations. Keep shipped instructions aligned with what was actually tested.
7. **Validate end to end.** Check INI sections, paths, unique mission/flight keys, mission count, unlocks, awards and roster references; audit every referenced unit, variant, squadron, loadout and mod cost. Play the entire campaign with a fresh save on the documented mod setup, testing victory and representative failure/retry paths, generated forces and objectives, debrief, persistence of surviving units/damage/ammunition/points, repair and rearm, rewards, unlocks, and final completion. Check each offered difficulty's initial affordability and intended repair economy. Record any untested or blocked in-game checks explicitly; do not represent static checks as a successful playthrough.

## Constraints and risks

- The early-2000s setting rules out later-commissioned variants and weapons unless explicitly accepted as alternate history. Available assets may not cover all desired North Korean or coalition roles; use verified alternatives or ask rather than inventing IDs.
- Generated Task Force missions need a correctly placed anchor, and the generator may alter mission sections; triggers must survive generation. Restrictions on the maximum number of units require Replaced rather than Generated missions according to the guide.
- `TaskForceModeAllowedRosterUnits` only narrows the main roster; repair availability does not automatically repair a unit. The guide warns missing modded unit costs can default to zero, so validate overrides and displayed Builder prices.
- Guide comments indicate that date limits may not fully restrict stores on purchased carriers; validate in the installed game and document any limitation instead of promising strict period-correct stores.
- Game updates, mod compatibility, multiplayer/gameplay-altering plugins, and Workshop updates may change behavior. Isolate the required mod set and record conflicts and reproducible test conditions. If the game cannot be launched or controlled during implementation, deliver the files with in-game validation explicitly outstanding.

## References

- Triassic Games Task Force Mode guide: https://steamcommunity.com/sharedfiles/filedetails/?id=3756769210
- Installed base-game reference: `D:\SteamLibrary\steamapps\common\Sea Power\Sea Power_Data\StreamingAssets\original\campaigns\pacific-strike-task-force`
- Installed Workshop content: `D:\SteamLibrary\steamapps\workshop\content\1286220`
- Original user plan: `D:\SteamLibrary\steamapps\common\Sea Power\Sea Power_Data\StreamingAssets\USAvChinaNKCustomCampaign\plan.md`
