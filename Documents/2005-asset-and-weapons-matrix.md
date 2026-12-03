# Pacific Shield 2005 Asset and Weapons Matrix

This is an evidence-led compatibility draft. `[DOCUMENTED]` means supported by an external historical source or repository source; `[FILE]` means the local game or Workshop definition was inspected; `[RUNTIME]` means observed in Sea Power; `[UNKNOWN]` means not yet verified.

## Evidence and selection rules

- [FILE] The campaign inventory is `Unit-Inventory.csv`; variant dates are screening evidence, not a complete historical validation.
- [UNKNOWN] Effective load order and runtime asset resolution require a game launch.
- [FILE] Selected coastal sensor, weapon, ammunition and gun definitions have been inspected; their runtime behavior remains [UNKNOWN]. Other sensors, weapons, ammunition contents and aircraft loadouts still require per-unit or runtime verification.
- [UNKNOWN] No selected asset below has runtime confirmation.
- Static date warnings are explicit: selected coastal radar/launcher/AAA variants have no inventory service dates, so their 2005 suitability is qualified in `mainland-coastal-defence-assets.md`; generic fishing-boat variants and the friendly airfield unit also have no inventory dates. Type 054 mod metadata starts in 2005, while independent commissioning dates place both selected hulls in service before their authored mission dates.
- [DOCUMENTED] The 2005 source of truth is retained in `sea_power_2005_campaign_source_of_truth.md`.

## Selected coalition player assets

| Category | Exact unit ID / provider | 2005 status | Sensors / weapons / loadouts | Evidence |
|---|---|---|---|---|
| Carrier | `usn_cv_kitty_hawk` / base game, Variant1 | The variant is stated 1983-2009. Kitty Hawk was forward-deployed to Yokosuka in 2005. | [UNKNOWN] Carrier stores, aircraft assignment and ammunition. | [DOCUMENTED] KITTY HAWK service history; [FILE] variant and base provider. |
| Cruiser | `usn_cg_bunker_hill_vls_2004` / Euromod Modern US Navy, Variants1-3 | Variant file states 2004-2014. | [FILE] Named loadouts not fully audited. [UNKNOWN] actual missiles and stores. | [FILE] variant/provider; [UNKNOWN] 2005 tactical fit. |
| Destroyer | `usn_ddg_burke_f1_052_early` / Euromod Modern US Navy, Variants2-4 | Mod variants state 1991/1993/1994-open. | [UNKNOWN] exact sensor and weapon fits; roster price 190. | [FILE] variant/provider; campaign price override. |
| Destroyer | `usn_ddg_burke_f1_054_early` / Euromod Modern US Navy, Variants4/8/12 | Mod variant dates cover 2005. | [UNKNOWN] exact fit. Roster price 195. | [FILE] variant/provider. |
| Destroyer | `usn_ddg_burke_f2_072_early` / Euromod Modern US Navy, Variants1/3/5 | Mod variant dates cover 2005. | [UNKNOWN] exact fit. Roster price 210. | [FILE] variant/provider. |
| Destroyer | `usn_dd_spruance_vls_lamps-3` / Euromod Modern US Navy, Variants1/3/5 | Mod dates require per-variant check. | [UNKNOWN] exact weapons and LAMPS fit. Roster price 165. | [FILE] screening only. |
| Frigate | `usn_ffg_ohp_longhull_sh60b` / Euromod Modern US Navy, Variants1/4/8 | Variant dates cover 2005. | [UNKNOWN] actual weapons and SH-60B fit. Roster price 140. | [FILE] variant/provider. |
| Amphibious | `usn_lha_tarawa_y2k`, Variant3 / `usn_lhd_wasp_early`, Variant7 | Mod variants require commissioning/configuration verification. | [UNKNOWN] embarked aircraft and stores. Roster prices 380/400. | [FILE] screening only. |
| SSN | `usn_ssn_los_angeles_flt2_90`, Variants1/3 | Dates cover 2005. | [UNKNOWN] torpedo/cruise-missile loadout. Roster price 210. | [FILE] |
| SSN | `usn_ssn_los_angeles_flt3_90`, Variants9/12 | Dates cover 2005. | [UNKNOWN] exact fit. Roster price 215. | [FILE] |
| SSN | `usn_ssn_virginia_block1`, Variant1 | Entered service in 2004. | [UNKNOWN] weapons and stores. Roster price 260. | [DOCUMENTED] service-era basis; [FILE] provider. |
| JMSDF | `jmsdf_ddg_tachikaze_84`, `jmsdf_ddh_haruna`, `jmsdf_dd_hatsuyuki` | Base-game variants require per-variant 2005 check. | [UNKNOWN] weapon and sensor fit. | [FILE] |
| JMSDF submarine | `jmsdf_ss_yushio`, Variants8-10 | Per-variant 2005 fit must be checked. | [UNKNOWN] torpedo loadout. | [FILE] |
| RAN frigate | `ran_ffg_adelaide_shorthull`, Variants2/3 | Only this RAN hull class screened to 2005; [UNKNOWN] exact refit/configuration. | [UNKNOWN] weapons, sensors and Seahawk fit. | [FILE] and [ASSESSMENT]. |
| Helicopter | `usn_sh-60b_late`, Squadron1/4/8 / `usmc_ah-1w_late`, Squadron1 | Mod asset dates require per-squadron verification. | [UNKNOWN] weapons and quantity. Roster prices 25/22. | [FILE] |
| Aircraft | `usn_fa-18c(n)`, `usn_fa-18f`, `usn_fa-18e`, Squadrons1-2 | F/A-18E is a 1999 entry; F/A-18C(N)/F and exact 2005 fits remain [UNKNOWN]. | [UNKNOWN] loadout variants, stores and squadron size. Roster prices 40/48/50. | [FILE] + [ASSESSMENT]. |
| Aircraft | `usn_p-3c`, `usn_s-3a`, `usn_e-2c`, `usn_ea-6b` | File end dates do not reflect every real-world front-line retirement. | [UNKNOWN] exact in-game stores and 2005 availability. | [ASSESSMENT]; service facts from historical knowledge. |

