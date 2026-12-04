# Pacific Shield: campaign design

> **Superseded:** This is the earlier four-mission China/North Korea concept. The active campaign is the ten-mission China-only arc documented in `ten-mission-operational-design.md`; do not use this document as the current roster, objective, or dependency specification.

## Vision

A fictional four-mission, linear Task Force Mode campaign in 2005. A U.S.-led coalition responds to escalating Chinese and North Korean attacks across the South China Sea, East China Sea and Sea of Japan. Missions should ordinarily take 45–60 minutes, with varied pacing and a challenging but fair escalation.

The player starts with points and chooses a small force, then earns fixed rewards and expands it into a large surface force with air and submarine support. The final battle should give the player the opportunity to assemble a major fleet against an approximately equal opponent.

## Player freedom

- Offer the broadest practical roster of verified, period-appropriate U.S. and allied ships, submarines, aircraft and helicopters supported by the installed mods. Unit availability is constrained by actual game assets and a campaign roster, not by a prescribed list of specific ships for each mission.
- Open Task Force Builder before every mission. Provide expected surface, air, submarine and land threats in the briefing and mission card so the player can choose and refit the force.
- Do not impose mission-specific ship allowlists, named-ship requirements or arbitrary surface-unit limits. The player may spend the budget as they wish, including purchasing a carrier early if it is affordable even at the expense of escorts or aircraft.
- Make eligible roster units and period-appropriate loadouts available from the beginning rather than gating them behind mission unlocks. Points, not an artificial progression lock, govern purchases; verify the game's loadout rules support this.
- A carrier should usually become a practical option later as the budget grows; this is an economy target, not a carrier ban or forced unlock. Initial ships and aircraft are player choices, not a preselected force.
- Include aircraft, shipborne helicopters and submarines where the game can actually generate and deploy them. Verify carrier airwing, land-based air, submarine placement and any air-tasking support before promising that a purchased asset participates in a specific mission. Brief any engine-imposed deployment limitations explicitly.
- When a requested class or faction is missing or cannot be verified, document the gap rather than silently substituting another navy or inventing unit IDs.

### Decided coalition roster and prices

This is the campaign's actual roster, implemented in [`campaigns/pacific-shield/player_task_force_roster.ini`](campaigns/pacific-shield/player_task_force_roster.ini), modeled directly on the installed `pacific-strike-task-force` roster format. No mission restricts it further, so every entry is purchasable from mission 1. Base-game entries use the game's own computed Builder price, exactly like the reference campaign (which assigns no manual price to any of its ~50 roster entries). Modded entries get an explicit price because the pricing survey found no `TaskForceCost` in their source files; a missing cost can default to zero, so these would otherwise be free.

| Unit | Variants offered | Source | Price |
| --- | --- | --- | --- |
| `usn_ddg_burke_f1_052_early` | Variant2, 3, 4 | Modern US Navy | 190 |
| `usn_ddg_burke_f1_054_early` | Variant4, 8, 12 | Modern US Navy | 195 |
| `usn_ddg_burke_f2_072_early` | Variant1, 3, 5 | Modern US Navy | 210 |
| `usn_cg_bunker_hill_vls_2004` | Variant1, 2, 3 | Modern US Navy | 245 |
| `usn_dd_spruance_vls_lamps-3` | Variant1, 3, 5 | Modern US Navy | 165 |
| `usn_ffg_ohp_longhull_sh60b` | Variant1, 4, 8 | Modern US Navy | 140 |
| `usn_lha_tarawa_y2k` | Variant3 | Modern US Navy | 380 |
| `usn_lhd_wasp_early` | Variant7 | Modern US Navy | 400 |
| `usn_ssn_los_angeles_flt2_90` | Variant1, 3 | Modern US Navy | 210 |
| `usn_ssn_los_angeles_flt3_90` | Variant9, 12 | Modern US Navy | 215 |
| `usn_ssn_virginia_block1` | Variant1 | Modern US Navy | 260 |
| `usn_cv_kitty_hawk` | Variant1 (1983\|2009) | Base game | Game-computed |
| `jmsdf_ddg_tachikaze_84` | Variant1, 2 | Base game | Game-computed |
| `jmsdf_ddh_haruna` | Variant1, 2 | Base game | Game-computed |
| `jmsdf_dd_hatsuyuki` | Variant3, 4, 5 | Base game | Game-computed |
| `jmsdf_ss_yushio` | Variant8, 9, 10 | Base game | Game-computed |
| `ran_ffg_adelaide_shorthull` | Variant2, 3 | Base game | Game-computed |
| `usn_fa-18c(n)` | Squadron1, 2 | US Naval Aviation | 40/aircraft |
| `usn_fa-18f` | Squadron1, 2 | US Naval Aviation | 48/aircraft |
| `usn_fa-18e` | Squadron1, 2 | US Naval Aviation | 50/aircraft |
| `usn_sh-60b_late` | Squadron1, 4, 8 | Modern US Navy | 25/aircraft |
| `usmc_ah-1w_late` | Squadron1 | US Naval Aviation | 22/aircraft |
| `usn_p-3c` | Squadron14, 29, 31 | Base game | Game-computed |
| `usn_s-3a` | Squadron3 | Base game | Game-computed |
| `usn_e-2c` | Squadron2 | Base game | Game-computed |
| `usn_ea-6b` | Squadron6 | Base game | Game-computed |

