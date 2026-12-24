# Pacific Shield 2025 unit reference

Desk cross-check of the 24 Dec 2026 conversion plan against the committed `Unit-Inventory.csv`. This file does **not** replace [Campaign-Reference.md](Campaign-Reference.md); that document remains the 2005 evidence record. `main` stays the 2005 campaign. This branch will replace the 2005 campaign in later phases.

Evidence labels: `[DOCUMENTED]` external or plan source; `[FILE]` inventory CSV row; `[RUNTIME]` observed in Sea Power; `[UNKNOWN]` not verified; `[TODO-PC]` must be checked on the Windows PC that has the game install.

## What this desk pass could and could not do

- `[FILE]` `Unit-Inventory.csv` has the original 10,537 variant/squadron rows plus three Workshop `3418252667` F-22 Squadron1 rows. Its `date_screen` column is still a **2005** screen (`2005 in stated range` / `2005 outside stated range` / `unknown`). Almost every 2025 hull is therefore marked "outside" that 2005 screen even when the variant is in service in 2025.
- `[FILE]` The CSV records unit IDs, providers, nations, stated service dates, loadout **names**, and explicit Task Force costs. It does **not** record ammunition IDs, `AircraftSupported` lists, radar fit, or weapon ranges.
- `[UNKNOWN]` This environment has no Sea Power install and no Workshop folders, so unit `.ini` files were not opened.
- The repository has **no** inventory-generation script. The CSV was produced on the author's Windows PC. After the 2025 mod set is installed, regenerate the CSV there, then re-run `python tools/check_2025_inventory.py`.

## How to regenerate Unit-Inventory.csv on your PC

There is no generator in this repo. Use the same Windows process that produced the current CSV, with these 2025 changes:

