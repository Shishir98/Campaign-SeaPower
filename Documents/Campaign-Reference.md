# Pacific Shield Campaign Reference

This is an evidence-led compatibility draft. `[DOCUMENTED]` means supported by an external historical source or repository source; `[FILE]` means the local game or Workshop definition was inspected; `[RUNTIME]` means observed in Sea Power; `[UNKNOWN]` means not yet verified.

## Evidence and selection rules

- [FILE] The campaign inventory is `../Unit-Inventory.csv`; variant dates are screening evidence, not a complete historical validation.
- [UNKNOWN] Effective load order and runtime asset resolution require a game launch.
- [FILE] Default weapon systems and referenced ammunition have now been traced for the active player and enemy naval units; configured ranges are catalogued below. Their runtime behavior remains [UNKNOWN]. Other sensors and aircraft loadouts still require per-unit or runtime verification.
- [UNKNOWN] No selected asset below has runtime confirmation.
- Static date warnings are explicit: selected coastal radar/launcher/AAA variants have no inventory service dates, so their 2005 suitability is qualified in [Campaign-Design.md](Campaign-Design.md); generic fishing-boat variants and the friendly airfield unit also have no inventory dates. Type 054 mod metadata starts in 2005, while independent commissioning dates place both selected hulls in service before their authored mission dates.
- [DOCUMENTED] Historical framing and citations are retained in [the 2005 source of truth](sea_power_2005_campaign_source_of_truth.md).

## Selected coalition player assets

| Category | Exact unit ID / provider | 2005 status | Sensors / weapons / loadouts | Evidence |
|---|---|---|---|---|
| Carrier | `usn_cv_kitty_hawk` / base game, Variant1 | The variant is stated 1983-2009. Kitty Hawk was forward-deployed to Yokosuka in 2005. | [FILE] Hull weapon fit is in the naval inventory below; embarked-aircraft stores and loadouts remain [UNKNOWN]. | [DOCUMENTED] KITTY HAWK service history; [FILE] variant and base provider. |
| Cruiser | `usn_cg_bunker_hill_vls_2004` / Euromod Modern US Navy, Variants1-3 | Variant file states 2004-2014. | [FILE] Default hull weapon fit and configured ammunition ranges are in the naval inventory below; runtime fit remains [UNKNOWN]. | [FILE] variant/provider; [UNKNOWN] 2005 tactical fit. |
| Destroyer | `usn_ddg_burke_f1_052_early` / Euromod Modern US Navy, Variants2-4 | Mod variants state 1991/1993/1994-open. | [FILE] Default hull weapon fit and configured ammunition ranges are in the naval inventory below; roster price 190. | [FILE] variant/provider; campaign price override. |
| Destroyer | `usn_ddg_burke_f1_054_early` / Euromod Modern US Navy, Variants4/8/12 | Mod variant dates cover 2005. | [FILE] Default hull weapon fit and configured ammunition ranges are in the naval inventory below; roster price 195. | [FILE] variant/provider. |
| Destroyer | `usn_ddg_burke_f2_072_early` / Euromod Modern US Navy, Variants1/3/5 | Mod variant dates cover 2005. | [FILE] Default hull weapon fit and configured ammunition ranges are in the naval inventory below; roster price 210. | [FILE] variant/provider. |
| Destroyer | `usn_dd_spruance_vls_lamps-3` / Euromod Modern US Navy, Variant1 | Variant1 (`1996-2005`) covers 2005; Variants3/5 (`1996-2003`) were removed for ending before 2005. | [FILE] Weapon-system and magazine references do not fully match in the inspected Default fit; see the inventory caveat below. LAMPS fit remains [UNKNOWN]. Roster price 165. | [FILE] screening only. |
| Frigate | `usn_ffg_ohp_longhull_sh60b` / Euromod Modern US Navy, Variants1/4/8 | Variant dates cover 2005. | [FILE] Default hull weapon fit and configured ammunition ranges are in the naval inventory below; SH-60B fit remains [UNKNOWN]. Roster price 140. | [FILE] variant/provider. |
| Amphibious | `usn_lha_tarawa_y2k`, Variant3 / `usn_lhd_wasp_early`, Variant7 | Mod variants require commissioning/configuration verification. | [FILE] Default hull weapon fits and configured ammunition ranges are in the naval inventory below; embarked aircraft and stores remain [UNKNOWN]. Roster prices 380/400. | [FILE] screening only. |
| SSN | `usn_ssn_los_angeles_flt2_90`, Variants1/3 | Dates cover 2005. | [FILE] Default tube/VLS ammunition references and configured ranges are in the naval inventory below; roster price 210. | [FILE] |
| SSN | `usn_ssn_los_angeles_flt3_90`, Variants9/12 | Dates cover 2005. | [FILE] Default tube/VLS ammunition references and configured ranges are in the naval inventory below; roster price 215. | [FILE] |
| SSN | `usn_ssn_virginia_block1`, Variant1 | Entered service in 2004. | [FILE] Default weapon references and configured ranges, including date-based ammunition mappings, are in the naval inventory below; roster price 260. | [DOCUMENTED] service-era basis; [FILE] provider. |
| JMSDF | `jmsdf_ddg_tachikaze_84`, `jmsdf_ddh_haruna`, `jmsdf_dd_hatsuyuki` | Selected base-game variants' stated dates include the 2005 campaign year. Haruna entered service in 1973. | [FILE] Default hull weapon fits and configured ammunition ranges are in the naval inventory below; runtime fit remains [UNKNOWN]. | [FILE] |
| JMSDF submarine | `jmsdf_ss_yushio`, Variants8-10 | Per-variant 2005 fit must be checked. | [FILE] Default tube ammunition references and configured ranges are in the naval inventory below; runtime fit remains [UNKNOWN]. | [FILE] |
| JMSDF destroyer | `jmsdf_dd_yamagumo`, Variants5/6 | Installed dates are 1974-2005 and 1978-2005; added as period-appropriate older hulls. | [FILE] Variant dates; loadout and effective fit remain [UNKNOWN]. | [FILE] base-game variant file. |
| RAN frigate | `ran_ffg_adelaide_shorthull`, Variants2/3; `ran_ffg_adelaide_93`, Variants1-6 | Base-game and Workshop Adelaide variants cover the 2005 campaign year. | [FILE] Workshop hull variants and dates; exact 2005 refit/configuration remains [UNKNOWN]. | [FILE] base game and Royal Australian Defence Forces Workshop package (`3455404959`). |
| RAN amphibious ship | `ran_lsh_tobruk`, Variant1 | Installed date range is 1981-2015. | [FILE] Variant date; loadout and effective fit remain [UNKNOWN]. | [FILE] Royal Australian Defence Forces Workshop package (`3455404959`). |
| RAN patrol boat | `ran_pb_fremantle`, Variants1-15 | Installed variant dates include 2005. | [FILE] Variant dates; small-ship fit and effective cost remain [UNKNOWN]. | [FILE] Royal Australian Defence Forces Workshop package (`3455404959`). |
| RAN submarine | `ran_ssg_collins`, Variants1-6 | Hull dates range from 1996 to 2003. Only the `Default` loadout is dated by 2005; later refits are dated 2008, 2014 and 2022. | [FILE] Inventory loadout dates; actual store restriction and runtime fit remain [UNKNOWN]. | [FILE] Modern Royal Australian Navy Workshop package (`3820759806`). |
| Helicopter | `usn_sh-60b_late`, Squadron1/4/8 / `usmc_ah-1w_late`, Squadron1 | Mod asset dates require per-squadron verification. | [UNKNOWN] weapons and quantity. Roster prices 25/22. | [FILE] |
| Aircraft | `usn_fa-18c(n)`, `usn_fa-18f`, `usn_fa-18e`, Squadrons1-2 | F/A-18E is a 1999 entry; F/A-18C(N)/F and exact 2005 fits remain [UNKNOWN]. | [UNKNOWN] loadout variants, stores and squadron size. Roster prices 40/48/50. | [FILE] + [ASSESSMENT]. |
| Aircraft | `usn_p-3c`, `usn_s-3a`, `usn_e-2c`, `usn_ea-6b` | File end dates do not reflect every real-world front-line retirement. | [UNKNOWN] exact in-game stores and 2005 availability. | [ASSESSMENT]; service facts from historical knowledge. |