Decisions made to reach this list:
- **Carrier:** `usn_cv_kitty_hawk` (base game, no new mod dependency) is the carrier option; its `1983|2009` date covers 2005. Modern US Navy's Ford and Nimitz-2025 hulls are all dated 2017 or later and are excluded as anachronistic.
- **Finale Chinese surface hulls upgraded:** `plan_956em_2005`, `plan_type_052c` Variant5/6 and `plan_type_054_p1` carry explicit 2005 (or 2005-opening) dates in the PLAN pack, better than the originally drafted `plan_956e_2000`/`plan_type_052b_2004`. The enemy order of battle below uses the better-dated hulls.
- **Australia is a light contributor:** every `ran_ddg_perth` and `ran_ss_oberon` variant in the installed assets ends by 2001; only `ran_ffg_adelaide_shorthull` Variant2 (`1981|2005`) reaches 2005. Offering one frigate class, not a larger invented fleet, reflects what the installed assets actually support.
- **JMSDF helicopter dropped:** the only JMSDF helicopter asset found, `jmsdf_hss-2`, is dated 1964 and is excluded as too old; Japanese hulls are offered as pure surface/submarine platforms.
- **P-3C/S-3A/EA-6B used despite stated end dates of 1990/1995:** these airframes remained in real-world front-line service well past those dates (P-3C and EA-6B flew past 2005; S-3B retired in 2016). The file dates are mod data limits, not historical fact, and the decision is to use them for 2005 on that basis.
- **E-2C used for AEW on the same basis:** real E-2C Hawkeyes served well past 1990; no better-dated Hawkeye exists in the audited mod set (the modded `usn_e-2d` options are 2014/2020+).
- **No Korean Crisis allied asset substitution attempted:** none needed; Korean Crisis supplies only the North Korean raider side (below).

### Decided enemy and neutral order of battle

Implemented in [`campaigns/pacific-shield/enemy_theater_roster.ini`](campaigns/pacific-shield/enemy_theater_roster.ini) as a mission-authoring reference (not yet wired as a `DynamicUnitGeneration` file, since missions use placed/Replaced groups, not the generator - see Implementation and validation gates). These are not player-purchasable.

| Mission | Role | Unit | Reference | Source |
| --- | --- | --- | --- | --- |
| 1 | Surface target group | `plan_type_053h3_p1` | Variant1, 2 | PLAN pack |
| 1 | Air threat | `pla_j-7c` | Squadron1 (China) | Base game |
| 2 | Raider target group | `kpn_ms_armed_poltava` | Variant1, 2 | Korean Crisis |
| 2 | Chinese surface attackers | `plan_ff_jianghu2`, `plan_type_053h3_p1` | Variant1, Variant5 respectively | Base game, PLAN pack |
| 2 | Air threat | `pla_f-5` | Squadron1 (North Korea) | Base game |
| 2 | Allied convoy (objective group) | `civ_ms_freighter_a` | Variant1 (US) | Base game |
| 3 | Chinese surface contribution | `plan_ff_jianghu2`, `plan_type_054_p1`, `plan_type_053h3_p1` | Variant1, Variant1, Variant6 respectively | Base game, PLAN pack |
| 3 | Submarine threat | `plan_ssn_han` | Variant1 | Base game |
| 3 | Air threat | `pla_j-7c` | Squadron3 (North Korea) | Base game |
| 4 | Finale surface combat group | `plan_956em_2005`, `plan_type_052c`, `plan_type_054_p1`, `plan_type_053h3_p1` | see enemy roster file | PLAN pack |
| 4 | Submarine threat | `plan_ssn_han` | Variant3 | Base game |
| 4 | Air threat | `pla_j-7c`, `plaaf_j-10a` | Squadron1 each | Base game, PLAAF pack |
| All | Neutral traffic | `civ_ms_freighter_a`, `civ_fv_fishingboat_c`, `civ_fv_fishingboat_d`, `civ_707`, `civ_dc-10` | see enemy roster file | Base game |