1. Enable the recommended mods in the plan (load order: Euromod Main Pack above other ammunition mods; PLA Land Unit Pack above other PLA mods). Also enable F-22 Raptor (`3418252667`), USAF Tanker Pack (`3726962737`) if you want tankers, and F-35C Alt Loadouts (`3607989779`) if you want LRASM on F-35C.
2. Point the generator at the game `StreamingAssets\original` folders and each enabled Workshop folder `...\workshop\content\1286220\<id>\`.
3. Keep the current columns: `category,variant_provider,unit_id,reference,nation,service_date,general_service_date,date_source,date_screen,unit_definition_sources,unit_type,explicit_taskforce_cost,available_loadouts,loadout_dates,variant_file,load_order_status`.
4. Change the date screen from **2005** to **2025**: a variant is in range when its start year is missing or `<= 2025` and its end year is missing or `>= 2025`. Keep unknown dates as `unknown`.
5. Replace `Unit-Inventory.csv`, then run:

```bash
python tools/check_2025_inventory.py --year 2025
```

6. Open the unit files listed in the PC checklist below. Record ammunition IDs and ranges in this document after that inspection.

`tools/check_2025_inventory.py` only reads the CSV. It cannot see Workshop files.

## Recommended mods versus the current inventory

| Mod | Workshop ID | In current CSV? | Notes |
|---|---|---|---|
| Euromod - Main Pack | `3629144864` | Absent | Weapons/sensors library. Absence of unit rows is expected. `[TODO-PC]` confirm it is installed; SM-6 / Standard / NSM / Tomahawk live here. |
| Euromod - Modern US Navy | `3390330875` | Present | Nimitz 2025, Ford, Burke late/SEWIP/Flt III, Tico 2024, LCS, Wasp, Virginia Blk 3/4. |
| US Naval Aviation | `3737267013` | Present | F/A-18E/F Blk III, F-35C, F-35B, EA-18G, E-2D, P-8A, MH-60R, MV-22B. |
| [RSA] Red Storm Arsenal | `3413868677` | Present | Fujian, Liaoning, 093A/B, Varyag, Udaloy, Gorshkov RSA, Improved Kilo, Bal, Patriot, airbases. |
| Modern PLAN Systems | `3775128499` | Present | Preferred PLAN surface IDs: `plan_type_055_*`, `plan_type_052d_p3/_p4`, `plan_type_054a_p5`, `plan_type_054b_p1`, `plan_type_056a`. |
| Modern PLAAF Systems | `3812111085` | Present | J-16, J-10C, J-11B, H-6K/J/N. |
| PLA Land Unit Pack | `3733719765` | Present | DF-21D, DF-26B, YJ-12/62, HQ-9B/C, HQ-16A/B, CJ-10. |
| Russian Navy 21 | `3597650470` | Present | `rfn_ffg_22350_1-4` / `_5-8`, 20380/20385. |
| Russian Submarines | `3468260539` | Present | Yasen, Yasen-M. |
| Euromod - Japan JMSDF | `3695809489` | Present | Maya, Atago, Mogami, Asahi. Kongo / Akizuki / Izumo / Hyuga / Soryu / Taigei IDs from the plan were **not** found. |
| Euromod - Modern RAN | `3820759806` | Present | Hobart, Anzac, Canberra, `raaf_f-35a`. |
| Type 12 SSM-ER | `3470643173` | Present | Inventory ID is `jp_12ssmht`, not a "Type 12" filename. |
| F-35C Alt Loadouts | `3607989779` | Absent | Optional LRASM gap-filler. F-35C inventory loadouts currently have no LRASM name. |
| Modern Russian Air & Naval Pack | `3838296454` | Present | `wp_mig-29kr`, `wp_su-33m`, `wp_ka_27m`, `wp_mig-31k`. Also contains alt-history ships (`wp_cv_orel_m`, `wp_su-57`) that the plan says to skip. |
| F-22 Raptor | `3418252667` | Appended | `usaf_f-22` (2005, APG-77), `usaf_f-22_s5` (2017, APG-77v4), `usaf_f-22_s6` (2026). 2025 pick is `usaf_f-22_s5`. Folder is downloaded; enable it in Mod Manager. |
| USAF Tanker Pack | `3726962737` | Absent | No KC-46 / KC-135 ID in the CSV. |
| Kuznetsov + Su-33 | `3438479626` | Present | `ru_cv_kuznetsov` dated `1991\|2025`; `wp_su-33`. |
| MiG-29A & F-16A pack | `3416372890` | Present | `usaf_f-16a` squadrons are Osea / US / Ustio, not RoC. |

Duplicate-class rule from the plan: Modern PLAN Systems for PLAN surface combatants; Red Storm Arsenal for Fujian, 093A/B, J-15T where MPS is not used, Russian surface ships and RSA land sites.

## Required Workshop IDs

These IDs are required. The validator fails if `...\workshop\content\1286220\<id>\` is missing. Sea Power does not enforce a local `_info.ini` `ModDependencies` key; Steam required items still have to be set on the Workshop page.

Required and present as Workshop folders on this PC: `3629144864`, `3390330875`, `3737267013`, `3413868677`, `3775128499`, `3812111085`, `3733719765`, `3597650470`, `3468260539`, `3695809489`, `3820759806`, `3470643173`, `3838296454`, `3438479626`, `3434072450`, `3416372890`, `3418252667`.

F-22 lock: roster, Missions 5/6/9, and `missions/test_f22_radar.ini` use `usaf_f-22_s5`. `usaf_f-22_s6` starts in 2026 and is not used. Enable `3418252667` in Mod Manager; the current `usersettings.ini` load order does not list it.

Not required this pass: USAF Tanker Pack `3726962737`, F-35C Alt Loadouts `3607989779`, Keel, Combat Cost Tracker, Flight Deck Ops, Dynamic Campaigns, extra Cold War navy packs.

Load-order hazards:

- RSA currently sits above US Naval Aviation, so RSA `usn_e-2d` (`AvailableLoadouts=AEW`) wins over US Naval Aviation (`Recon`). Missions request `LoadoutVariant=AEW`.
- Operation Shchit Rodiny `3790775879` can override Su-33.
- Campaign folder is below most unit mods until a Nimitz override is shipped.

`[FILE]` Installed Nimitz `usn_cvn_nimitz_2025.ini` has `#AircraftSupported=...` commented out. The override stub stays unshipped until an in-game F-35B embark test.

## PLAN

