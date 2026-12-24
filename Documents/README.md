# Pacific Shield documentation

These are the current project documents for the 2025 Pacific Shield campaign on `feature/2025-conversion`. The 2005 files remain as historical records; `main` still holds the playable 2005 campaign.

| Document | Use |
|---|---|
| [Campaign-Design.md](Campaign-Design.md) | 2025 mission sheets, unlocks, forces and start bands |
| [Tasks.md](Tasks.md) | 2025 implementation checklist and PC verification list |
| [Campaign-Reference.md](Campaign-Reference.md) | Historical 2005 asset evidence; the 2025 desk check is Campaign-Reference-2025.md |
| [sea_power_2025_campaign_source_of_truth.md](sea_power_2025_campaign_source_of_truth.md) | 2025 premise, mission arc, Northern Fleet timeline and approximations |
| [sea_power_2005_campaign_source_of_truth.md](sea_power_2005_campaign_source_of_truth.md) | Historical 2005 background; not the current branch scenario |
| [Campaign-Reference-2025.md](Campaign-Reference-2025.md) | 2025 conversion desk inventory: confirmed unit IDs, missing IDs, and the PC verification checklist |
| [Sandbox-Test-Guide.md](Sandbox-Test-Guide.md) | How to load the Phase 2 `missions/test_*.ini` files and record results |

`../Unit-Inventory.csv` is the screening inventory referenced by the design and asset documents. The mission INIs and campaign configuration under `../campaigns/pacific-shield/` are authoritative for the 2025 executable content on this branch. Do not re-run `../tools/generate_2025_campaign.py`; it is frozen and would delete the hand-edited missions. Sandbox tests remain under `../missions/`. Documents describe intent and evidence, not runtime proof.

The current branch scenario is a 2025 Taiwan crisis. The player remains the US-led coalition. Kuznetsov appears as labelled alternate history.

Use a fresh save for future acceptance play-tests. Save/reload persistence, current mod order, mission behavior and the full campaign have not been verified in-game.

## Required Workshop mods

Sea Power does not enforce a local `_info.ini` dependency key. These IDs are required for Pacific Shield 2025. The validator fails if a required folder is missing from `...\workshop\content\1286220\<id>\`. F-22 Raptor `3418252667` is required. Missions 5, 6, and 9 use `usaf_f-22_s5`. Enable that Workshop item in Mod Manager before playing.

| Mod | Workshop ID |
|---|---|
| Euromod Main Pack | `3629144864` |
| Euromod Modern US Navy | `3390330875` |
| US Naval Aviation | `3737267013` |
| Red Storm Arsenal | `3413868677` |
| PLAN Pack | `3775128499` |
| PLAAF Aircraft Pack | `3812111085` |
| PLA Land Unit Pack | `3733719765` |
| Russian Navy 21 | `3597650470` |
| Russian Submarines | `3468260539` |
| Euromod JMSDF | `3695809489` |
| Euromod Modern RAN | `3820759806` |
| Type 12 SSM-ER | `3470643173` |
| Modern Russian Carriers & Aircraft | `3838296454` |
| Kuznetsov | `3438479626` |
| Sukhoi Su-27 | `3434072450` |
| MIG-29A & F-16A | `3416372890` |
| F-22 Raptor | `3418252667` |

Not required this pass: USAF Tanker Pack `3726962737`, F-35C Alt Loadouts `3607989779`, Keel, Anchor Chain, Combat Cost Tracker, Flight Deck Ops, Dynamic Campaigns, and extra Cold War navy packs.

## Load-order hazards

Put Euromod Main Pack high in the load order. Current hazards on this PC:

- Red Storm Arsenal currently sits above US Naval Aviation, so RSA `usn_e-2d` wins. RSA loadout is `AEW`. Campaign missions and Air Tasking use `LoadoutVariant=AEW` to match that winning file.
- Operation Shchit Rodiny `3790775879` can override Su-33. Keep it below the Kuznetsov / Su-33 packs if the Kuznetsov air wing must stay on `wp_su-33`.
- The campaign folder is below most unit mods. That is harmless until a Nimitz override is shipped; then the campaign must sit above Euromod Modern US Navy.
- F-22 Raptor `3418252667` is downloaded but not yet in the current Sea Power load order. Enable it in Mod Manager before Missions 5, 6, or 9.

Play areas in Sea Power 0.9 are auto-generated from units and waypoints, up to 5,000 nm per side. There is no proven mission INI play-area key. Mission 6 places a DF-26 about 1,742 nm from Guam, inside that auto-area limit. Confirm the auto area in the Mission Editor before the first campaign run.
