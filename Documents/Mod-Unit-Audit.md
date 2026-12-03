# Pacific Shield: mod and unit audit

> **Superseded for current content:** This audit records an earlier four-mission/North Korea-era roster and dependency decision. Its selected-force, North Korean, PLAAF, and Korean Crisis claims do not describe the active ten-mission campaign; use `2005-asset-and-weapons-matrix.md` and the authored mission files instead. No Workshop or user mod configuration was changed.

Audit of installed files and publicly available mod descriptions, used to make final roster and dependency decisions. Design/selection work is complete; in-game load, pricing and behavior testing are tracked separately (see "Outstanding in-game checks").

**User confirmation:** All installed mods load and their dependencies are installed. This confirmation is accepted for the current setup; effective in-game prices, campaign discovery and testing the specific six-pack dependency set together remain outstanding.

## Game and reference files

- The installed `changelog.txt` identifies Sea Power 0.9.3 Build 261116; the Steam app manifest records build ID `26712472`. The executable's product version is a Unity version, not the Sea Power release number.
- The base-game `original\campaigns\pacific-strike-task-force` folder contains a complete Task Force Mode campaign, roster, commander settings and mission examples. `Operation Shchit Rodiny` (`3790775879`) provides an installed mod-campaign example. Treat both as read-only; neither has been play-tested in this audit.
- **Mod discovery mechanism found:** `C:\Users\User\AppData\LocalLow\Triassic Games\Sea Power\usersettings.ini` lists every active Workshop item as `Mod<N>Directory=<folderID>,<True/False>,<folderID>`, loaded in `N` order. All six of this campaign's decided dependencies are present and set to `True`: PLAAF (`3812111085`, position 1), PLAN (`3775128499`, position 3), Euromod Main Pack (`3629144864`, position 10), US Naval Aviation (`3737267013`, position 11), Modern US Navy (`3390330875`, position 12), Korean Crisis (`3596064869`, position 22). This confirms they are registered as active in this exact installation, read directly from the user's settings file rather than inferred; it does not confirm their assets actually load without errors or that this specific relative order is required.
- **Campaign-folder root location is ambiguous in the guide.** The guide's main instructions and its "Campaign Folder And Paths" section both say to use `Assets/StreamingAssets/<Your Mod Name>/...` (matching where this campaign's folder already sits, as a sibling of `original`). Its separate "First Campaign Checklist" instead says `Assets/StreamingAssets/user/<Your Mod Name>/...`. The actual `StreamingAssets\user\` folder found on this machine is documented in its own `_info.ini` as "the primary location for user data... synchronised to Steam Cloud" (saves/settings), not mod content, which weighs against moving the campaign there. **Decision:** keep the campaign at `StreamingAssets\USAvChinaNKCustomCampaign\` (current location), matching the majority and more detailed guide text and the same structural pattern as `original`. If the in-game campaign-selection screen does not list "Pacific Shield (2005 Western Pacific Crisis - Task Force Mode)", the fallback is to duplicate/move the folder under `StreamingAssets\user\<ModName>\` and retest - this specific check still requires launching the game.
- The local game settings currently list the six decided packs below with `True`. This is evidence of configured enablement, not proof that all assets load correctly or that the listed order is a validated load order.

## Candidate dependencies

The Steam manifest IDs below identify the installed Workshop content at the time of this audit. They are snapshots, not tested or pinned versions.

| Mod | Installed manifest | Role and status |
| --- | --- | --- |
| [Euromod - Modern US Navy](https://steamcommunity.com/sharedfiles/filedetails/?id=3390330875) (`3390330875`) | `470690957712614945` | Candidate U.S. ships; its Workshop page explicitly lists Euromod Main Pack and US Naval Aviation as required. Local counter: `667`. |
| [Euromod - Main Pack](https://steamcommunity.com/sharedfiles/filedetails/?id=3629144864) (`3629144864`) | `7986380690457619810` | Shared weapons and sensors; required by the U.S. ship mod. Local counter: `509`. |
| [US Naval Aviation](https://steamcommunity.com/sharedfiles/filedetails/?id=3737267013) (`3737267013`) | `8028218259147975036` | Aircraft and helicopters; required by the U.S. ship mod. Local counter: `133`. |
| [Modern PLAN Systems](https://steamcommunity.com/sharedfiles/filedetails/?id=3775128499) (`3775128499`; installed name `PLAN Pack`) | `3526533252742433529` | Candidate Chinese ships and supporting units; required if its assets are used. |
| [Modern PLAAF Systems](https://steamcommunity.com/sharedfiles/filedetails/?id=3812111085) (`3812111085`; installed name `PLAAF Aircraft Pack`) | `6618272522618152952` | Required: supplies `plaaf_j-10a` for the mission 4 Chinese finale air threat. |
| [Korean Crisis](https://steamcommunity.com/sharedfiles/filedetails/?id=3596064869) (`3596064869`) | `8477307166841870395` | Required: supplies `kpn_ms_armed_poltava`, the North Korean raider group for missions 2 and 3. No substitute North Korean surface raider was found in the base game or other audited mods. |

**Decided dependency set: all six packs above are required.** (Euromod Main Pack is a transitive dependency of Modern US Navy and US Naval Aviation, not used directly by name in the roster.) This is the final list used by [`player_task_force_roster.ini`](campaigns/pacific-shield/player_task_force_roster.ini) and [`enemy_theater_roster.ini`](campaigns/pacific-shield/enemy_theater_roster.ini). Do not redistribute or modify mod assets: the US Navy and US Naval Aviation pages explicitly restrict reuse and redistribution. In-game load testing of this exact six-pack set together is still outstanding.

## Compatibility and load-order risks

- Local metadata for the U.S. Navy, Main Pack, US Naval Aviation and PLAN mods declares `ApproximateVersion=0.9.0`; the PLAAF pack declares `0.8.3`, and Korean Crisis declares `0.5.3`. The accompanying metadata comments describe the approximate check as matching major and minor versions while allowing a higher patch. On the 0.9.3 installation, PLAAF and Korean Crisis therefore need particular compatibility checks; a settings entry alone does not establish that the game loaded them.
- Euromod Main Pack's Workshop instructions say to place it above other ammunition-changing mods to use Euromod's ammunition definitions; individual mods may have additional instructions. The PLAAF page says its relative order with PLAN does not matter. These are author instructions, not a tested complete order for this campaign.
- The six decided packs share `systems\sensors.ini` and `systems\weapons.ini`; PLAN and Main Pack also share `systems\combatsystems.ini`. Main Pack and US Naval Aviation share several ammunition filenames. Shared filenames alone do not prove an actual conflict or whether the game merges or overrides them. Test the required set in-game, identify effective definitions and record a reproducible order before adding other mods.
- PLAN's author warns that some systems are tuned for modern combat and recommends the Merciless gameplay difficulty for intended balance with other mods. Neither period accuracy nor fair campaign difficulty follows automatically; inspect selected weapons and play-test.
- The enabled configuration includes many other mods and gameplay plugins. A clean comparison against the smallest required set is necessary before attributing an issue to a specific mod. Do not change the user's configuration without permission.

## Early-2000s candidate units: decided selections

These are the units actually selected for the roster and enemy order of battle (see `Campaign-Design.md`), not open examples. Variant-file service dates are mod data, used as the basis for the 2005 setting; actual equipment and in-game appearance are still to be confirmed in-game.

| Unit ID | Provider | Local evidence | Decision |
| --- | --- | --- | --- |
| `usn_ddg_burke_f1_052_early` | Modern US Navy | Variants 2-4 are US, `ServiceDate` 1991/1993/1994, open-ended. | Selected for the coalition roster at 190 points (no `TaskForceCost` in file). |
| `usn_cg_bunker_hill_vls_2004` | Modern US Navy | Variants 1-3 are US, `ServiceDate=2004|2014`. | Selected for the coalition roster at 245 points. |
| `plan_956em_2005`, `plan_type_052c` (Variant5/6), `plan_type_054_p1` | PLAN | All carry an explicit `2005` (or `2005|`) start date, better than the originally drafted `plan_956e_2000`/`plan_type_052b_2004`. | Selected as the mission 4 Chinese finale surface group. |
| `usn_fa-18e` | US Naval Aviation | Unit file has `ServiceDate=1999|` in `[General]`; squadron references include `Squadron1` onward. | Selected for the coalition roster at 50 points/aircraft, alongside `usn_fa-18c(n)` (40) and `usn_fa-18f` (48). |
| `plaaf_j-10a` | PLAAF | `Squadron1` has no stated date. | Selected for the mission 4 finale air threat based on the real J-10A's 2003-2005 PLAAF introduction, not mod metadata. This is a historical-knowledge justification, not file evidence. |

The campaign's chosen fictional setting is **2005**. Later versions such as the Ford carrier and F-35 are excluded as anachronistic (see Campaign-Design.md's decision list for the full roster with reasoning).

## Screening inventory

`Unit-Inventory.csv` records 9,749 variant or squadron rows from direct unit files under base-game `vessels`, `aircraft` and `land_units`, plus 47 Workshop folders configured as enabled. There are 6,607 vessel, 2,453 aircraft and 689 land-unit rows. It is an index of candidate evidence used to select the final roster above; it includes civilian and noncombat units not on that roster, and it is not a complete scan of nested unit folders.

- Each row records a unit ID, variant or squadron, provider, nation, stated service date, candidate definition paths, any explicit cost and named loadouts. A separate `general_service_date` records dates in `[General]` where present; whether the game inherits that date at runtime is unverified (handled case by case above, e.g. `usn_fa-18e` and `plaaf_j-10a`).
- `date_screen` found 3,869 rows with 2005 in the stated range, 4,146 outside it and 1,734 unknown. A single stated year is treated as open-ended only for screening.
- 342 rows list multiple candidate unit-definition files (for example base and Workshop `3384271653` definitions of `fgs_ss_type_206`); none of the roster or enemy-roster entries above are affected by a collision, since they were cross-checked individually against their `variant_provider` and source path.
- 19 rows across six unit IDs lack a matching candidate definition in the direct scan: `wp_ptg_tarantul3`, `rn_ah_lynx`, `raac_lynx_ah9a`, `raac_lynx_ah9`, `raac_merlin_hc3i` and `raac_merlin_hc3`. None of these are used in the decided roster or enemy roster.

## North Korean and allied gaps: decided resolution

- `kpn_ms_armed_poltava` Variant1/2 (Korean Crisis) declare North Korean nation metadata but use Liberia/Panama flag textures and have no stated service date. **Decision:** use them as the North Korean raider group for missions 2 and 3 anyway, as the fictional premise of a disguised/irregular raider is consistent with the campaign's invented 2005 crisis; this is a design choice, not a historical claim, and their in-game appearance and weapons still need confirming.
- Base-game `pla_f-5` `Squadron1` and `pla_j-7c` `Squadron3` declare North Korean nation directly in their files; both are used as the North Korean air threat (missions 2 and 3 respectively).
- Base-game Chinese `plan_ssn_han` Variant1/3/4 have stated date ranges covering 2005 and are used as the submarine threat in missions 3 and 4; Variant2 (ends 2001) is excluded. PLAN `plan_ss_type_039a` (2006+) and `plan_ss_type_039b` (2011+) remain excluded from the 2005 force.
- Base-game Japanese ships (`jmsdf_ddg_tachikaze_84`, `jmsdf_ddh_haruna`, `jmsdf_dd_hatsuyuki`, `jmsdf_ss_yushio`) and one Royal Australian Navy frigate (`ran_ffg_adelaide_shorthull`) are the decided allied roster entries; see Campaign-Design.md for why Australia's other classes (`ran_ddg_perth`, `ran_ss_oberon`) were excluded (all end by 2001).

## Task Force pricing: decided and confirmed as the correct mechanism

The sampled U.S. destroyer, cruiser, F/A-18E and Chinese unit INI files contained no explicit `[TaskForce]` or `TaskForceCost` entry (Modern US Navy vessels 1 of 83, US Naval Aviation aircraft 0 of 34, PLAN vessels 2 of 35, PLAN aircraft 2 of 22, PLAAF aircraft 1 of 22 have one). The official guide confirms: "Missing costs default to 0" and explicitly documents campaign-roster price overrides (`unit_type=variant_list|point_cost` in `player_task_force_roster.ini`) as the supported way to price a modded unit without editing it. **Decision, now guide-confirmed:** every modded unit selected for the player roster has an explicit campaign price override, assigned by class/role band (frigate 140-245, destroyer/amphib 165-400, submarine 210-260, aircraft 22-50/airframe); every base-game selected unit relies on the game's own computed price. These are decided starting values pending in-game Builder confirmation and balance testing.

## Mission-file engine mechanisms confirmed from the reference campaign and guide

These were verified by reading `campaign.ini`, mission `.ini` files and the official Task Force Mode guide directly, not assumed:

- **Mod root:** `Assets/StreamingAssets/<Your Mod Name>/_info.ini` + `campaigns/<campaign>/` is the guide's primary documented layout (also used by `original`). A conflicting guide checklist line says `StreamingAssets/user/<Your Mod Name>/` instead; see the dependency-table note above for the decision and the in-game check still needed.
- **TaskForceModeMissionGenerationType** controls only how the *player's* Taskforce1 is placed: `Generated` (recommended for a first campaign - the generator places the player's actual built force around one authored anchor vessel) vs `Replaced` (player ships fill specific pre-placed slots via `TaskForceModeReplacedUnitIndex`) vs blank (no persistent task force in that mission). It does not control whether the *enemy* side is scripted or procedural - enemy units can simply be fixed `Type`/`VariantReference` placements with no `DynamicGenerationSlot` fields at all, which is what this campaign uses for stable, designated "destroy this group" objectives.
- **`TaskForceModeAnchor=True`** must be set only on `Taskforce1Vessel1`; the generator supplies the rest of the player's purchased force automatically - no need to hand-author placeholder sections for every possible player ship/aircraft.
- **`HasNoUnitsOfType`** (`Condition_Condition1_Taskforce=Taskforce1`, `Condition_Condition1_UnitType=Vessel`) is the engine mechanism this campaign uses for "all deployable player surface vessels destroyed = defeat", confirmed from `06 Raid on Lombok.ini`'s equivalent enemy-side check. This matches the design decision not to use a mandatory flagship-loss trigger, since `TaskForceRequireFlagship=False` is campaign-wide and no mission authors a flagship-only failure trigger.
- Mission environment/geometry/trigger syntax (`[Environment]`, `[Mission]`, `[TaskforceNVesselN]`, `[TriggerN]`, `[TaskforceN_Objectives]`, `[BackgroundData]`) was reverse-engineered from `01 Raid on Okinawa.ini` and cross-checked against three other reference missions for valid `Clouds`/`WindDirection`/condition-type values before being reused in `missions/01 Contact in the South China Sea.ini`.

## Outstanding in-game checks

Design, roster and mission-1 authoring work is complete. The following still require actually running the game (Computer Use was declined for this session, so these are not verified here):

1. Confirm the campaign appears in the in-game campaign-selection list at its current folder location (see the mod-root ambiguity note above) and loads with the six dependencies active.
2. Confirm the Builder actually charges the assigned prices for each modded roster entry, and record the game's computed price for each base-game entry.
3. Play mission 1 and confirm: contact identification works as intended, the Chinese surface group and aircraft behave as placed, the victory trigger fires on destroying both frigates, the `HasNoUnitsOfType` defeat trigger fires correctly, and the briefing/debrief messages display correctly.
4. Confirm selected units' actual equipment, weapons, loadouts, model assets and in-game national markings (especially the Korean Crisis raiders and the North Korean aircraft variants planned for missions 2-4).
5. Test the effective load order of the six dependencies together and record game/mod versions and observed results. Recheck after Workshop updates.

No base-game or Workshop files were changed. Campaign documents and work-in-progress campaign files are maintained separately.