## Selected Chinese and land assets

| Category | Exact unit ID / provider | 2005 status | Weapons / effect | Evidence |
|---|---|---|---|---|
| Frigate | `plan_type_053h3_p1` / PLAN, Variants1-4 | Local variant files state 1999 start dates and identify hulls 521-524. Later variants 5/6 carry 2005 start dates and are not used. | [FILE] Default missile, gun, rocket and ammunition ranges are in the naval inventory below; runtime detection and engagement remain [UNKNOWN]. | [FILE] local variant metadata; not independent hull-history proof. |
| Frigate | `plan_ff_jianghu2` / base game, Variants1/2 | Local variant metadata states 1982/1983 starts. | [FILE] Default missile, rocket, gun and ammunition ranges are in the naval inventory below; runtime behavior remains [UNKNOWN]. | [FILE] local variant metadata. |
| Frigate | `plan_type_054_p1` / PLAN, Variant1 = hull 525 Ma'anshan; Variant2 = hull 526 Wenzhou | Commissioned 18 Feb 2005 and 26 Sep 2005 respectively; both are used only after those dates. | [FILE] Default missile, torpedo, rocket, gun and ammunition ranges are in the naval inventory below; no assumption of post-2005 weapons. | [FILE] hull number mapping; [DOCUMENTED] [SeaForces Type 054 class record](https://seaforces.org/marint/China-Navy-PLAN/Frigates/Type-054-Jiangkai-I-class.htm). |
| Destroyer | `plan_type_052b_2004` / PLAN, Variant1 | Local inventory states 2004-2018; used as a fixed air-defense escort in Missions 1–9 (omitted in Mission 10 CVBG finale). | [FILE] Default missile, torpedo, rocket, gun and ammunition ranges are in the naval inventory below; runtime detection and engagement remain [UNKNOWN]. | [FILE] local variant metadata; no independent ship-history validation. |
| Destroyer candidate, excluded | `plan_type_052c` / PLAN, Variant5 = hull 170 Lanzhou; Variant6 = hull 171 Haikou | Local mod metadata labels both 2005+. SeaForces dates hull 170 to 18 Oct 2005 and hull 171 to 26 Dec 2005; another source gives hull 170 as commissioned in 2004. Neither variant is used because the dates conflict and hull 171 postdates the campaign. | [UNKNOWN] effective fit; avoid treating mod year labels as proof of operational availability. | [FILE] local variant mapping; [DOCUMENTED] [SeaForces Type 052C record](https://seaforces.org/marint/China-Navy-PLAN/Destroyers/Type-052C-Luyang-II-class-DDG.htm), [GlobalMil account](https://www.globalmil.com/military/navy/china/destroyers/2016/0403/327.html). |
| Destroyer candidate, excluded | `plan_956em_2005` / PLAN, Variant1 includes hull 138 Taizhou | Taizhou was commissioned 15 Feb 2006, after all campaign missions. | [UNKNOWN] weapons and sensors. | [FILE] local variant mapping; [DOCUMENTED] [SeaForces Project 956EM record](https://seaforces.org/marint/China-Navy-PLAN/Destroyers/Hangzhou-class-DDG.htm). |
| SSN | `plan_ssn_han` / base game, Variants1/3 | Variant1 states 1974-2013 and Variant3 1984-2023. | [FILE] Default Yu-3/Yu-4 torpedo ammunition and configured launch ranges are in the naval inventory below; runtime fit and behavior remain [UNKNOWN]. | [FILE] local variant metadata. |
| Fighter | `pla_j-7c` / base game, Squadron1 | Local inventory identifies Squadron1 as China and states a 1989 start; other national squadrons are excluded. | [UNKNOWN] exact stores and 2005 fit. | [FILE] local inventory. |
| Maritime strike aircraft | `pla_h-6d` / base game, Squadron1 | Inventory states a 1980 start. | Missions use the `AntiShip` loadout; exact stores and performance are [UNKNOWN]. | [FILE] local inventory and mission INIs. |
| Reconnaissance aircraft | `plaaf_kj100a` / Red Storm Arsenal (`3413868677`), Squadron1 | Inventory states a 2001 start (Missions 1, 2, 4–6, 8, and 9; omitted in Mission 10 CVBG finale). | Missions use `Recon`; exact stores and runtime support are [UNKNOWN]. | [FILE] provider and date in local inventory; mission INIs. |
| Fighter | `plaaf_j-10a` / Modern PLAAF Systems (`3812111085`), Squadron1 | The inventory has no squadron service date. Its use in Missions 8–9 is a campaign-era assessment, not a date established by the mod file. | Missions 8–9 use `AirToAir`; exact stores and runtime behavior are [UNKNOWN]. | [FILE] provider in inventory; [ASSESSMENT] timing in the design. |
| Soviet/Russian surface ships | `ru_cv_kuznetsov` Variant1 (Workshop `3438479626`, `1991|2025`, Mission 10), `wp_bpk_udaloy` Variant2, `wp_em_sovremenny` Variant6, `wp_rkr_slava` Variant1 & Variant2 / base game | Inventory date ranges include 2005 for every selected variant. Their appearance in this fictional 2005 campaign is an alternate-history force choice, not a claim about a real Soviet state or deployment. | [FILE] Kuznetsov carries 12× `wp_ss-n-19` (`BlockedByFlightDeck=True`), 288× `wp_sa-n-9`, 8× Kashtan (`su_sa-n-11` + 30 mm), 6× AK-630, 2× RBU-12000, `MG-342` hull sonar (no towed array), `Gurzuf` ECM, and 4× `Sky_Watch` (444 km, gated by `ExcludeFromAIRadarRoutine=True`). `Start_ECM` is authored on Sovremenny in Missions 9–10. [FILE] Mod quirk: `3438479626` `ru_cv_kuznetsov.ini` declares `NumberOfLaunchPoints=8` while `[Elevator2]`/`[TaxiPath9]` reference `LaunchPoint9` — watch in `TC-R01`/`TC-R02` (`Player.log`). | [FILE] local Workshop/base-game definitions and mission INIs; [UNKNOWN] runtime deck ops and radar-routine gating. |
| Carrier fighter | `wp_su-33` / Workshop `3438479626`, `Squadron1` & `Squadron2` (`1998`, Mission 10) | Inventory states 1998 start (`2005 in stated range`). **Workshop overlap `[FILE]`:** enabled `3790775879` (*Operation Shchit Rodiny*) also defines `aircraft/wp_su-33.ini` with divergent loadouts and an `unknown` date row; Mission 10 restricts loadouts to the safe intersection (`AirToAir`, `AirToAirLongRange`, `AntiShipHeavy`). | [FILE] `AirToAir` (4× `wp_aa-11`, 2× `wp_aa-10d`, 2× `wp_aa-10c`), `AirToAirLongRange` (2× `wp_aa-11`, 2× `wp_aa-10c`), `AntiShipHeavy` (2× `wp_aa-11`, 2× `wp_aa-10c`, 1× `su_ss-n-22_air` `SovietAdvancedASM` `135 NM`), `N001VE_Early` radar (`~89 NM`, `HasDataLink=True`, `Role=AirAndSurface`). Mission 10 fields 18 total (2 airborne CAP `>= 95 NM` standoff + 16 hangar). | [FILE] `3438479626` & `3790775879` definitions; [UNKNOWN] runtime AI launch/recovery (`TC-R02`/`TC-R03`/`TC-R08`). |
| Friendly land asset | `airfield_small_1`, Variant1 / base game | Friendly airfield-preparation asset in the 8 surface missions (M1–M2, M4–M6, M8–M10) with `CampaignTag=airfield_small_1_Variant1_05` and 4 accountable ammo categories (`Phoenix`, `Harpoon`, `AdvancedARM`, `AirTorpedo`); Kadena is a protected objective in Mission 8. | [UNKNOWN] airbase launch, preparation, recovery and damage-trigger behavior. | [FILE] mission and inventory; [UNKNOWN] runtime. |
| Enemy PLAN airfield | `airfield_small_1`, Variant3 / base game, Missions 4–6 and 9 | China-nation small airfield under coastal SA-8/SA-2 cover; `CustomAirGroup` stocks military combat types; launches via military `CivilianRoute` sections. Mission 7 uses pre-positioned airborne `wp_tu-142m` (Size=VeryLarge); Missions 8 and 10 have none. | [FILE] mission INI authoring. [UNKNOWN] runtime takeoff, prep, recovery and damage. | [FILE] mission and inventory; [UNKNOWN] runtime. |
| Coastal radar | `wp_cross_slot`, Variant1 / base game | Notional Chinese sites in Missions 1-7, 9 and 10; no exact historical battery coordinates are claimed. | [FILE] `Cross_Slot` is a surface-search radar with 80 km configured range and data link. [UNKNOWN] actual detection, cueing, and target sharing. | [FILE] definition and Chinese variant; [ASSESSMENT] plausible 2005 use; see [Campaign Design](Campaign-Design.md). |
| Coastal missile proxy | `wp_asc_rubezh`, Variant1 / base game, Missions 3–7, 9 and 10 `Nation=China` override | Soviet 4K51 Rubezh used as a radar-equipped gameplay proxy for China's legacy coastal ASHM layer (replaces optical-only `pla_hy-2_launcher`). | [FILE] `Plank_Shave` search radar (140 km, X-band, data link) + `Plank_Shave_ESM` and four `wp_ss-n-2c` rounds (50 nm max launch, 10 nm passive-IR seeker). [UNKNOWN] faction override, ESM detection, launch and practical range. | [DOCUMENTED] legacy coastal ASHM role; [FILE] proxy definition; no exact site is claimed. |
| SAM proxy | `wp_sam_site_sa-2`, Variant1 / base game, Missions 4–7, 9 and 10 `Nation=China` override | Soviet SA-2 definition used only as a stand-in for China's legacy HQ-2 layer. | [FILE] P-18 search and Fan Song E fire-control sensors with `wp_sa-2` ammunition. [UNKNOWN] faction override, acquisition, firing and terrain. Not an exact HQ-2 asset. | [DOCUMENTED] HQ-2 was in China's 2005 air-defence picture; [FILE] proxy definition. |
| Point defence proxy | `wp_sa-8_launcher`, Variant1 / base game, Missions 2–7, 9 and 10 `Nation=China` override | Soviet SA-8 used as a radar-equipped short-range SHORAD gameplay proxy for 2005 Chinese FM-80/FM-90/HQ-7 point defence (replaces optical-only `pla_aaa_type65`). | [FILE] `Pop_Group_Search` (44.4 km, `HasDataLink=False`), `Pop_Group` FCR and 18 `wp_sa-8` rounds (5.4 nm max launch, 33–13,123 ft). [UNKNOWN] faction override, ESM detection, target acquisition and engagement. | [DOCUMENTED] FM-90/HQ-7 local defence role; [FILE] proxy definition. |
| Air candidates, excluded | `pla_f-5`, `pla_j-7c` non-Chinese squadrons, `pla_z-8` | Not used in the active Chinese enemy order of battle. | Not applicable. | [FILE] local nationality/variant screening; no active mission reference. |
| Excluded coastal missile | `pla_yj-62_tel`, Workshop `3733719765` | Excluded: ammunition file gives IOC 2010 / FOC 2015. HY-3 is also excluded because inspected game text says it was not adopted. | Not used. | [FILE] post-2005 date or unsupported adoption. |
| Unselected SAMs | FM-90, S-300PMU-1 / `wp_sam_site_sa-10`, later HQ-series | No exact Chinese in-game variant and 2005 fit were established for a suitable short-range SAM. `wp_sam_site_sa-10` uses `wp_sa-n-6`, so it is not treated as an exact S-300PMU-1 representation. | Not used. | [UNKNOWN] local fit or exact correspondence; no blanket coverage is implied. |

## Naval weapon inventory and configured ranges

Static inventory of inspected default weapon fits for player units and the fixed enemy order of battle. The newly added optional RAN hulls are date-screened in the roster table above, but their weapon fits and ammunition ranges have not yet been audited here. Each row is one weapon/ammunition type to make the inspected fits easier to scan.

- Selected variants map to the `Default` loadout. Ammunition IDs come from each unit's weapon and magazine definitions.
- In the tables, `V` means Variant (for example, `V1-3` means Variants 1 through 3).
- Missile and torpedo `MaxLaunchRange` values are authored in NM. Gun and CIWS `MaxRange` values are authored in meters and converted at 1 NM = 1,852 m; these are projectile travel ranges, not practical engagement radii.
- Torpedoes without `MaxLaunchRange` show their configured `SpeedSettingRanges` as run distance, not launch radius.
- `Not specified` means no explicit maximum is present in the local ammunition definition. If installed copies conflict, both values are listed; runtime asset resolution is unknown.
- Magazine entries can offer multiple ammunition choices; the table does not imply they are all carried simultaneously. Alternate selectable loadouts, aircraft stores and countermeasures are not included.

### Coalition naval units

| Unit / selected variants | Weapon | Type / role | Ammunition ID | Range / NM |
|---|---|---|---|---|
| `usn_cv_kitty_hawk` / V1 | RIM-7M Sea Sparrow | Missile / SAM | `usn_rim-7m` | 10 |
| `usn_cg_bunker_hill_vls_2004` / V1-3 | RIM-66M-5 | Missile / SAM | `usn_rim-66m-5` | Not specified |
| `usn_cg_bunker_hill_vls_2004` / V1-3 | RIM-162A ESSM | Missile / SAM | `usn_rim-162a` | 27 |
| `usn_cg_bunker_hill_vls_2004` / V1-3 | RGM-109E Tomahawk | Missile / land attack | `usn_rgm-109e` | 950 |
| `usn_cg_bunker_hill_vls_2004` / V1-3 | RUM-139C ASROC | Missile / ASW | `usn_rum-139c` | 16 |
| `usn_cg_bunker_hill_vls_2004` / V1-3 | RGM-84D Harpoon | Missile / anti-ship | `usn_rgm-84d` | 80 |
| `usn_cg_bunker_hill_vls_2004` / V1-3 | MK54 | Torpedo | `usn_mk54_ship` | 12 max launch (Red Storm Arsenal); 4.9 max launch / 5.5, 4.9 run (Main Pack) |
| `usn_cg_bunker_hill_vls_2004` / V1-3 | 127 mm gun | Gun | `usn_cal_127mm_54` | 12.96 projectile range |
| `usn_cg_bunker_hill_vls_2004` / V1-3 | 20 mm Phalanx | CIWS | `usn_cal_20mm_apds` | 1.08 projectile range |
| `usn_ddg_burke_f1_052_early` / V2-4 | MK45 127 mm gun | Gun | `usn_cal_127mm_54` | 12.96 projectile range |
| `usn_ddg_burke_f1_052_early` / V2-4 | RIM-66H SM-2 | Missile / SAM | `usn_rim-66h` | 90 (base game); no max (Main Pack) |
| `usn_ddg_burke_f1_052_early` / V2-4 | RUM-139A ASROC | Missile / ASW | `usn_rum-139a` | 12 (base game); 13 (Main Pack) |
| `usn_ddg_burke_f1_052_early` / V2-4 | RGM-109C3 Tomahawk | Missile / land attack | `usn_rgm-109c3` | 875 |
| `usn_ddg_burke_f1_052_early` / V2-4 | RGM-84D Harpoon | Missile / anti-ship | `usn_rgm-84d` | 80 |
| `usn_ddg_burke_f1_052_early` / V2-4 | MK46 Mod 5 | Torpedo | `usn_mk46_mod5_ship` | 8 / 5 run range at 30 / 45 kt |
| `usn_ddg_burke_f1_052_early` / V2-4 | 20 mm Phalanx | CIWS | `usn_cal_20mm_apds` | 1.08 projectile range |
| `usn_ddg_burke_f1_054_early` / V4,8,12 | MK45 127 mm gun | Gun | `usn_cal_127mm_54` | 12.96 projectile range |
| `usn_ddg_burke_f1_054_early` / V4,8,12 | RIM-66H SM-2 | Missile / SAM | `usn_rim-66h` | 90 (base game); no max (Main Pack) |
| `usn_ddg_burke_f1_054_early` / V4,8,12 | RUM-139A ASROC | Missile / ASW | `usn_rum-139a` | 12 (base game); 13 (Main Pack) |
| `usn_ddg_burke_f1_054_early` / V4,8,12 | RGM-109C3 Tomahawk | Missile / land attack | `usn_rgm-109c3` | 875 |
| `usn_ddg_burke_f1_054_early` / V4,8,12 | RGM-84D Harpoon | Missile / anti-ship | `usn_rgm-84d` | 80 |
| `usn_ddg_burke_f1_054_early` / V4,8,12 | MK46 Mod 5 | Torpedo | `usn_mk46_mod5_ship` | 8 / 5 run range at 30 / 45 kt |
| `usn_ddg_burke_f1_054_early` / V4,8,12 | 20 mm Phalanx | CIWS | `usn_cal_20mm_apds` | 1.08 projectile range |
| `usn_ddg_burke_f2_072_early` / V1,3,5 | MK45 127 mm gun | Gun | `usn_cal_127mm_54` | 12.96 projectile range |
| `usn_ddg_burke_f2_072_early` / V1,3,5 | RIM-156A SM-2ER | Missile / SAM | `usn_rim-156a` | 260 |
| `usn_ddg_burke_f2_072_early` / V1,3,5 | RIM-66M-2 | Missile / SAM | `usn_rim-66m-2` | Not specified |
| `usn_ddg_burke_f2_072_early` / V1,3,5 | RUM-139A ASROC | Missile / ASW | `usn_rum-139a` | 12 (base game); 13 (Main Pack) |
| `usn_ddg_burke_f2_072_early` / V1,3,5 | RGM-109C3 Tomahawk | Missile / land attack | `usn_rgm-109c3` | 875 |
| `usn_ddg_burke_f2_072_early` / V1,3,5 | RGM-84D Harpoon | Missile / anti-ship | `usn_rgm-84d` | 80 |
| `usn_ddg_burke_f2_072_early` / V1,3,5 | MK50 | Torpedo | `usn_mk50_ship` | 8.1 |
| `usn_ddg_burke_f2_072_early` / V1,3,5 | 20 mm Phalanx | CIWS | `usn_cal_20mm_apds` | 1.08 projectile range |
| `usn_dd_spruance_vls_lamps-3` / V1 | MK15 Block 1 Phalanx | CIWS | Not linked to a local magazine | Not resolved |
| `usn_ffg_ohp_longhull_sh60b` / V1,4,8 | RIM-66E | Missile / SAM | `usn_rim-66e` | 25 |
| `usn_ffg_ohp_longhull_sh60b` / V1,4,8 | RGM-84D Harpoon | Missile / anti-ship | `usn_rgm-84d` | 80 |
| `usn_ffg_ohp_longhull_sh60b` / V1,4,8 | MK46 Mod 5 | Torpedo | `usn_mk46_mod5_ship` | 8 / 5 run range at 30 / 45 kt |
| `usn_ffg_ohp_longhull_sh60b` / V1,4,8 | 76 mm gun | Gun | `usn_cal_76mm` | 8.64 projectile range |
| `usn_ffg_ohp_longhull_sh60b` / V1,4,8 | 20 mm Phalanx | CIWS | `usn_cal_20mm_apds` | 1.08 projectile range |
| `usn_lha_tarawa_y2k` / V3 | RIM-116A RAM | Missile / point defence | `usn_rim-116a` | 5 |
| `usn_lha_tarawa_y2k` / V3 | 20 mm Phalanx | CIWS | `usn_cal_20mm_apds` | 1.08 projectile range |
| `usn_lhd_wasp_early` / V7 | RIM-116A RAM | Missile / point defence | `usn_rim-116a` | 5 |
| `usn_lhd_wasp_early` / V7 | RIM-162B ESSM | Missile / SAM | `usn_rim-162b` | Not specified |
| `usn_lhd_wasp_early` / V7 | 20 mm Phalanx | CIWS | `usn_cal_20mm_apds` | 1.08 projectile range |
| `usn_lhd_wasp_early` / V7 | 25 mm MK38 | Gun | `usn_cal_25mm_m2` | 1.30 projectile range |
| `jmsdf_ddg_tachikaze_84` / V1-2 | RIM-66E | Missile / SAM | `usn_rim-66e` | 25 |
| `jmsdf_ddg_tachikaze_84` / V1-2 | RGM-84C Harpoon | Missile / anti-ship | `usn_rgm-84c` | 65 |
| `jmsdf_ddg_tachikaze_84` / V1-2 | RUR-5 ASROC | Missile / ASW | `usn_rur-5` | 6 |
| `jmsdf_ddg_tachikaze_84` / V1-2 | MK46 Mod 5 | Torpedo | `usn_mk46_mod5_ship` | 8 / 5 run range at 30 / 45 kt |
| `jmsdf_ddg_tachikaze_84` / V1-2 | MK42 127 mm gun | Gun | `usn_cal_127mm` | 12.42 projectile range |
| `jmsdf_ddg_tachikaze_84` / V1-2 | 20 mm Phalanx | CIWS | `usn_cal_20mm_apds` | 1.08 projectile range |
| `jmsdf_ddh_haruna` / V1-2 | RUR-5 ASROC | Missile / ASW | `usn_rur-5` | 6 |
| `jmsdf_ddh_haruna` / V1-2 | MK46 | Torpedo | `usn_mk46_ship` | 5 max launch |
| `jmsdf_ddh_haruna` / V1-2 | MK42 127 mm gun | Gun | `usn_cal_127mm` | 12.42 projectile range |
| `jmsdf_dd_hatsuyuki` / V3-5 | RIM-7M Sea Sparrow | Missile / SAM | `usn_rim-7m` | 10 |
| `jmsdf_dd_hatsuyuki` / V3-5 | RGM-84C Harpoon | Missile / anti-ship | `usn_rgm-84c` | 65 |
| `jmsdf_dd_hatsuyuki` / V3-5 | RUR-5 ASROC | Missile / ASW | `usn_rur-5` | 6 |
| `jmsdf_dd_hatsuyuki` / V3-5 | MK46 Mod 5 | Torpedo | `usn_mk46_mod5_ship` | 8 / 5 run range at 30 / 45 kt |
| `jmsdf_dd_hatsuyuki` / V3-5 | 76 mm gun | Gun | `usn_cal_76mm` | 8.64 projectile range |
| `jmsdf_dd_hatsuyuki` / V3-5 | 20 mm Phalanx | CIWS | `usn_cal_20mm_apds` | 1.08 projectile range |
| `ran_ffg_adelaide_shorthull` / V2-3 | RIM-66B | Missile / SAM | `usn_rim-66b` | 25 |
| `ran_ffg_adelaide_shorthull` / V2-3 | RGM-84A Harpoon | Missile / anti-ship | `usn_rgm-84a` | 65 |
| `ran_ffg_adelaide_shorthull` / V2-3 | MK46 | Torpedo | `usn_mk46_ship` | 5 max launch |
| `ran_ffg_adelaide_shorthull` / V2-3 | 76 mm gun | Gun | `usn_cal_76mm` | 8.64 projectile range |
| `ran_ffg_adelaide_shorthull` / V2-3 | 20 mm Phalanx | CIWS | `usn_cal_20mm_apds` | 1.08 projectile range |

**Spruance fit caveat:** the selected Default unit file has two Phalanx weapon-system sections, but their magazine reference is missing. Its VLS, SAM, gun and torpedo magazine sections are not linked to active weapon-system sections, so they are not counted as usable weapons.

### Coalition submarines

| Unit / selected variants | Weapon | Type / role | Ammunition ID | Range / NM |
|---|---|---|---|---|
| `usn_ssn_los_angeles_flt2_90` / V1,3 | MK48 Mod 5 | Torpedo | `usn_mk48_5` | 25 / 20 / 14 / 8.5 run range at 28 / 40 / 55 / 65 kt |
| `usn_ssn_los_angeles_flt2_90` / V1,3 | UGM-84D Harpoon | Missile / anti-ship, tube-launched | `usn_ugm-84d` | 80 |
| `usn_ssn_los_angeles_flt2_90` / V1,3 | UGM-109B1 Tomahawk | Missile / land attack, tube-launched | `usn_ugm-109b1` | Not specified |
| `usn_ssn_los_angeles_flt2_90` / V1,3 | UGM-109C3 Tomahawk | Missile / land attack, VLS | `usn_ugm-109c3` | Not specified |
| `usn_ssn_los_angeles_flt3_90` / V9,12 | MK48 Mod 5 | Torpedo | `usn_mk48_5` | 25 / 20 / 14 / 8.5 run range at 28 / 40 / 55 / 65 kt |
| `usn_ssn_los_angeles_flt3_90` / V9,12 | UGM-84D Harpoon | Missile / anti-ship, tube-launched | `usn_ugm-84d` | 80 |
| `usn_ssn_los_angeles_flt3_90` / V9,12 | UGM-109B1 Tomahawk | Missile / land attack, tube-launched | `usn_ugm-109b1` | Not specified |
| `usn_ssn_los_angeles_flt3_90` / V9,12 | UGM-109C3 Tomahawk | Missile / land attack, VLS | `usn_ugm-109c3` | Not specified |
| `usn_ssn_virginia_block1` / V1 | MK48-6 | Torpedo | `usn_mk48_6` | 25 / 20 / 14 / 8.5 run range at 28 / 40 / 55 / 65 kt |
| `usn_ssn_virginia_block1` / V1 | UGM-84G Harpoon | Missile / anti-ship, tube-launched | `usn_ugm-84g` | Not specified |
| `usn_ssn_virginia_block1` / V1 | UGM-109E Tomahawk | Missile / land attack | `usn_ugm-109e` | Not specified |
| `jmsdf_ss_yushio` / V8-10 | Type 80 | Torpedo | `jmsdf_type80` | Up to 18 run range |
| `jmsdf_ss_yushio` / V8-10 | UGM-84A Harpoon | Missile / anti-ship, tube-launched | `usn_ugm-84a` | 65 |

The Virginia's date-based ammunition aliases map the 2005-era default to MK48-6 and UGM-109E; runtime alias resolution is not confirmed. The Type 80 figure is run distance, not launch radius.

### Hostile naval units

| Unit / selected variants | Weapon | Type / role | Ammunition ID | Range / NM |
|---|---|---|---|---|
| `plan_type_053h3_p1` / V1-4 | HHQ-7 | Missile / SAM | `plan_hhq-7` | 8.1 |
| `plan_type_053h3_p1` / V1-4 | YJ-83 | Missile / anti-ship | `plan_yj-83` | 85 |
| `plan_type_053h3_p1` / V1-4 | FQF-3200N / RGB-81 | ASW rocket | `plan_rgb-81` | 1.73 |
| `plan_type_053h3_p1` / V1-4 | PJ-33B 100 mm gun | Gun | `plan_cal_100mm_hevt` | 8.10 projectile range |
| `plan_type_053h3_p1` / V1-4 | PJ-76A 37 mm gun | Gun | `plan_cal_37mm` | 4.59 projectile range |
| `plan_ff_jianghu2` / V1-2 | HY-1 / SY-1A | Missile / anti-ship | `plan_sy-1a` | 23.6 |
| `plan_ff_jianghu2` / V1-2 | FQF-1200 | ASW rocket | `plan_type62dc` | 0.783 |
| `plan_ff_jianghu2` / V1-2 | 100 mm Type 79A gun | Gun | `wp_cal_100mm` | 11.34 projectile range |
| `plan_ff_jianghu2` / V1-2 | 37 mm Type 61 gun | Gun | `wp_cal_37mm` | 1.89 projectile range |
| `plan_type_054_p1` / V1-2 | HHQ-7 | Missile / SAM | `plan_hhq-7` | 8.1 |
| `plan_type_054_p1` / V1-2 | YJ-83 | Missile / anti-ship | `plan_yj-83` | 85 |
| `plan_type_054_p1` / V1-2 | FQF-3200N / RGB-81 | ASW rocket | `plan_rgb-81` | 1.73 |
| `plan_type_054_p1` / V1-2 | Yu-7 | Torpedo | `plan_yu-7_ship` | 7.6 / 5 run range at 35 / 43 kt |
| `plan_type_054_p1` / V1-2 | PJ-87 100 mm gun | Gun | `plan_cal_100mm_hevt` | 8.10 projectile range |
| `plan_type_054_p1` / V1-2 | PJ-13A 30 mm | CIWS | `pla_cal_apfsds_30mm` | 1.62 projectile range |
| `plan_type_052b_2004` / V1 | 9M317 / SA-N-7 | Missile / SAM | `plan_9m317` | 27 |
| `plan_type_052b_2004` / V1 | YJ-83 | Missile / anti-ship | `plan_yj-83` | 85 |
| `plan_type_052b_2004` / V1 | FQF-3200N / RGB-81 | ASW rocket | `plan_rgb-81` | 1.73 |
| `plan_type_052b_2004` / V1 | Yu-7 | Torpedo | `plan_yu-7_ship` | 7.6 / 5 run range at 35 / 43 kt |
| `plan_type_052b_2004` / V1 | PJ-87 100 mm gun | Gun | `plan_cal_100mm_hevt` | 8.10 projectile range |
| `plan_type_052b_2004` / V1 | Type 730 30 mm | CIWS | `pla_cal_apfsds_30mm` | 1.62 projectile range |
| `wp_bpk_udaloy` / V2 | SS-N-14B | Missile / ASW | `wp_ss-n-14b` | 27 |
| `wp_bpk_udaloy` / V2 | RBU-6000 / RGB-60 | ASW rocket | `wp_rgb-60` | 3 |
| `wp_bpk_udaloy` / V2 | SET-65 | Torpedo | `wp_set-65` | 8.7 max launch |
| `wp_bpk_udaloy` / V2 | AK-100 100 mm gun | Gun | `wp_cal_100mm` | 11.34 projectile range |
| `wp_bpk_udaloy` / V2 | AK-630 30 mm | CIWS | `wp_cal_30mm` | 2.16 projectile range |
| `wp_em_sovremenny` / V6 | SA-N-7 | Missile / SAM | `wp_sa-n-7` | 18.9 |
| `wp_em_sovremenny` / V6 | SS-N-22 | Missile / anti-ship | `wp_ss-n-22` | 50 |
| `wp_em_sovremenny` / V6 | RBU-1000 / RGB-10 | ASW rocket | `wp_rgb-10` | 0.54 |
| `wp_em_sovremenny` / V6 | SET-65 | Torpedo | `wp_set-65` | 8.7 max launch |
| `wp_em_sovremenny` / V6 | AK-130 130 mm gun | Gun | `wp_cal_130mm` | 13.79 projectile range |
| `wp_em_sovremenny` / V6 | AK-630 30 mm | CIWS | `wp_cal_30mm` | 2.16 projectile range |
| `wp_rkr_slava` / V1–2 | SA-N-6 | Missile / SAM | `wp_sa-n-6` | 50 |
| `wp_rkr_slava` / V1–2 | SA-N-4 | Missile / SAM | `wp_sa-n-4` | 5.4 |
| `wp_rkr_slava` / V1–2 | SS-N-12 | Missile / anti-ship | `wp_ss-n-12` | 300 |
| `wp_rkr_slava` / V1–2 | RBU-6000 / RGB-60 | ASW rocket | `wp_rgb-60` | 3 |
| `wp_rkr_slava` / V1–2 | SET-65 | Torpedo | `wp_set-65` | 8.7 max launch |
| `wp_rkr_slava` / V1–2 | AK-130 130 mm gun | Gun | `wp_cal_130mm` | 13.79 projectile range |
| `wp_rkr_slava` / V1–2 | AK-630 30 mm | CIWS | `wp_cal_30mm` | 2.16 projectile range |
| `ru_cv_kuznetsov` / V1 (`3438479626`) | SS-N-19 Granit | Missile / anti-ship (`BlockedByFlightDeck=True`) | `wp_ss-n-19` | 12× VLS (Mission 10) |
| `ru_cv_kuznetsov` / V1 (`3438479626`) | SA-N-9 Klinok | Missile / SAM | `wp_sa-n-9` | 288× VLS (Mission 10) |
| `ru_cv_kuznetsov` / V1 (`3438479626`) | Kashtan CADS-N-1 | SAM / CIWS | `su_sa-n-11` + 30 mm | 8× mounts, 384× SAM (Mission 10) |
| `ru_cv_kuznetsov` / V1 (`3438479626`) | RBU-12000 / RGB-12 | ASW rocket | `su_rgb-12` | 2× launchers, 144× rockets (Mission 10) |

### Hostile submarines

| Unit / selected variants | Weapon | Type / role | Ammunition ID | Range / NM |
|---|---|---|---|---|
| `plan_ssn_han` / V1,3,4,5 | Yu-3 | Torpedo (no towed array; `SQZ-3` bow sonar, `LJQ-358G` radar) | `plan_yu-3` | 8.5 max launch (Missions 2, 4, 6, 8, 9, 10) |
| `plan_ssn_han` / V1,3,4,5 | Yu-4 | Torpedo | `plan_yu-4` | 8.1 max launch |
| `wp_ss_kilo` / V2,3,6,7,10 | 53-65K / TEST-71 / SET-65 | Diesel-electric SSK (`original`, 1981–2016; no towed array; `MGK-400` bow sonar, stealth Telegraph 1–2) | Base-game submarine torpedoes | `[FILE]` 2005-in-range variants used in Missions 3, 5, 7, 8, and 10 |
| `wp_ssn_victor3_imp` / V1,2,4 | 53-65K / TEST-71 / SS-N-15 / SS-N-16 | Nuclear SSN (`original`, 1988–2013; towed array `MGK-500_TA`, `MinDeploySpeed=5.0 kt`) | Base-game SSN weapons | `[FILE]` 2005-in-range variants used in Missions 7, 9, and 10 |

### Hostile ASW aircraft & helicopters (Missions 2–10)

| Unit / squadron | Provider | Loadout | Key ASW stores / role |
|---|---|---|---|
| `wp_tu-142m` / `Squadron1` | `original` (1975+) | `ASW` | `wp_rgb-1` passive sonobuoys, long-range ASW patrol (Mission 7) |
| `wp_ka-27` / `Squadron1` | `original` (1977+) | `ASW` | `wp_rgb-nm1` sonobuoys, `wp_umgt-1` torpedoes (`HomeBase` Udaloy in M3–M10; Kuznetsov in M10) |
| `plan_ka-28` / `Squadron1` | `3775128499` (1997+) | `ASW` | `wp_rgb-nm1` sonobuoys, `plan_yu-7_air` torpedoes (`HomeBase` Type 052B, Missions 2, 4–6, 8–9) |
| `plan_z-9c` / `Squadron1` *(retired from active M10 OOB)* | `3775128499` (1987+) | `ASWKiller` | `plan_yu-7_air` torpedoes (no sonobuoys carried; retained only in synthetic unit-test fixture) |

### Neutral underwater life (All 10 Missions)

- `[FILE]` `bio_fin_whale`, `bio_humpback_whale`, and `bio_blue_whale` (`original/biologic/`, `DetectedAs=Submarine`, `AutomateRoute=True`) are placed as `NeutralBiologic*` entries across all ten missions (3 in M1–M2, 4 in M3–M6, 6 in M7, 5 in M8–M9, 6 in M10) in verified deep water (`<= -20 m`) to create realistic passive-sonar clutter.

The data is drawn from `WeaponSystem` and referenced magazine sections in selected unit definitions, then the associated ammunition `.ini` files in the installed base game and Workshop packages. Source/provider index: `campaigns/pacific-shield/player_task_force_roster.ini`, `campaigns/pacific-shield/enemy_theater_roster.ini` and `../Unit-Inventory.csv`.

## Stores, loadouts and campaign settings

- [FILE] `MaxLoadoutYear=2005` is set in `campaign.ini`; the player roster includes older Japanese hulls and Australian hulls with variant dates through 2005.
- [FILE] Collins-class submarine loadout metadata dates `Default` to 1996 and its other named refits to 2008, 2014 and 2022. The roster exposes the hulls; the 2005 campaign cap is intended to keep those later loadouts out.
- [UNKNOWN] Whether this setting restricts the actual player loadout choices or carrier stores in the installed build; runtime period filtering has not been verified.
- [UNKNOWN] Whether carrier ammunition stores can be edited. Do not claim that purchase, `MaxLoadoutYear` or `PurchaseLoadouts=True` enforces period-correct stores.
- [FILE] Campaign roster explicit prices exist for Euromod units that lack confirmed `[TaskForce]` costs.
- [UNKNOWN] Effective Builder prices, loadout prices and repair/rearm costs.
- [FILE] Easy/Moderate/Difficult presets differ in starting points and repair modifiers.

## Campaign packages and compatibility

The current player roster and mission files directly reference units from the following Workshop packages. This is a content-based dependency list, not a confirmed minimum-load-order recipe; verify the packages and their transitive requirements in the installed game before redistributing setup instructions.

| Package | Workshop ID | Current campaign use |
|---|---:|---|
| [Euromod - Modern US Navy](https://steamcommunity.com/sharedfiles/filedetails/?id=3390330875) | `3390330875` | Player ships, submarines and SH-60B helicopters |
| [Euromod - Main Pack](https://steamcommunity.com/sharedfiles/filedetails/?id=3629144864) | `3629144864` | Declared prerequisite for Modern US Navy and shared systems |
| [US Naval Aviation](https://steamcommunity.com/sharedfiles/filedetails/?id=3737267013) | `3737267013` | Player F/A-18 and AH-1W aircraft; declared prerequisite for Modern US Navy |
| [Modern PLAN Systems / PLAN Pack](https://steamcommunity.com/sharedfiles/filedetails/?id=3775128499) | `3775128499` | PLAN ships |
| [Red Storm Arsenal](https://steamcommunity.com/sharedfiles/filedetails/?id=3413868677) | `3413868677` | KJ-100A reconnaissance aircraft used in Missions 1, 2, 4–6, 8, and 9 |
| [Modern PLAAF Systems / PLAAF Aircraft Pack](https://steamcommunity.com/sharedfiles/filedetails/?id=3812111085) | `3812111085` | J-10A entries in Missions 8–9 |
| [Admiral Kuznetsov / Soviet Carrier Package](https://steamcommunity.com/sharedfiles/filedetails/?id=3438479626) | `3438479626` | **Required for Mission 10:** `ru_cv_kuznetsov` (`Variant1`) and `wp_su-33` (`Squadron1`/`Squadron2`) |
| [Royal Australian Defence Forces](https://steamcommunity.com/sharedfiles/filedetails/?id=3455404959) | `3455404959` | Player Adelaide-class frigate, Tobruk amphibious ship and Fremantle patrol boat options |
| [Euromod - Modern Royal Australian Navy](https://steamcommunity.com/sharedfiles/filedetails/?id=3820759806) | `3820759806` | Player Collins-class submarine options |

**Mission 10 Workshop overlap caveat (`[FILE]`):** Workshop package **`3438479626` is required** to load Mission 10 (`ru_cv_kuznetsov` and `wp_su-33`). If Workshop package **`3790775879`** (*Operation Shchit Rodiny*) is also enabled in the local load order, it ships overriding `aircraft/wp_su-33.ini` and `aircraft/wp_ka-27.ini` files with divergent loadouts and an `unknown` date row in `Unit-Inventory.csv`. Mission 10 intentionally restricts `wp_su-33` loadouts to the safe intersection (`AirToAir`, `AirToAirLongRange`, `AntiShipHeavy`) and `Squadron1`/`Squadron2` so both load orders remain compatible; confirm in-game with `3790775879` on/off (`TC-R08`). Also watch `Player.log` during `TC-R01`/`TC-R02` for `3438479626`'s `ru_cv_kuznetsov.ini` quirk (`[Elevator2]`/`[TaxiPath9]` referencing non-existent `LaunchPoint9` when `NumberOfLaunchPoints=8`). Do not edit or redistribute Workshop assets.

Korean Crisis (`3596064869`) was part of the earlier four-mission/North Korea concept but its assets are not referenced by the current ten mission files or player roster. It is not a current campaign-specific requirement. No Workshop or user mod configuration has been changed as part of this documentation consolidation.

Earlier local audit notes recorded Sea Power 0.9.3 Build 261116 / Steam build `26712472` and approximate Workshop package versions. Treat these as dated observations, not current version or compatibility guarantees. The current local settings snapshot records 54 installed Workshop packages enabled; the user also confirmed the newly installed Japanese and Australian packages are activated. This confirms settings state only, not runtime asset resolution or compatibility. Provider attribution identifies Red Storm Arsenal (`3413868677`) as the source of `plaaf_kj100a`, which was omitted from the earlier dependency list. The game has not been used to verify the current ten-mission campaign.

Shared `systems\sensors.ini`, `systems\weapons.ini`, and some ammunition filenames were observed among packages; filename overlap alone does not establish a conflict or merge/override behavior. Recheck after Workshop or game updates. Do not edit or redistribute Workshop assets.

## Inventory and pricing evidence

`../Unit-Inventory.csv` is a screening index of 10,537 variant/squadron rows from direct unit files in base-game `vessels`, `aircraft`, and `land_units`, plus the 54 Workshop folders currently recorded as enabled in the local settings snapshot. It contains 6,977 vessel, 2,824 aircraft, and 736 land-unit rows: 5,370 base-game rows and 5,167 enabled-Workshop rows. Each row has a `load_order_status` of `base_game` or `enabled`. This is not a full scan of nested/legacy/testing folders or all published Workshop content, and it includes civilian and noncombat units. An indexed Workshop asset is not automatically part of the authored campaign roster.

- The inventory records IDs, variants/squadrons, provider, nation, stated service dates, candidate definition paths, explicit costs and loadout names. `[General]` dates are tracked separately; runtime inheritance is unverified.
- Its 2005 date screen classifies 4,137 rows as in range, 4,515 as outside, and 1,885 as unknown. A single stated year is treated as open-ended only for screening, not as historical proof.
- 483 rows have multiple candidate definition files. Selected roster and mission references were checked against provider/source entries; this is not a guarantee of effective runtime resolution.
- 18 rows across five unit IDs lack a matching definition in the direct scan: `raac_lynx_ah9`, `raac_lynx_ah9a`, `raac_merlin_hc3`, `raac_merlin_hc3i`, and `wp_ptg_tarantul3`. These are not used in the active roster or enemy order of battle.
The newly indexed enabled providers contribute the following direct variant/squadron rows:

| Package | Workshop ID | Vessels | Aircraft | Land units |
|---|---:|---:|---:|---:|
| [Flight Deck Ops](https://steamcommunity.com/sharedfiles/filedetails/?id=3373960386) | `3373960386` | 24 | 0 | 0 |
| [Royal Australian Defence Forces](https://steamcommunity.com/sharedfiles/filedetails/?id=3455404959) | `3455404959` | 274 | 77 | 42 |
| [Type 12 SSM-ER Coastal Missile Complex](https://steamcommunity.com/sharedfiles/filedetails/?id=3470643173) | `3470643173` | 0 | 0 | 1 |
| [Italian Navy mod](https://steamcommunity.com/sharedfiles/filedetails/?id=3505420313) | `3505420313` | 78 | 45 | 2 |
| [Euromod - Japan JMSDF Modern Navy](https://steamcommunity.com/sharedfiles/filedetails/?id=3695809489) | `3695809489` | 30 | 13 | 0 |
| [French Air Force](https://steamcommunity.com/sharedfiles/filedetails/?id=3758943352) | `3758943352` | 0 | 250 | 0 |
| [Euromod - Modern Royal Australian Navy](https://steamcommunity.com/sharedfiles/filedetails/?id=3820759806) | `3820759806` | 76 | 40 | 2 |

- A prior pricing survey found source files often lack `[TaskForce] TaskForceCost`; the roster therefore assigns explicit overrides to selected modded player units. Base-game units rely on the game's computed prices. The configured values are not verified Builder prices, and repair/rearm costs remain untested.

The authoritative authored roster and price overrides are in `campaigns/pacific-shield/player_task_force_roster.ini`; the exact active asset list is summarized in [Campaign Design](Campaign-Design.md). Do not use the older four-mission unit selections or prices from the retired audit.

## Engine evidence and runtime limits

| Feature | Authored/static evidence | Still unverified in-game |
|---|---|---|
| Persistent player force | Surface missions (1, 2, 4–6, 8–10) use `Generated` with `Taskforce1Vessel1` as anchor; optional submarine-only Missions 3 and 7 use `Generated` (`TaskForceModeMissionGenerationType=Generated`, `MinVessels=0`, `MaxVessels=0`, `MinSubmarines=1`, `MaxSubmarines=6`, `TaskForceModeDeploymentOptions=True`, `TaskForceModeEnableTaskForceBuilder=True`) with `TaskForceModePlaceholderUnit=True` on `Taskforce1Submarine1` so players can deploy any owned submarine(s) while surface ships never spawn. | Generated placement, player-selected composition, identity/loss carryover and save/reload remain `[UNKNOWN]` until verified in-game on a fresh save. |
| Player submarines | Campaign flags and roster entries offer submarines from Mission 2 onward. | Builder placement, generated identity, control, loadout and persistence. Submarine participation is an open blocker, not guaranteed. |
| Player air operations | Friendly airfield preparation is configured in each mission. Missions 2-10 define Air Tasking flights for one 2-ship Fighter/CAP flight (`Slot=1` on both entries, accepting `AirToAir/AirToAirLongRange/AirToAirIntercept`) and one MPA/ASW/ESM/AEW Recon aircraft (`Slot=1`, accepting `Recon/AEW/ASW/EW`); the player selects from available, unassigned campaign aircraft. Their mission-file starts are authored 15-55 nm forward/flank of the player fleet anchor with `RadarsActive=False`, matching the silent `Taskforce1Vessel1` anchor, though whether the game honors those coordinates and EMCON flags on assigned flights is [UNKNOWN]. Enemy aircraft are finite placed entries: one active KJ-100A starting on an inbound transit leg (95-260 nm) into a rear patrol loop (95-185 nm), plus staged attack waves enabled in timed groups of two or more where bomber waves include fighter cover. | Airbase preparation, launch/recovery, carrier assignment, tasking, authored Air Tasking placement/EMCON inheritance, sortie size, enemy AI coordination, fuel and rearm remain unverified in-game. |
| EMCON and sensor posture | `Taskforce1Vessel1`, `Taskforce1Aircraft1-3`, and all `Taskforce2Vessel*` / `Taskforce2Submarine*` entries start with `RadarsActive=False`; selected forward enemy surface pickets cycle surface-search radar intermittently via waypoint `/SetSensors,SurfaceSearch_On` and `/SetSensors,AirSearch_Off,SurfaceSearch_Off` commands, while `plaaf_kj100a` and radar-equipped coastal sites start with `RadarsActive=True`. | Whether dynamically generated player escorts/submarines inherit `RadarsActive=False` from `Taskforce1Vessel1` and how AI ships manage self-defense radar activation after losing external datalink tracks remain [UNKNOWN]. |
| Naval weapon ranges | Default weapon-system, magazine and ammunition references for every rostered player and fixed enemy naval unit are listed above; missile launch ranges, projectile travel ranges and torpedo run distances are distinguished. | Runtime loadout selection, detection/cueing, practical engagement range, accuracy, firing, reload and damage/effectiveness. |
| Coastal radar | Cross Slot is a configured surface-search radar with 80 km maximum range. | Runtime detection, contact quality, data sharing and cueing. |
| Coastal missile | `wp_asc_rubezh` proxy has `Plank_Shave` search radar (140 km) and `wp_ss-n-2c` (50 nm max launch, 10 nm IR seeker). | Runtime ESM detection, target acquisition, launch and effectiveness. |
| Air defence | Missions 4–7 and 9 use SA-2 as an HQ-2 proxy; Missions 4–6 and 9 host a China-variant `airfield_small_1` (`Variant3`, `CustomAirGroup=True`, `FlightDeckAIDisabled=True`) launching finite military `CivilianRoute` sorties (Mission 7 uses pre-positioned airborne `wp_tu-142m` because `Size=VeryLarge` exceeds small-airfield limits; Mission 10 replaces the PLAN airfield with *Admiral Kuznetsov*'s autonomous Flight Deck AI); Missions 2–7, 9 and 10 use SA-8 (`Pop_Group_Search`, 5.4 nm `wp_sa-8`) as a SHORAD point-defence proxy. | Faction override, ESM detection, radar/SAM acquisition and firing, airfield takeoff/recovery, terrain, and damage/destruction. |
| Mission 10 Kuznetsov Flight Deck AI | `[FILE]` `ru_cv_kuznetsov` (`Variant1`, Workshop `3438479626`) sets `CustomAirGroup=True`, omits `FlightDeckAIDisabled`, sets `ExcludeFromAIRadarRoutine=True`, carries 16 hangar `wp_su-33` (`Squadron1,10|Squadron2,6`) + 8 `wp_ka-27` (`Squadron1,8`), 4 mixed AA/`AntiShipHeavy`/ASW `FlightDeck_ReadyUpTasks`, and explicit `SovietAdvancedASM,6/6` + `AirTorpedo,80/80`; 2 pre-placed `wp_su-33` CAP (`>= 95 NM` standoff) bring total Su-33 to 18; `NumberOfCivilianRoutes=0`. | `[UNKNOWN]` Runtime deck launches/recoveries (`TC-R02`), `LaunchPoint9`/Elevator 2 `Player.log` cleanliness (`TC-R01`), `ExcludeFromAIRadarRoutine` holding on `Sky_Watch` (`TC-R04`), `BlockedByFlightDeck=True` interaction with SS-N-19 (`TC-R04`), CAP standoff & sunk-`HomeBase` RTB (`TC-R03`/`TC-R06`), and `3790775879` overlap (`TC-R08`). |
| Player CAP Air Tasking | Both CAP aircraft in Missions 2, 4–6, and 8–10 bind to `TaskForceModeAirTaskingSlot=1` (matching `pacific-strike-task-force` convention; note the Dec 2026 Linear Campaign guide recommends `Slot=1`/`Slot=2` for multi-aircraft flights). | [UNKNOWN] Confirm in-game that both CAP fighters spawn under `Slot=1` (or switch to `Slot=1`/`Slot=2` if only one spawns). |
| Objectives and defeat | Mission INIs require every hostile surface ship and every hostile submarine (Missions 2–10); escort/arrival and task-force-loss conditions apply where authored. | Trigger behavior, player attribution, debriefs, retries and reward/progression persistence. |
| Map overlays and zones | Both campaign and briefing maps show the operating area, `Zone_Deployment` (`AllowedUnitTypes=Vessel,Submarine,Helicopter,Aircraft,Land`), the forward tactical `28–32 nm` `Zone_SubmarineDeployment` (`Sub Patrol Box`, `24×24 nm` in Missions 3 and 7), essential objective markers, one broad estimated enemy surface-activity oval, and hostile `UnitIcon` markers for submarines (`?`) and ASW helicopters (`ASW Helo (?)`) in Missions 2–10; briefing maps add point-only friendly airbase/facility references (tactical sensor/weapon range rings are omitted). | Rendering, placement UI restrictions and whether any graphic corresponds to an engine-enforced zone. Graphics are not gameplay logic. |
| Balance/economy | Easy, Moderate and Difficult point, cap, airwing and repair settings plus fixed mission rewards are configured. | Effective Builder pricing, stores, repairs/rearm, affordability, balance and campaign completion. |

Static inspection cannot establish runtime behavior. The current static validator passes with no errors across both the 0.05-degree low-resolution raster and the 0.5-NM high-resolution `.lz4` terrain tiles; remaining warnings identify inventory/evidence gaps. Runtime behavior is not established; see [Tasks.md](Tasks.md).
