# Pacific Shield documentation

These are the current project documents for the ten-mission Pacific Shield campaign.

| Document | Use |
|---|---|
| [Campaign-Design.md](Campaign-Design.md) | Current campaign timeline, mission sheets, authored enemy forces, coastal-defense placements, map/terrain assumptions and known design limits |
| [Tasks.md](Tasks.md) | One current implementation, validation and play-test checklist |
| [Campaign-Reference.md](Campaign-Reference.md) | 2005 asset/weapon evidence, roster and mod dependencies, inventory caveats, engine capabilities and unverified behavior |
| [sea_power_2005_campaign_source_of_truth.md](sea_power_2005_campaign_source_of_truth.md) | Historical background and citations used to inform the scenario; not a record of what is currently implemented |
| [Mission10-Soviet-CVBG-Plan.md](Mission10-Soviet-CVBG-Plan.md) | Design and test plan for the Mission 10 Kuznetsov CVBG finale (carrier + 2 Slava + Udaloy + Sovremenny) with autonomous Flight Deck AI; implemented and static-validated, pending fresh-save runtime playtests (`TC-R01`–`TC-R08`) |

`../Unit-Inventory.csv` is the screening inventory referenced by the design and asset documents. The mission INIs and campaign configuration under `../campaigns/pacific-shield/` are authoritative for executable content; documents describe intent and evidence, not runtime proof.

**Mission 10 Workshop requirement:** Mission 10 (`10. Pacific Shield`) **requires Steam Workshop package [`3438479626`](https://steamcommunity.com/sharedfiles/filedetails/?id=3438479626)** for `ru_cv_kuznetsov` (`Variant1`) and `wp_su-33`. If Workshop package `3790775879` (*Operation Shchit Rodiny*) is also enabled, it can override `wp_su-33`/`wp_ka-27` definitions; Mission 10 restricts Su-33 loadouts to the safe intersection (`AirToAir`, `AirToAirLongRange`, `AntiShipHeavy`) to remain compatible across both load orders. See [Campaign-Reference.md](Campaign-Reference.md) for the full dependency list.

The former four-mission China/North Korea concept and its separate plans, checklists, audit, enemy-force sheet and coastal-defense sheet have been consolidated or retired. The current scenario is China-focused, includes an alternate-history Soviet-aligned surface group from Mission 3, and has no North Korean force.

Use a fresh save for future acceptance play-tests. Save/reload persistence, current mod order, mission behavior and the full campaign have not been verified in-game.