| Role | Plan ID | Inventory result | Provider | Dates in CSV | 2025 pick |
|---|---|---|---|---|---|
| Carrier | `plan_cv_fujian_rsa` | Confirmed, Variant1 | `3413868677` | 2025 | Use this RSA Fujian. |
| Carrier | `plan_cv_type_003` | Confirmed, Variant1 | `3775128499` | 2025 | Duplicate Fujian/Type 003. Prefer one provider. |
| Shandong | `plan_cv_liaoning` | Confirmed, Variants1-3 | `3413868677` | 2012 | No Shandong ID. Liaoning is the stand-in. |
| Shandong | `plan_cv_shandong` | **Not found** | | | Use Liaoning unless a later mod adds Shandong. |
| Destroyer | `plan_type_055_2020` | Confirmed, Variants1-8 | `3775128499` | 2020-2023, some end 2024 | Prefer 2020 hulls still open, or 2026 file. |
| Destroyer | `plan_type_055_2026` | Confirmed, Variants1-8 | `3775128499` | 2024 | In service by 2025. `[TODO-PC]` YJ-21 on this variant. |
| Destroyer | `plan_type_055` | **Not found** | | | Use `plan_type_055_2020` or `_2026`. RSA also has `plan_ddg_type_055_rsa`. |
| Destroyer | `plan_type_052d_p3` | Confirmed | `3775128499` | 2020-2022 | |
| Destroyer | `plan_type_052d_p4` | Confirmed, Variants1-11 | `3775128499` | 2025 or 2026 | Use 2025 variants (1-7, 11). |
| Destroyer | `plan_type_052c` | Confirmed | `3775128499` | 2005-2015 | |
| Frigate | `plan_type_054a_p5` | Confirmed | `3775128499` | 2022-2023 | |
| Frigate | `plan_type_054b_p1` | Confirmed, Variants1-2 | `3775128499` | 2025 | Preferred 054B. |
| Frigate | `plan_ffg_type_054b` | Confirmed, Variant1 | `3413868677` | 2025 | RSA duplicate. |
| Corvette | `plan_type_056a` | Confirmed, 50 variants | `3775128499` | 2014 | |
| SSN | `plan_ssn_type_093a_rsa` | Confirmed | `3413868677` | 2015 | |
| SSN | `plan_ssn_type_093b_rsa` | Confirmed | `3413868677` | 2025 | |
| SSK | `plan_ss_type_039b` | Confirmed | `3775128499` | 2011-2018 | |
| SSK | `wp_ss_improved_kilo` | Confirmed | `3413868677` | 2014 | Nation=Soviet in CSV. |
| Fighter | `plaaf_j-16` | Confirmed, Squadron1 | `3812111085` | 2015 | Loadouts include AntiShipHeavy / AntiShipLongRange. |
| Fighter | `plaaf_j-10c` | Confirmed | `3812111085` | unknown | |
| Fighter | `plaaf_j-11b` | Confirmed | `3812111085` | unknown | |
| Carrier fighter | `plan_j-35` | Confirmed, Squadron1 | `3775128499` | 2024 | |
| Carrier fighter | `plan_j-15t` | Confirmed, Squadron1 | `3775128499` | 2021 | |
| Carrier EW | `plan_j-15dt` | Confirmed, Squadron1 | `3775128499` | 2021 | |
| Bomber | `plaaf_h-6k_late` | Confirmed | `3812111085` | 2017 | Plan's `plaaf_h-6k` is not a filename. Early H-6K also exists. |
| Bomber | `plaaf_h-6j` / `plaaf_h-6n` | Confirmed | `3812111085` | 2018 / 2020 | H-6N has AntiShipHeavy. |
| AEW / MPA | `plaaf_kj-500`, `plan_kj-600`, `plan_y-9fq` | Confirmed | `3775128499` | 2015 / 2024 / 2021 | |
| Helo | `plan_z-20f`, `plan_z-9d` | Confirmed | `3775128499` | 2024 / 2008 | |
| Land | `pla_df-21d_tel`, `pla_df-26b_tel` | Confirmed, Variant1 | `3733719765` | unknown | DF-26B loadouts: AntiShip, Strike, NukeStrike. |
| Land | `pla_yj-12_tel`, `pla_yj-62_tel` | Confirmed | `3733719765` | unknown | RSA also has `china_yj12_launcher`. |
| Land | `pla_hq-9b_tel`, `pla_hq-9c_tel` | Confirmed | `3733719765` | unknown | |
| Land | `pla_hq-16_tel` | **Not found** | | | Use `pla_hq-16a_tel` / `pla_hq-16b_tel`. |
| Land | `pla_cj-10_tel` | Confirmed | `3733719765` | unknown | Kadena mission land-attack launcher. |
| Airbase | `china_small_airbase` | Confirmed, Variants1-5 | `3413868677` | unknown | `china_large_airbase` also exists. |

## Russian Navy and Northern Fleet