`plaaf_j-10a`'s squadron file has no stated date; it is used based on the real J-10A's historical 2003-2005 PLAAF introduction, not mod metadata.

The four-mission order-of-battle table above is an earlier design draft. The active ten-mission campaign instead uses the varied J-7C/H-6D packages and introduces PLAAF J-10As in Missions 8-10; see [`ten-mission-operational-design.md`](ten-mission-operational-design.md) and [`enemy-forces-by-mission.md`](enemy-forces-by-mission.md) for the current authored order of battle.

## Rules of engagement and mission outcomes

- Mix neutral and enemy contacts. Players must identify contacts before firing; neutral traffic should be meaningful rather than decorative. Enemy forces operate weapons-free against the player, subject to the game's actual AI and trigger behavior.
- Penalize neutral casualties without automatically failing the mission, provided the game supports a non-fatal penalty. Investigate supported scoring, reward or objective mechanisms before selecting an implementation. If none can deliver a real penalty without an unwanted failure, return to the user for a decision; do not silently omit the penalty or change it to automatic failure.
- The installed Pacific Strike examples show neutral-unit destruction can trigger a message, and another mission uses a destruction count to fail an objective. They do not establish who caused a neutral loss or how to deduct campaign points. Do not penalize the player for enemy-caused losses without verifying attribution.
- The main missions emphasize defeating enemy forces. A mission may also require protection or survival; its briefing must clearly identify which enemy formations or assets must be destroyed and which supporting conditions apply.
- On defeat, the intended behavior is to retry rather than advance. Verify how the game handles retries, saved damage and rewards before finalizing progression.
- There is no planned mandatory flagship-loss failure or specific hull requirement. Protecting the task force and civilian shipping still matters.

## Campaign economy

- Start with enough points for a small, viable surface force; award fixed spendable points and point-cap increases after each victory. Keep Builder available before every mission and allow spending on repairs, replacements, expansion and support.
- Rearm between missions and make repairs available for points. Use a balanced economy in which damage matters but one costly victory does not automatically make the rest of the campaign unwinnable.
- Grow the available budget enough that the final mission can field a large force. Price ships, loadouts, aircraft and submarines on their actual effective costs and capabilities. Verify nonzero prices for every purchasable modded unit; use campaign roster overrides when required rather than modifying Workshop files.
- Offer Easy, Moderate and Difficult presets, modeled directly on the reference campaign's per-difficulty blocks (`TaskForceModeDifficulty_Easy/Moderate/Difficult` in `campaign.ini`): starting points and cap scale by preset, `ShipIncludesAirwing` is `True` on Easy/Moderate and `False` on Difficult, and the repair-cost modifier rises with difficulty.
- The roster prices below are decided campaign values (see "Decided coalition roster and prices"), not placeholders. The reference campaign itself assigns no explicit roster price to any unit and relies entirely on the game's computed cost; this campaign does the same for every base-game entry and adds an explicit price only to the modded entries that have no `TaskForceCost` in their source file.
- Check that at least one affordable small starting force can complete mission 1, and that sensible spending plus fixed rewards can produce a large force for mission 4. Also test a carrier-heavy purchase, a surface-heavy purchase and losses/repair scenarios; do not require any one of these builds.

### Initial economy proposal

| Preset | Starting points | Initial point cap | Repair multiplier |
| --- | ---: | ---: | ---: |
| Easy | 650 | 650 | 0.75 |
| Moderate | 500 | 500 | 1.0 |
| Difficult | 400 | 400 | 1.25 |

| Completed mission | Fixed spendable points | Fixed cap increase |
| --- | ---: | ---: |
| 1 | 250 | 250 |
| 2 | 400 | 400 |
| 3 | 600 | 600 |
| 4 | 0 | 0 |