## Selected Chinese and land assets

| Category | Exact unit ID / provider | 2005 status | Weapons / effect | Evidence |
|---|---|---|---|---|
| Frigate | `plan_type_053h3_p1` / PLAN, Variants1-4 | Local variant files state 1999 start dates and identify hulls 521-524. Later variants 5/6 carry 2005 start dates and are not used. | [UNKNOWN] exact missile, gun and sensor fit. | [FILE] local variant metadata; not independent hull-history proof. |
| Frigate | `plan_ff_jianghu2` / base game, Variants1/2 | Local variant metadata states 1982/1983 starts. | [UNKNOWN] exact missile, gun and sensor fit. | [FILE] local variant metadata. |
| Frigate | `plan_type_054_p1` / PLAN, Variant1 = hull 525 Ma'anshan; Variant2 = hull 526 Wenzhou | Commissioned 18 Feb 2005 and 26 Sep 2005 respectively; both are used only after those dates. | [UNKNOWN] exact 2005 fit; no assumption of post-2005 weapons. | [FILE] hull number mapping; [DOCUMENTED] [SeaForces Type 054 class record](https://seaforces.org/marint/China-Navy-PLAN/Frigates/Type-054-Jiangkai-I-class.htm). |
| Destroyer candidate, excluded | `plan_type_052c` / PLAN, Variant5 = hull 170 Lanzhou; Variant6 = hull 171 Haikou | Local mod metadata labels both 2005+. SeaForces dates hull 170 to 18 Oct 2005 and hull 171 to 26 Dec 2005; another source gives hull 170 as commissioned in 2004. Neither variant is used because the dates conflict and hull 171 postdates the campaign. | [UNKNOWN] effective fit; avoid treating mod year labels as proof of operational availability. | [FILE] local variant mapping; [DOCUMENTED] [SeaForces Type 052C record](https://seaforces.org/marint/China-Navy-PLAN/Destroyers/Type-052C-Luyang-II-class-DDG.htm), [GlobalMil account](https://www.globalmil.com/military/navy/china/destroyers/2016/0403/327.html). |
| Destroyer candidate, excluded | `plan_956em_2005` / PLAN, Variant1 includes hull 138 Taizhou | Taizhou was commissioned 15 Feb 2006, after all campaign missions. | [UNKNOWN] weapons and sensors. | [FILE] local variant mapping; [DOCUMENTED] [SeaForces Project 956EM record](https://seaforces.org/marint/China-Navy-PLAN/Destroyers/Hangzhou-class-DDG.htm). |
| SSN | `plan_ssn_han` / base game, Variants1/3 | Variant1 states 1974-2013 and Variant3 1984-2023. | [UNKNOWN] loadout and combat behavior. | [FILE] local variant metadata. |
| Fighter | `pla_j-7c` / base game, Squadron1 | Local inventory identifies Squadron1 as China and states a 1989 start; other national squadrons are excluded. | [UNKNOWN] exact stores and 2005 fit. | [FILE] local inventory. |
| Friendly land asset | `airfield_small_1`, Variant1 / base game | Used only as the protected Kadena airbase entity in Mission 8. | [UNKNOWN] airbase launch, preparation, recovery and damage-trigger behavior. | [FILE] mission and inventory; [UNKNOWN] runtime. |
| Coastal radar | `wp_cross_slot`, Variant1 / base game | Notional Chinese sites in Missions 1-7, 9 and 10; no exact historical battery coordinates are claimed. | [FILE] `Cross_Slot` is a surface-search radar with 80 km configured range and data link. [UNKNOWN] actual detection, cueing, and target sharing. | [FILE] definition and Chinese variant; [ASSESSMENT] plausible 2005 use; see `mainland-coastal-defence-assets.md`. |
| Coastal missile | `pla_hy-2_launcher`, Variant1 / base game | Notional launchers in Missions 3, 4, 6, 7, 9 and 10; the system predates 2005. | [FILE] four `plan_hy-2` rounds per platform; ammunition FOC 1985, 50 nm maximum launch range, 15 nm active seeker. [UNKNOWN] detection, cueing, target acquisition, launch, effective range, reload. | [DOCUMENTED] legacy HY-series capability; [FILE] config; no exact site is claimed. |
| SAM proxy | `wp_sam_site_sa-2`, Variant1 / base game, Missions 4, 6, 7, 9 and 10 `Nation=China` override | Soviet SA-2 definition used only as a stand-in for China's legacy HQ-2 layer. | [FILE] P-18 search and Fan Song E fire-control sensors with `wp_sa-2` ammunition. [UNKNOWN] faction override, acquisition, firing and terrain. Not an exact HQ-2 asset. | [DOCUMENTED] HQ-2 was in China's 2005 air-defence picture; [FILE] proxy definition. |
| Point defence | `pla_aaa_type65`, Variant1 / base game | Notional local units in Missions 2-4, 6, 7, 9 and 10; exact 2005 availability/site unknown. | [FILE] two 37 mm guns, 1,200 rounds, configured 3,500 m ammunition range. [UNKNOWN] target acquisition and engagement. | [FILE] Chinese variant and definition; [ASSESSMENT] legacy local point-defence representation only. |
| Air candidates, excluded | `pla_f-5`, `pla_j-7c` non-Chinese squadrons, `pla_z-8` | Not used in the active Chinese-only enemy order of battle. | Not applicable. | [FILE] local nationality/variant screening; no active mission reference. |
| Excluded coastal missile | `pla_yj-62_tel`, Workshop `3733719765` | Excluded: ammunition file gives IOC 2010 / FOC 2015. HY-3 is also excluded because inspected game text says it was not adopted. | Not used. | [FILE] post-2005 date or unsupported adoption. |
| Unselected SAMs | FM-90, S-300PMU-1 / `wp_sam_site_sa-10`, later HQ-series | No exact Chinese in-game variant and 2005 fit were established for a suitable short-range SAM. `wp_sam_site_sa-10` uses `wp_sa-n-6`, so it is not treated as an exact S-300PMU-1 representation. | Not used. | [UNKNOWN] local fit or exact correspondence; no blanket coverage is implied. |

## Stores, loadouts and campaign settings

- [FILE] `MaxLoadoutYear=2005` is set in `campaign.ini`.
- [UNKNOWN] Whether this setting restricts actual player ship/carrier stores in the installed build.
- [UNKNOWN] Whether carrier ammunition stores can be edited. Do not claim that purchase, `MaxLoadoutYear` or `PurchaseLoadouts=True` enforces period-correct stores.
- [FILE] Campaign roster explicit prices exist for Euromod units that lack confirmed `[TaskForce]` costs.
- [UNKNOWN] Effective Builder prices, loadout prices and repair/rearm costs.
- [FILE] Easy/Moderate/Difficult presets differ in starting points and repair modifiers.

## Dependencies

The existing dependency set remains six packs: Euromod Modern US Navy `3390330875`, Euromod Main Pack `3629144864`, US Naval Aviation `3737267013`, PLAN `3775128499`, PLAAF `3812111085`, Korean Crisis `3596064869`. [FILE] all are active in the user's settings. [UNKNOWN] effective load order, conflict behavior and runtime package versions.

No dependency setting has been changed. The authored ten-mission arc references neither Korean Crisis nor PLAAF assets; the existing installation may have those packs enabled, but they are not required by the current mission files. Confirm the campaign still loads after any user-approved dependency cleanup.