| Role | Plan ID | Inventory result | Provider | Dates | Notes |
|---|---|---|---|---|---|
| Cruiser | `wp_rkr_varyag_12` | Confirmed | `3413868677` | 2012 | Nation=Soviet in CSV. |
| Cruiser | `wp_rkr_slava_16` | Confirmed | `3413868677` | 2016 | |
| Destroyer | `wp_bpk_udaloy3` | Confirmed | `3413868677` | 2020 | Shaposhnikov stand-in. |
| Destroyer | `wp_bpk_udaloy_98` | Confirmed | `3413868677` | 1998 | |
| Frigate | `rfn_ffg_22350_1` .. `_4` | **Not found as separate IDs** | | | Use `rfn_ffg_22350_1-4` (4 variants) from `3597650470`. Dates unknown. |
| Frigate | `rfn_ffg_22350_5-8` | Confirmed | `3597650470` | unknown | |
| Frigate | `wp_skr_admiral_gorshkov_rsa` | Confirmed | `3413868677` | 2018 | RSA duplicate. Prefer one Gorshkov provider. |
| Corvette | `rfn_cvt_20380_*` | Confirmed as `rfn_cvt_20380_3-6`, `_531`, `_550`, `_7-12` | `3597650470` | unknown | |
| Corvette | `rfn_cvt_20385` | Confirmed | `3597650470` | unknown | Loadouts include AntiShipHeavy. |
| SSGN | `wp_ssgn_yasen_m` / `wp_ssgn_yasen` | Confirmed | `3468260539` | 2021 / 2014 | |
| Air | `wp_su-30sm`, `wp_su-35s` | Confirmed | `3434072450` | 2012 | Not the RSA pack. |
| Air | `wp_mig-31k`, `wp_mig-29kr`, `wp_ka_27m`, `wp_su-33m` | Confirmed | `3838296454` | 2018 / 2016 / 2016 / 2022 | |
| Air | `wp_su-33` | Confirmed | `3438479626` and `3790775879` | 1998 / unknown | Two providers. |
| Coastal | `wp_bal` | Confirmed | `3413868677` | unknown | |
| Coastal | `wp_bastion` | **Not found** | | | Search the installed RSA / RN21 land_units folder. |
| Carrier | `ru_cv_kuznetsov` | Confirmed, Variants1-2 | `3438479626` | 1991-2025 | Alternate-history 2025 centrepiece, as decided. |
| Bomber stand-in | `wp_tu-22m2` | Confirmed | base game | 1976 | Tu-22M3 still not indexed. |

## US Navy, Japan, Australia, Taiwan proxies