The theoretical total spendable points before mission 4, before repairs, discounts, other game rewards or refunds, is 1,900 / 1,750 / 1,650 on Easy / Moderate / Difficult. The cap limits unspent points, not the value of the fleet. Fixed completion rewards and cap increases must be checked in-game.

With the decided prices above (frigates 140-245, destroyers 165-260, amphibious ships 380-400, submarines 210-260, aircraft 22-50/airframe, carrier game-computed), a 500-point Moderate start affords a small escort group (for example two destroyers at ~190-210 each, or a frigate plus a destroyer with points left for a helicopter) but not the carrier on day one; the 1,750-point Moderate total before mission 4 is enough for a large multi-ship, multi-aircraft fleet. This is the intended shape, not an in-game-verified balance pass.

Decided rules: `ShipIncludesAirwing=True` on Easy/Moderate, `False` on Difficult (forcing separate aircraft purchases at the hardest setting, matching the reference campaign); `PurchaseLoadouts=True` so ship loadouts are bought once a hull is unlocked; repairable light and moderate damage at 10% and 25% of unit value before the difficulty modifier; heavy damage not repairable; rearm enabled before every mission. No nation-based purchase discount (`SameNationUnitDiscount=0`), so a coalition commander's nationality does not skew the price model. These rules are set in `campaign.ini` and `commander_settings.ini`; in-game testing of their effect on pacing is still outstanding.


## Mission sequence

The outlines in this section are the original design targets; see "Authored implementation status" below for what has actually been built and what remains untested.

Threat levels below are provisional mission-card values out of five. They communicate planned threat, not dynamically generated enemies or verified balancing. Actual orders of battle, dates, locations, neutral densities and triggers must be validated against available 2005 assets and game/editor support.

The candidate enemy types below are authoring examples, not required player purchases. Their IDs and references exist in installed files; service history, actual loadouts, model resolution and game behavior are not fully verified. Distances are draft nautical-mile offsets from each mission's anchor, not verified positions. Use the editor to confirm open water and flight ranges before implementing them.

### 1. Contact in the South China Sea

- **Situation:** A coalition patrol investigates escalating Chinese interceptions near a busy shipping route. Civilian traffic and ambiguous contacts complicate identification; confirmed hostile surface and air units attack the task force.
- **Player goal:** Identify and defeat the designated hostile attack force while avoiding neutral casualties and preserving a viable task force.
- **Threat estimate:** Surface 2/5; air 2/5; submarine 1/5; land 0/5. Keep the opening encounter achievable by several different small builds.
- **Pacing:** Begin with detection and classification, develop into a short surface/air engagement, then allow time to verify the result and debrief.
- **Progression:** Fixed victory points and cap increase; Builder, rearm and paid repair available before mission 2.
- **Draft setup:** 3 October, central South China Sea. Place the player anchor near the shipping route, with a neutral merchant group ahead and a Chinese surface patrol offset from its course. Include hostile air contacts approaching from a different bearing; an optional submarine must not be required for victory. Choose actual coordinates in the editor after checking navigable water and airfield ranges.
- **Success/failure logic:** Win when the designated hostile surface attack group is destroyed. Lose if all deployable player surface vessels are destroyed before success. Neutral losses produce a non-fatal penalty only if supported. Do not bind the objective to a specific player vessel or require all enemy aircraft to be shot down.
- **Draft order of battle and geometry:** Center near 15.5 N, 116.0 E; player anchor at center heading northeast. Start two PLAN `plan_type_053h3_p1` frigates (`Variant1` and `Variant2`) approximately 45 nm northeast, four neutral merchant contacts along intersecting routes, and two Chinese `pla_j-7c` aircraft (`Squadron1`) approaching from the north. The frigates are the designated surface target group; verify their weapons and service dates before use.
- **Draft sequence:** Present a contact-identification phase at the start; introduce the air threat around 10–15 minutes and seek resolution around 45–60 minutes. Timed events and initial ranges are balancing proposals, not hard deadlines.

### 2. Lifeline to the North

