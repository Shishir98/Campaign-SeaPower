<overview>
Create a complete four-mission Sea Power Task Force Mode campaign set in a fictional 2005 Western Pacific crisis. The player builds a persistent U.S.-led coalition force using points, with broad ship choice and required installed mods. The current request is to complete Tasks 1 and 2: the asset audit and campaign design.
</overview>

<history>
1. The user supplied the [Task Force Mode guide](https://steamcommunity.com/sharedfiles/filedetails/?id=3756769210), an initial plan, and the Workshop folder at `D:\SteamLibrary\steamapps\workshop\content\1286220`.
   - The revised plan expanded scope from configuration-only to a complete playable campaign, including all four missions.
2. The user requested a task list before implementation.
   - Created `Tasks.md` in session storage because plan mode blocked writing it to the campaign folder.
3. The user requested Task 1.
   - Audited installed mods, game version, sample unit data and campaign examples. Created `Mod-Unit-Audit.md`.
   - The user declined Computer Use; do not request it again in this chat. The user later confirmed that all installed mods load and their dependencies are installed.
4. The user requested Task 2 and clarified the design:
   - 2005; broad period-appropriate U.S. and allied roster; no prescribed ships.
   - Small initial force grows into a large fleet; Builder available before every mission.
   - Aircraft, helicopters and submarines where supported; balanced economy; retry on defeat.
   - Neutral and enemy contacts require identification; enemies are weapons-free. Penalize neutral casualties without automatic failure.
   - Destroy-focused objectives; fixed rewards; 45–60-minute missions around the South China Sea and Japan.
   - Finale should match or scale to the player’s fleet if technically supported; otherwise use a fixed balanced force.
   - Created `Campaign-Design.md` and marked the original plan as superseded.
5. The user asked to mark completed tasks and continue.
   - Marked only genuinely completed checklist items.
   - Created work-in-progress `_info.ini`, empty campaign and mission folders, and a draft `commander_settings.ini`. Local mod discovery remains unverified; the user deferred checking it.
6. The user most recently asked: **“Complete TASK 1 and 2 completely, do whatever is left.”**
   - Started a broader asset inventory across the base game and configured-enabled Workshop mods.
   - Created `Unit-Inventory.csv` with 9,749 source-linked variant/squadron rows. This is a screening inventory, not a fully validated roster.
   - Work is still in progress; do not mark Tasks 1 or 2 complete until their outstanding checks are genuinely resolved.
</history>

<work_done>
- Created `Mod-Unit-Audit.md`: installed game/mod evidence, candidate dependencies, compatibility and pricing risks, and outstanding checks.
- Created `Campaign-Design.md`: user-approved campaign direction, four mission outlines and draft dates, provisional economy, proposed victory/failure logic, and validation gates.
- Updated workspace `plan.md` with a notice linking to the current design; retained its historical content.
- Created `_info.ini` identifying Pacific Shield as work in progress, with compatibility `0.9.0`.
- Created `campaigns\pacific-shield\missions\` and `campaigns\pacific-shield\commander_settings.ini`.
  - Commander draft supports US, Japan and Australia; default US; no same-nation discount. Static fields were checked, but not tested in game.
- Updated session `Tasks.md`: checked the initial game/reference audit, candidate-mod investigation, 2005 date selection, narrative, four outlines, provisional economy design, and metadata/folder creation.
- Generated `Unit-Inventory.csv` from direct `vessels`, `aircraft`, and `land_units` variant/squadron files in the base game and 47 configured-enabled Workshop folders. It records provider, ID, reference, nation, dates, candidate unit-definition paths, type, explicit cost, loadouts and loadout-date metadata.
  - Verified representative rows against source files.
  - Added a separate `general_service_date` column after discovering that the F/A-18E squadron file places `ServiceDate=1999|` under `[General]`, not `[Default]`.
  - The inventory does **not** establish effective load order, historical service, complete asset validity, Builder prices or in-game behavior.
- No playable campaign configuration or mission scripts exist yet. No base-game, Workshop or game-settings files were changed.
</work_done>

<technical_details>
- Environment: Windows; workspace `D:\SteamLibrary\steamapps\common\Sea Power\Sea Power_Data\StreamingAssets\USAvChinaNKCustomCampaign`; not a Git repository. Use Windows paths in tools.
- Installed game changelog reports Sea Power **0.9.3 Build 261116**; Steam build ID `26712472`.
- The guide recommends a mod root containing `_info.ini` and `campaigns\<campaign>\campaign.ini`, roster, commander settings and missions. Paths in game INIs use the game’s own mod-root-relative conventions. The current mod folder’s discovery has not been verified.
- Generated Task Force missions use a player anchor on `Taskforce1Vessel1`. Mission-specific roster allowlists narrow the main roster; avoid them to honor player freedom.
- Candidate dependency chain:
  - Euromod Modern US Navy `3390330875` explicitly requires Euromod Main Pack `3629144864` and US Naval Aviation `3737267013`.
  - PLAN `3775128499` supplies Chinese units.
  - PLAAF `3812111085` is conditional on use of its aircraft; its page says to use it with PLAN.
  - Korean Crisis `3596064869` is an optional source, not a confirmed dependency.
  - User confirms installed mods and dependencies load. A portable minimum set, effective load order and campaign-specific behavior remain untested.
- Many sampled modded units have no explicit `[TaskForce] TaskForceCost`; campaign roster price overrides may be necessary. File-level survey: US Navy vessels 83 files, 1 explicit cost; US Naval Aviation aircraft 34, 0 explicit costs; PLAN vessels 35, 2 explicit costs; PLAN aircraft 22, 2 explicit costs; PLAAF aircraft 22, 1 explicit cost. Counts reflect files and are not effective Builder prices.
- The base campaign comments say `MaxLoadoutYear` gates dated loadouts, but loadouts explicitly priced in `[LoadoutPrices]` bypass that ceiling. Carrier stores may also not be fully restricted by date; verify in-game.
- Provisional economy in `Campaign-Design.md`: Easy/Moderate/Difficult start and cap 650/500/400; fixed rewards and cap increases after missions 1–3 of 250/400/600. Theoretical pre-final totals before spending are 1,900/1,750/1,650. These are untested tuning values, not verified prices.
- Base-game examples show neutral-unit destruction can trigger a message and `MinimumUnits=2` can trigger failure; they do not prove player attribution or a nonfatal point penalty. Mission variable actions exist, but no variable-dependent Task Force point reward was found in the inspected campaign INIs. Do not silently substitute automatic failure or penalize enemy-caused neutral losses.
- Enemy finale scaling to player point expenditure is unverified; fixed-strength fallback is documented if unsupported.
- Newly discovered North Korean asset evidence:
  - Base `pla_f-5` `Squadron1` and `pla_j-7c` `Squadron3` declare `Nation=North_Korea`; `pla_z-8` `Squadron8` also does. Mod `3416372890` has `wp_mig-29a` `Squadron5` with North Korean nation but no date in the inspected squadron file.
  - Korean Crisis provides `kpn_ms_armed_poltava` Variants 1–2 and `kpn_ms_armed_murom` Variant 1, but service dates are unspecified; their flag textures are Liberia/Panama. Do not infer 2005 suitability.
  - PLAN `plan_ss_type_039a` variants inspected begin in 2006 or later; `plan_ss_type_039b` begins in 2011. Do not use them as period-correct 2005 submarines.
  - PLAN `plan_956e_2000` Variants 1–2 and `plan_type_052b_2004` Variants 1–2 have stated dates covering 2005; historical fit, weapons and assets still need checking.
- Inventory caveats: `date_screen` treats a single stated year as open-ended for screening; `[General]` dates are separate and their runtime inheritance is unverified. It scans direct files only, not nested unit folders. Multiple definition sources and 19 rows with no candidate unit definition require investigation. Civilian units appear alongside military units, so never mechanically turn all rows into a purchase roster.
</technical_details>

<important_files>
- `C:\Users\User\.copilot\session-state\666e26a3-f917-4696-b2e6-d639db516cea\files\Tasks.md` — live checklist. An attachment snapshot supplied later is read-only and must not be edited.
- `D:\SteamLibrary\steamapps\common\Sea Power\Sea Power_Data\StreamingAssets\USAvChinaNKCustomCampaign\Campaign-Design.md` — current design, mission drafts, provisional economy and validation gates.
- `D:\SteamLibrary\steamapps\common\Sea Power\Sea Power_Data\StreamingAssets\USAvChinaNKCustomCampaign\Mod-Unit-Audit.md` — initial audit; update with the new inventory and North Korean findings.
- `D:\SteamLibrary\steamapps\common\Sea Power\Sea Power_Data\StreamingAssets\USAvChinaNKCustomCampaign\Unit-Inventory.csv` — generated 9,749-row evidence inventory; preserve its screening caveats.
- `D:\SteamLibrary\steamapps\common\Sea Power\Sea Power_Data\StreamingAssets\USAvChinaNKCustomCampaign\_info.ini` — WIP mod metadata.
- `D:\SteamLibrary\steamapps\common\Sea Power\Sea Power_Data\StreamingAssets\USAvChinaNKCustomCampaign\campaigns\pacific-shield\commander_settings.ini` — untested commander draft.
- `D:\SteamLibrary\steamapps\common\Sea Power\Sea Power_Data\StreamingAssets\original\campaigns\pacific-strike-task-force` — read-only reference campaign.
- `C:\Users\User\.copilot\session-state\666e26a3-f917-4696-b2e6-d639db516cea\plan.md` — revised session plan.
</important_files>

<next_steps>
1. Continue the user’s current request to complete Tasks 1 and 2. First update the audit with the inventory methodology, counts, limitations, North Korean assets, submarine date exclusions, and pricing findings.
2. Validate the generated CSV more thoroughly against source files and identify effective source collisions, nested-file gaps and missing unit definitions. Do not treat stated dates as independent historical validation.
3. Use the inventory to develop a broad coalition roster design and concrete enemy/neutral orders of battle, valid variants, loadouts and period evidence without prescribing player ships. Research viable 2005 Chinese/North Korean submarine options and resolve gaps explicitly.
4. Complete mission design details: locations and geometry, objective triggers, civilian attribution/penalty, aircraft and submarine deployment, retry semantics, and approximate finale balance. Separate design choices from unverified engine behavior.
5. Check prices and loadout costs using available evidence; refine provisional point assumptions without asserting untested Builder values. Preserve the user’s freedom to buy an early carrier if affordable.
6. Mark only items actually completed in the session `Tasks.md`; leave in-game verification and unresolved checks open. Update session todo status accordingly.
7. Computer Use was declined and must not be requested again in this chat. The user deferred checking local mod discovery. If game testing remains necessary, report the limitation honestly rather than claiming completion.
</next_steps>