| Role | Plan ID | Inventory result | Provider | Dates | Notes |
|---|---|---|---|---|---|
| Carrier | `usn_cvn_nimitz_2025` | Confirmed, Variants1-10 | `3390330875` | 2025, some end 2027/2030 | No TaskForceCost in CSV. `[TODO-PC]` AircraftSupported. |
| Carrier | `usn_cvn_ford` | Confirmed, Variant1 | `3390330875` | 2017 | |
| Cruiser | `usn_cg_bunker_hill_vls_2024` | Confirmed | `3390330875` | 2024, ends 2026/2028 | |
| Destroyer | `usn_ddg_burke_f2a_091_sewip` | Confirmed, Variants1-3 | `3390330875` | 2024 / 2025 / 2026 | Use Variant2 for Nov 2025. |
| Destroyer | `usn_ddg_burke_f1_052_late` | Confirmed | `3390330875` | 2020 | |
| Destroyer | `usn_ddg_burke_f3_125` | Confirmed, 25 variants | `3390330875` | 2023-2037 | Only Variant1 is dated 2023; later variants start 2026+. Use Variant1 in 2025. |
| LCS | `usn_lcs_freedom_suw_late` | Confirmed | `3390330875` | 2019-2026 | Skip 2026 variants. |
| Amphib | `usn_lha_tripoli` | Confirmed | `3413868677` | 2016 | Loadouts Default, NoHarriers. |
| Amphib | `usn_lhd_wasp` | Confirmed | `3390330875` | 2015 | `[TODO-PC]` F-35B on AircraftSupported. |
| SSN | `usn_ssn_virginia_block3` / `_block4` | Confirmed | `3390330875` | 2014-2020 / 2020-2027 | |
| Air wing | `usn_fa-18e_blk3`, `usn_fa-18f_blk3`, `usn_f-35c`, `usmc_f-35b`, `usn_ea-18g`, `usn_e-2d`, `usn_p-8a`, `usn_mh-60r` | Confirmed | `3737267013` (E-2D also RSA) | various | F-35C inventory loadouts have AntiShip / AntiShipHeavy, not LRASM. F-35B has `AntiShip_LRASM_ER_Developmental`. |
| F-35A stand-in | `raaf_f-35a` | Confirmed, Squadrons1-3 | `3820759806` | 2020-2022 | Nation=Australia. No LRASM loadout name. |
| F-22 | `usaf_f-22_s5` | Confirmed, Squadron1 | `3418252667` | 2017 | Loadouts `AirToAir`, `StrikePrecision`. No `TaskForceCost`; roster `|60`. Radar `AN/APG-77v4`. Runtime radar still unverified. |
| Japan | `jmsdf_ddg_maya`, `jmsdf_ddg_atago`, `jmsdf_ffg_mogami`, `jmsdf_dd_asahi` | Confirmed | `3695809489` | 2007-2021, Mogami unknown | |
| Japan | Kongo, Akizuki, Izumo, Hyuga, Soryu, Taigei | **Not found** | | | Mod page listed them; this CSV snapshot does not. |
| Japan coastal | Type 12 | Confirmed as `jp_12ssmht` Variant1 | `3470643173` | unknown | |
| Australia | `ran_ddg_hobart`, `ran_ffh_anzac`, `ran_lhd_canberra` | Confirmed | `3820759806` | 2011-2020 | |
| Taiwan DDG | `usn_ddg_kidd` | Confirmed, Variants1-4 | base game | 1981-1999 | Dates end before 2025. Needs a 2025 proxy allow-list. Nation=US. |
| Taiwan FFG | `usn_ffg_oliver_hazard_perry` | Confirmed | base game | ends 1994-2003 | Same date issue. |
| Taiwan FFG | `usn_ffg_oliver_hazard_perry_mlu` | Confirmed | `3390330875` | 2020 | Better 2025 date; still Nation=US. |
| Taiwan SSK | `rocn_ss_hai_shih` | Confirmed | base game | 1973, 2005 in range | Nation=RoC. Weak stand-in. |
| Taiwan fighter | `usaf_f-16a` | Confirmed | `3416372890` | unknown | No RoC squadron. |
| Taiwan SAM | `usa_mim_104f_mse_tel` | Confirmed | `3413868677` | unknown | |
| Taiwan coastal | `usa_harpoon_launcher_RGM84D` | Confirmed | `3413868677` | unknown | |
| Airbase | `usa_airbase` | Confirmed, Variants1-2 | `3413868677` | unknown | Also `usa_airbase_6thGEN`. |
| Airbase | `nato_small_airbase` | Confirmed | base game | unknown | |
| Ro-ro lift | `civ_ms_roro_a` / `_ferry` | Confirmed | base game | 1972 | Nations Norway/US/UK/Soviet/Sweden. Nation=China override is `[TODO-PC]`. |
| Other RoC aircraft | `tw_m2k-5di`, `tw_m2k-5ei`, `usaf_f-5e` | Confirmed Nation=RoC | mixed | | Better Taiwan air proxies than F-16A if you want a native RoC flag. |

## Weapons the CSV cannot confirm

The inventory stores loadout **names**, not ammunition IDs. None of `YJ-21`, `YJ-18`, `Zircon`, `SM-6`, `NSM`, `DF-21`, or `DF-26` appear as loadout-name strings.

| Weapon | Plan status | Desk finding | PC check |
|---|---|---|---|
| YJ-18 | Needs mod-file check | 052D/055 loadouts include `AntiShip` / `AntiShipHeavy`. | Open 055/052D magazines. |
| YJ-21 | Unverified; may not be modelled | No YJ-21 string. 055 `_2026` and H-6K/N `AntiShipHeavy` are the candidates. | Open those loadouts and ammo files. |
| DF-21D / DF-26B | Engine behaviour unknown | TEL unit IDs exist. DF-26B has an AntiShip loadout. | Fire at a moving CVBG in `missions/test_df21d_moving_cvbg.ini` and `test_df26_guam.ini`. |
| Kalibr / Oniks / Zircon | RN21 notes kinematics WIP | Gorshkov / 20385 `AntiShipHeavy` is the candidate. No Zircon string. | Open `rfn_ffg_22350_1-4` magazines. |
| SM-6 | Euromod Standard family | No SM-6 string. Burke F3 / Tico 2024 files were not opened. | Open Euromod Main + Burke magazines. |
| LRASM | Optional F-35C alt-loadout mod | F-35C base loadouts have no LRASM. F-35B has a developmental LRASM-ER loadout name. Alt-loadout mod is not in the CSV. | Enable `3607989779` and re-inventory if LRASM on F-35C is required. |
| NSM | Euromod | LCS has an AntiShip loadout. | Confirm NSM ammo ID. |

