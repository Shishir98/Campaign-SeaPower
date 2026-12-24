# Pacific Shield 2025 sandbox test guide

Phase 2 gate. These missions are standalone scenarios, not campaign missions. They are deleted before the 2025 campaign is merged to `main`.

Nothing in this guide has been run in-game on this desk pass. Fill the results table on your PC.

## Before you load anything

1. Enable the recommended 2025 mods from [Campaign-Reference-2025.md](Campaign-Reference-2025.md). Put this campaign mod above Euromod Modern US Navy.
2. Copy or install this repository so the game can see `missions/test_*.ini`. Typical path: `StreamingAssets\<this-mod>\missions\`. If the Scenarios list does not show them, copy the `test_*.ini` files to `StreamingAssets\user\missions\`.
3. Load from **Scenarios**, not from the Mission Editor. The editor recompiles on launch and can drop manual INI keys.
4. For `test_df26_guam.ini` and `test_playarea_2500nm.ini`, open the mission in the Mission Editor first, set the play area so it contains the DF-26 TEL, save, then launch from Scenarios. Exact play-area INI keys were not in the 2005 files and are `[TODO-PC]`.
5. For `test_f35b_nimitz.ini`, first run **without** the override and record whether F-35B appears. Then fill [overrides/usn_cvn_nimitz_2025.ini.template](../overrides/usn_cvn_nimitz_2025.ini.template) from the installed Euromod file and run again.
6. For `test_f22_radar.ini`, open Workshop `3418252667` and replace every `usaf_f-22a` string if that is not the real unit ID. The ID is not in the current inventory.
7. For `test_roc_allied_side.ini`, if Taskforce3 is hostile or neutral, set Taskforce1-Taskforce3 as allies in the 0.9 relationship matrix, save, and relaunch from Scenarios.
8. Terrain clearance of the authored land coordinates is `[TODO-PC]`. If a TEL or airbase is in the sea or on a slope, move it in the editor and note the new coordinate.

Do not open and re-save a test in the Mission Editor after you have started recording results unless the step above requires a play-area or relationship save.

## How to load each mission

| File | Load | What to observe | Pass / fail notes |
|---|---|---|---|
| `missions/test_df21d_moving_cvbg.ini` | Scenarios | DF-21D launch, track of a moving CVBG, intercept by SM-6/CIWS | First critical gate |
| `missions/test_df26_guam.ini` | Editor play-area save, then Scenarios | DF-26 launch at Guam range, flight time, moving-ship track | Needs large play area |
| `missions/test_yj21_055_h6k.ini` | Scenarios | Whether 055 or H-6K fires a hypersonic AShM; hit/miss at ~400 nm | If no YJ-21, record fallback weapon |
| `missions/test_zircon_vs_sm6.ini` | Scenarios | Gorshkov missile type, Zircon kinematics, SM-6 intercept | RN21 notes kinematics WIP |
| `missions/test_salvo_300nm.ini` | Scenarios | Detection and launch at 300+ nm; E-2D cueing | Start-band evidence |
| `missions/test_emcon_detection.ini` | Scenarios | Who detects whom with surface radars off | EMCON / ISR evidence |
| `missions/test_playarea_2500nm.ini` | Editor play-area save, then Scenarios | Load time, VRAM, FPS, missing units | Guam mission feasibility |
| `missions/test_roc_allied_side.ini` | Scenarios; set alliances if needed | RoC flags, IFF, whether Taskforce3 fights PLAN | 0.9 sides syntax |
| `missions/test_taiwan_proxies.ini` | Scenarios | ROCS names, RoC nation override, F-16A launch/recovery from Hualien stand-in | Builder purchase is a separate check |
| `missions/test_f35b_nimitz.ini` | Scenarios, twice: stock Nimitz, then override | F-35B on Nimitz deck, launch, recover; Wasp as control | Override must stay one key |
| `missions/test_f22_radar.ini` | Confirm F-22 ID, then Scenarios | F-22 appears at Kadena, radar paints the J-16 | 0.9.0 missing-radar reports |
| `missions/test_f35a_reflag.ini` | Scenarios | `raaf_f-35a` with Nation=US shows as USAF | Builder flag may still be Australian |
| `missions/test_roro_amphib.ini` | Scenarios | Civilian ro-ro accepts Nation=China and can be treated as lift | Type 071/075 have no mod |

## Extra PC checks that are not a single mission

- Task Force Builder: temporarily add Kidd, OHP MLU, Hai Shih, F-16A, F-35B, F-22, and `raaf_f-35a` to a scratch roster. Record price, flag, and whether purchased F-16A / F-35A / F-22 need a player airbase. Do **not** commit that scratch roster onto the 2005 campaign files.
- Purchased F-35B ending up on the Nimitz in Task Force Mode: only after the AircraftSupported override works.
- Tanker support Kadena-to-strait: KC-46 / KC-135 IDs are not in the current CSV. Record the tanker unit ID after enabling `3726962737`.
- Weapon files: YJ-21, SM-6, LRASM, Zircon, DF-21D, DF-26B ammunition IDs and ranges.

## Results table

Copy this table into your notes or `Documents/Tasks.md` after the runs.

| Test | Date | Game / mod versions | Result (pass / fail / blocked) | What happened | Fallback if failed |
|---|---|---|---|---|---|
| DF-21D vs moving CVBG | | | | | Scripted salvo from a far TEL |
| DF-26 vs Guam | | | | | Scripted salvo; shrink play area if needed |
| YJ-21 from 055 / H-6K | | | | | Use YJ-12 / YJ-18 only |
| Zircon vs SM-6 | | | | | Use Oniks / Kalibr |
| 300+ nm salvo | | | | | Close start bands |
| EMCON detection | | | | | Give selected pickets radar cycles |
| 2,500 nm play area | | | | | Split Guam or lower play area |
| RoC allied side | | | | | Keep Taiwan ships on Taskforce1 with name overrides |
| Taiwan proxies / F-16A | | | | | Keep US flags; names only |
| F-35B on Nimitz | | | | | Embark F-35B only on Wasp / Tripoli |
| F-22 radar | | | | | Use F-15C / F-35A until radar works |
| F-35A reflag | | | | | Keep Australian flag in the roster |
| Ro-ro amphibious lift | | | | | Use freighters or a single escort group |
| Builder prices / flags | | | | | Explicit roster `|cost` overrides |
| Weapon ID audit | | | | | Update Campaign-Reference-2025.md |

## After testing

Record findings in this table and in [Campaign-Reference-2025.md](Campaign-Reference-2025.md). Start-band and fallback decisions belong to later phases. Do not merge these sandbox files to `main`.
