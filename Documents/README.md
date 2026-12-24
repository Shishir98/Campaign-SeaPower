# Pacific Shield documentation

These are the current project documents for the ten-mission Pacific Shield campaign.

| Document | Use |
|---|---|
| [Campaign-Design.md](Campaign-Design.md) | Current campaign timeline, mission sheets, authored enemy forces, coastal-defense placements, map/terrain assumptions and known design limits |
| [Tasks.md](Tasks.md) | One current implementation, validation and play-test checklist |
| [Campaign-Reference.md](Campaign-Reference.md) | 2005 asset/weapon evidence, roster and mod dependencies, inventory caveats, engine capabilities and unverified behavior |
| [sea_power_2005_campaign_source_of_truth.md](sea_power_2005_campaign_source_of_truth.md) | Historical background and citations used to inform the scenario; not a record of what is currently implemented |
| [Campaign-Reference-2025.md](Campaign-Reference-2025.md) | 2025 conversion desk inventory: confirmed unit IDs, missing IDs, and the PC verification checklist |
| [Sandbox-Test-Guide.md](Sandbox-Test-Guide.md) | How to load the Phase 2 `missions/test_*.ini` files and record results |

`../Unit-Inventory.csv` is the screening inventory referenced by the design and asset documents. The mission INIs and campaign configuration under `../campaigns/pacific-shield/` are authoritative for the current 2005 executable content; documents describe intent and evidence, not runtime proof. The 2025 conversion work on `feature/2025-conversion` adds desk references and sandbox missions under `../missions/`; it does not yet replace the 2005 campaign files.

The former four-mission China/North Korea concept and its separate plans, checklists, audit, enemy-force sheet and coastal-defense sheet have been consolidated or retired. The current scenario is China-focused, includes an alternate-history Soviet-aligned surface group from Mission 3, and has no North Korean force.

Use a fresh save for future acceptance play-tests. Save/reload persistence, current mod order, mission behavior and the full campaign have not been verified in-game.