## IDs not found

Exact plan strings missing from the CSV:

- `plan_cv_shandong`
- `plan_type_055`, `plan_type_052d`, `plan_type_054a`, `plan_type_054b` (short names; dated filenames exist)
- `plan_ssn_type_093a`, `plan_ssn_type_093b` (use `_rsa` suffixes)
- `plaaf_h-6k`, `plan_y-9`, `pla_hq-16_tel`
- `rfn_ffg_22350_1` .. `_4`, `rfn_cvt_20380` (use the combined filenames)
- `wp_bastion`
- Any KC-46 / KC-135 ID
- JMSDF Kongo, Akizuki, Izumo, Hyuga, Soryu, Taigei
- `usn_mv-22b` (USMC `usmc_mv-22b` exists)

## F-35B on Nimitz

`[FILE]` Installed `3390330875\vessels\usn_cvn_nimitz_2025.ini` has `#AircraftSupported=usn_f-35c,usn_fa-18e,usn_fa-18f,usn_ea-18g,usn_e-2d,usn_mh-60r` commented out.

Do not ship the override until `missions/test_f35b_nimitz.ini` shows that F-35B is ignored. If an override is later required, keep it to a one-key selective file. Do not copy the Euromod vessel file into this repo.

Template: [overrides/usn_cvn_nimitz_2025.ini.template](../overrides/usn_cvn_nimitz_2025.ini.template).

Wasp / Tripoli F-35B support is also `[TODO-PC]`. `usn_lha_tripoli` loadout `NoHarriers` suggests a STOVL deck, but that is not proof.

## PC verification checklist

Do these on the Windows PC. Tick them in [Sandbox-Test-Guide.md](Sandbox-Test-Guide.md).

1. Install / enable every recommended mod, including F-22 (`3418252667`). Confirm Euromod Main Pack is present even though it has no CSV rows.
2. Regenerate `Unit-Inventory.csv` with a **2025** date screen. Re-run `python tools/check_2025_inventory.py --year 2025`.
3. Open `3390330875\vessels\usn_cvn_nimitz_2025.ini` and record `AircraftSupported`. Repeat for `usn_lhd_wasp` and `usn_lha_tripoli`.
4. F-22 files: `usaf_f-22_s5` / Squadron1 / 2017 / `AirToAir,StrikePrecision` / radar `AN/APG-77v4` (file MaxRange 295.5). Ammo files: AIM-120D-3 89.2 nm, AIM-9X Blk2 12 nm, GBU-39 44.8 nm. Squadron files declare `NumberOfSquadrons=7` but only `[Default]` and `[Squadron1]`. Radar tracking after 0.9.0 is still `[TODO-PC]`.
5. Open magazines / loadouts for YJ-21, YJ-18, SM-6, LRASM, NSM, Zircon, DF-21D, DF-26B. Record ammo IDs and `MaxLaunchRange`.
6. Search RSA / RN21 `land_units` for Bastion. Record the ID or confirm it is absent.
7. Confirm JMSDF Kongo / Izumo / Soryu IDs if you still want them; they are not in the current CSV.
8. Confirm the 0.9 auto-generated play area, especially Mission 6. No mission INI play-area key was found in the game DLL or official campaigns.
9. Confirm 0.9.0 allied-side / relationship-matrix behaviour for a RoC Taskforce3. Missions 3 and 10 now declare `[Sides]` / `[Relations]`.
10. Confirm Task Force Builder prices for Nimitz 2025, F-35B, F-22, `raaf_f-35a`, Kidd, OHP, F-16A. Current CSV has empty `explicit_taskforce_cost` for the 2025 US hulls.
11. Ask Euromod's author before publishing any Nimitz override.
12. Run every `missions/test_*.ini` from the Scenarios menu and fill the results table.

## Duplicate providers to resolve in Phase 5

- Fujian: `plan_cv_fujian_rsa` vs `plan_cv_type_003`
- 055 / 052D / 054A / 054B: MPS filenames vs RSA `plan_ddg_type_055_rsa`, `plan_ddg_type_052D_rsa`, `plan_ffg_type_054a_rsa`, `plan_ffg_type_054b`
- Gorshkov: `rfn_ffg_22350_1-4` vs `wp_skr_admiral_gorshkov_rsa`
- Su-33: Kuznetsov pack vs `3790775879`
- E-2D: US Naval Aviation vs RSA
- YJ-12 TEL: `pla_yj-12_tel` vs `china_yj12_launcher`