- **Situation:** A coalition convoy transits toward Japan through a contested approach. North Korean maritime and air attackers threaten merchant traffic, with neutral shipping intermingled.
- **Player goal:** Defeat the designated hostile strike force and protect the convoy. Design and test a clear minimum number or proportion of surviving merchants; do not finalize a threshold before convoy size and game trigger support are known.
- **Threat estimate:** Surface 3/5; air 2/5; submarine 2/5; land 0/5. Make convoy defense possible with a variety of fleets, not a single prescribed escort.
- **Pacing:** Detection and escort preparation, followed by staggered attacks and a clear completion window.
- **Progression:** Fixed victory points and cap increase; Builder, rearm and paid repair available before mission 3.
- **Draft setup:** 10 October, approaches to the Korea Strait. Place three allied convoy merchants on a northbound route; place the player anchor close enough to escort them, with neutral traffic on a crossing course. North Korean surface and air attackers enter from the Korean side. Exact types, starting distances and timings require verification.
- **Success/failure logic:** Win when the designated attacking surface group is destroyed and at least two of the three convoy merchants reach the destination. Lose if fewer than two can still reach it, or if all deployable player surface vessels are lost before success. Verify that convoy survival and arrival triggers handle damaged or delayed ships correctly.
- **Reference evidence:** A base-game mission uses `UnitDestroyed` with `MinimumUnits=2` for a group of four neutral vessels; this supports investigating a two-loss trigger, but the three-merchant arrival condition and generated fleet-loss check still need verification.
- **Draft order of battle and geometry:** Center near 35.1 N, 130.3 E; three allied `civ_ms_freighter_a` merchants move north with the player anchor nearby, while four neutral merchants cross the route. Two `kpn_ms_armed_poltava` raiders and two North Korean `pla_f-5` aircraft (`Squadron1`) approach from separate bearings. The raiders have North Korean nation metadata but their actual 2005 service and disguised flags are unverified; they are provisional fictional units, not historical claims.
- **Draft sequence:** Begin with convoy formation and classification; introduce the two attack axes in stages over roughly 10–35 minutes. End only when the designated raiders are destroyed and the two-merchant arrival requirement is satisfied, or when failure conditions are met.
- **Faction and submarine check:** The escorted convoy is an explicitly designated allied objective group, not the separate neutral traffic; verify the game can distinguish their loss conditions. The 2/5 submarine estimate assumes an optional verified hostile submarine or credible submarine threat; if neither can be implemented, lower the displayed estimate rather than inventing a North Korean variant.

### 3. Northern Warning

- **Situation:** In the Sea of Japan, North Korean maritime attacks escalate while Chinese forces enter the area. A mix of civilian traffic, air contacts and a submarine threat demands careful classification.
- **Player goal:** Defeat the designated attacking surface group while surviving the air and submarine threats and avoiding neutral losses.
- **Threat estimate:** Surface 3/5; air 3/5; submarine 3/5; land 1/5 if verified assets and geography justify it.
- **Pacing:** A reconnaissance and contact-identification phase leads to a multi-domain engagement; avoid forcing a particular anti-submarine ship or aircraft.
- **Progression:** Fixed victory points and cap increase large enough, together with previous rewards, to support preparation for the final battle.
- **Draft setup:** 15 October, Sea of Japan east of the Korean Peninsula. Anchor the task force away from the coast, with civilian traffic between opposing forces. Use a North Korean surface attack group, a separate air threat and a submerged contact; represent Chinese involvement with verified forces if available.
- **Success/failure logic:** Win when the designated attacking surface group is destroyed. Lose if all deployable player surface vessels are lost before success. Air and submarine threats should be dangerous without requiring the player to destroy a distant airbase or locate a submarine that can evade indefinitely.
- **Draft order of battle and geometry:** Center near 39.0 N, 130.0 E, with the player anchor south of the contact area. Start two Korean Crisis armed merchant raiders, one Chinese `plan_ff_jianghu2` frigate and one Chinese `plan_ssn_han` submarine on different approach paths; use North Korean `pla_j-7c` (`Squadron3`) as the air threat and four neutral surface contacts. Verify period and national markings, particularly for the armed merchants and aircraft.
- **Draft sequence:** Use early contacts to encourage identification, then coordinate the surface, air and submarine threats over the middle of the engagement. Surface attackers form the required target group; the submarine is a threat, not a mandatory kill.

### 4. Pacific Shield

- **Situation:** A Chinese-led force challenges the reinforced coalition in the approaches to Japan. North Korean support and neutral traffic may be present where verified assets and mission pacing permit.
- **Player goal:** Defeat the designated enemy combat force while keeping the player's task force capable of completing the action and minimizing neutral casualties.
- **Threat estimate:** Surface 5/5; air 4/5; submarine 4/5; land 1/5 if appropriate. Tune to be challenging but fair for a large fleet with different viable compositions.
- **Pacing:** Allow time for detection and fleet positioning, then a major combined-arms engagement and debrief within the target duration.
- **Adversary scaling:** Prefer matching or scaling enemy strength to the player's deployed force or point expenditure **only if the game supports it reliably**. Investigate actual scripting and generation capabilities first. If unsupported, use a fixed opponent balanced against a representative endgame fleet and clearly document that it does not adapt. Do not claim equal strength for every possible player build.
- **Completion:** Mark the mission as the final Task Force mission and verify debrief and campaign completion.
- **Draft setup:** 22 October, East China Sea southwest of Japan. Place the player anchor with maneuvering room, neutral traffic outside the direct line between forces, and a Chinese-led surface group with air and submarine support. The actual enemy composition depends on audited assets and a balanced endgame fleet.
- **Success/failure logic:** Win when the designated opposing surface combat group is destroyed. Lose if all deployable player surface vessels are lost before success. Do not make an enemy submarine's detection or every aircraft's destruction mandatory for completion.
- **Decided order of battle and geometry:** Center near 29.0 N, 126.0 E, with the player anchor in open water and neutral traffic outside the direct approach. The fixed-strength finale force is one `plan_956em_2005`, two `plan_type_052c` (Variant5, 6) destroyers, two `plan_type_054_p1` frigates, two `plan_type_053h3_p1` (Variant5, 6) frigates, one `plan_ssn_han` (Variant3) submarine, and four Chinese `pla_j-7c` plus `plaaf_j-10a` aircraft - see [`enemy_theater_roster.ini`](campaigns/pacific-shield/enemy_theater_roster.ini). This is a decided authoring target, not evidence that it is equal to a player's fleet; balance against actual player fleets is still an in-game test.
- **Draft sequence:** Allow positioning and identification early, then coordinate air, submarine and surface attacks through the middle of the mission. Resolve on destruction of the designated hostile surface group; validate 45–60-minute pacing and adjust force size or ranges after testing.

## Asset and deployment decisions

- Mission 1 uses PLAN `plan_type_053h3_p1` Variant1/2. Missions 2 and 3 mix the base `plan_ff_jianghu2` Variant1 with PLAN pack frigates; Mission 3 also uses base `plan_ssn_han` Variant1. Mission 4 uses the upgraded finale force above (`plan_956em_2005`, `plan_type_052c`, `plan_type_054_p1`, `plan_type_053h3_p1` Variant5/6, `plan_ssn_han` Variant3). See the roster and enemy-roster tables above for the full list and reasoning.
- Missions 2 and 3 use Korean Crisis `kpn_ms_armed_poltava` Variant1/2 as the North Korean raider group. This makes Korean Crisis a campaign dependency; its compatibility and in-game appearance still need confirming, but no substitute North Korean surface raider exists in the audited assets, so this is the decided choice rather than an open gap.
- Chinese aircraft: base `pla_j-7c` Chinese `Squadron1` for missions 1 and 4, North Korean `Squadron3` for mission 3; base `pla_f-5` North Korean `Squadron1` for mission 2; PLAAF pack `plaaf_j-10a` `Squadron1` added to mission 4 as a stronger finale fighter. Their files name `AirToAir` and `Strike` loadouts; the specific loadout assigned per mission is an authoring step for task 3/4, not yet fixed.
- For the allied mission 2 convoy, base `civ_ms_freighter_a` Variant1 is the one designated objective merchant; Variant4-8 (also US-flagged) are used as general neutral/background traffic across missions.
- All four missions are intended to support player surface forces and shipborne aircraft when generated. Land-based air tasking, airbase preparation and player submarine placement remain unproven for each mission; do not promise these capabilities in mission briefings until verified. A player-built force without a particular class should not be prevented from satisfying the surface-group objectives, but only diverse play-tests can establish that.

## User playtest feedback and follow-up

The user played Mission 1 on Moderate, built a task force, and reported that it worked well after fighting off two Chinese ships and two fighters. The following observations are implementation requirements for the remaining mission work and balance follow-up:

- The map did not show the engagement area or possible enemy locations. Investigate supported map annotations and make operational/contact areas clear without revealing exact hostile positions; if the game has no suitable overlay, communicate the areas through briefing text and mission geometry.
- Enemy ships were already within engagement range at the start of Mission 1. Use actual weapon ranges to provide a modest contact-identification window in upcoming missions; avoid excessive starting distances. Reassess Mission 1's range during balancing.
- Increase the variety of enemy ships and aircraft across missions using the audited roster.
- Provide airbases from Mission 2 onward and make their map locations and force deployment clear. Verify the airbase and aircraft workflow in-game before treating it as supported.
- The user has not confirmed Mission 1 debrief, reward, or save/reload behavior.
- The user reports that briefings were absent from the Task Force campaign menu, Missions 2 and 3 felt too easy with North Korean ships, all ships approached from one direction, and the convoy had too many cargo ships. They requested Chinese ships, more varied approaches and neutral ships/aircraft, and one convoy merchant.

## Authored implementation status

All four mission files are authored. Mission 1's surface contacts now start roughly 68 nm away rather than 45 nm; actual detection and weapon envelopes remain to be tested. Campaign and briefing maps have operating and estimated contact areas plus deployment zones. Missions 2-4 add airbase markers and player airfields at Tsuiki (33.685 N, 131.04 E), Miho (35.4922 N, 133.236 E), and Kadena (26.3553 N, 127.7664 E), respectively. Coordinates follow [Tsuiki airport data](https://metar-taf.com/airport/RJFZ-jasdf-tsuiki-air-base), [Miho airport data](https://notac.aero/airports/RJOH/), and the installed base-game airport list; runway placement and operation remain untested.

Mission 2 now designates only `NeutralVessel1` as the convoy merchant, so Generated player vessels do not overwrite it. Both raiders target it, and its arrival is latched; its loss before arrival causes defeat. Two other merchants and three fishing boats are neutral background traffic, not convoy members. The mission adds two Chinese ships, and Mission 3 adds two more Chinese frigates to its existing Chinese ship and two North Korean raiders. All four missions have dispersed surface approaches, additional fishing boats and civilian airliners. The trigger ordering, neutral identification, attacks, arrival behavior, routes and revised balance need play-testing. Mission 2 has no submarine, so its campaign-card submarine threat is disabled. Missions 3 and 4 include a Chinese submarine; the finale uses the fixed seven-ship force above, not adaptive scaling.

Each mission now has an English pre-mission XAML briefing and symbol-generated map configured using installed mission examples. Campaign-menu rendering, map visibility and the briefing's actual access path still require in-game confirmation.

The airbase and two CAP/one recon airborne tasking slots follow the installed Pacific Strike patterns. Only purchased, unassigned aircraft can fill those tasking rows; ship-assigned aircraft remain with their host. Airbase prep, unfilled slots, deployable submarines and the generated mission output are not yet verified in-game.

## Implementation and validation gates

1. Audit the full intended coalition roster and the enemy/neutral units, including nation, variant, squadron, service period, weapons and model references. The user confirms installed mods and their dependencies load; campaign-specific asset behavior and a portable minimum dependency set still need testing.
2. Verify local campaign discovery, roster pricing, Builder availability, carrier and submarine generation, AI engagement behavior, neutral-casualty penalties and retry semantics using installed references and in-game tests.
3. Design victory conditions around enemy groups or tags that remain valid after Task Force generation. Ensure changing the player's ship selection does not break objectives or triggers.
4. Build and play-test each mission against diverse force compositions and all difficulty presets. Test neutral losses, defeat/retry, fixed rewards, persistence, repair, rearm, fleet growth and completion. Measure actual playtime and tune toward 45–60 minutes without an arbitrary deadline unless explicitly designed.
5. Test finale scaling if supported. Otherwise document the fixed-strength fallback and test multiple fleet sizes. Record blocked checks rather than representing untested behavior as working.

The base-game examples contain mission-variable actions, but no variable-dependent Task Force point reward was found in the campaign INIs inspected. Do not assume mission variables can deduct points or that a reward can be changed by neutral losses.

## Related documents

- [Initial audit](Mod-Unit-Audit.md)
- [Original plan](plan.md): retained for context; this design supersedes its earlier configuration-only scope and its requirement for a separate mission-scripting request.
