# Pacific Shield 2025 source of truth

This document replaces [sea_power_2005_campaign_source_of_truth.md](sea_power_2005_campaign_source_of_truth.md) on `feature/2025-conversion`. The 2005 file remains in the tree as historical record of the previous campaign. `main` still holds the playable 2005 campaign.

Labels: `[DOCUMENTED]` plan or external source; `[FILE]` repository or inventory; `[UNKNOWN]` not verified in game.

## Premise

- `[DOCUMENTED]` Player side is the US-led coalition, Taskforce1, as in 2005.
- `[DOCUMENTED]` Window is 10 November to 20 December 2025, after Fujian's 5 November 2025 commissioning.
- `[DOCUMENTED]` Taiwan is the objective: PRC blockade and invasion, coalition intervenes.
- `[DOCUMENTED]` Real 2025 weapon ranges. Start bands: FirstContact 180-250 nm, SecondEchelon 250-350 nm, Rear 350-500 nm.
- `[DOCUMENTED]` Russia fields the Pacific Fleet plus a Northern Fleet group. Kuznetsov is kept as alternate history and must be labelled a what-if.
- `[DOCUMENTED]` Taiwanese forces are allied AI proxies and purchasable proxies.
- `[UNKNOWN]` ASBM and hypersonic behaviour against moving ships is the Phase 2 sandbox gate. Sandbox results are not in yet.

## Mission arc

| # | Mission | Date | Centre | Unlock |
|---|---|---|---|---|
| 1 | Spratly Shadow | 10 Nov 2025 | 9.8N 114.5E | Start |
| 2 | Bashi Gate | 15 Nov 2025 | 20.5N 121.0E | After 1 |
| 3 | Blockade Line | 20 Nov 2025 | 23.8N 123.0E | After 2 |
| 4 | Quiet Waters (optional, submarines) | 24 Nov 2025 | 22.8N 119.6E | After 3 |
| 5 | Kadena Under Fire | 28 Nov 2025 | 26.4N 127.8E | After 3 |
| 6 | Second Island Chain | 3 Dec 2025 | 13.5N 144.8E | After 3 |
| 7 | Northern Fleet Arrives | 8 Dec 2025 | 16.0N 117.0E | After 6 |
| 8 | Sea of Japan Sortie (optional) | 11 Dec 2025 | 40.5N 136.0E | After 7 |
| 9 | Philippine Sea Carrier Battle | 15 Dec 2025 | 22.0N 130.0E | After 7 |
| 10 | Strait of Decision | 20 Dec 2025 | 24.3N 120.0E | After 9 |

Same CostlyVictory rule as the 2005 campaign.

## Northern Fleet timeline

- Early October 2025: Kuznetsov group leaves Severomorsk under an exercise cover story.
- Route: Norwegian Sea, Mediterranean, Suez, Red Sea, Indian Ocean, Malacca, South China Sea. About 11,000-12,000 nm, about five weeks at 14 knots.
- About 5 December 2025: group passes Malacca.
- Mission 3: briefings begin tracking the transit.
- Mission 5: campaign map can show the transit marker. The transit itself is never simulated.
- Mission 7: group starts 300-450 nm west of Luzon.
- Mission 10: survivors join the finale.

Force: Kuznetsov with Su-33 / MiG-29KR / Ka-27M, one or two Gorshkov frigates, one Udaloy, one Yasen, plus an Improved Kilo in theatre.

## Approximations

- No indexed Shandong model: Mission 9 uses `plan_cv_liaoning`.
- No Type 071/075/076: invasion lift uses civilian ro-ro with `Nation=China`.
- No modern Taiwan navy mod: Kidd, OHP MLU, F-16A, Patriot and Harpoon proxies.
- F-22 is `usaf_f-22_s5` from Workshop `3418252667`. The 2026 `usaf_f-22_s6` airframe is outside the campaign window.
- F-35A is `raaf_f-35a` with `Nation=US` where authored.
- F-35B on Nimitz needs the AircraftSupported override.
- Bastion was not in the inventory; Mission 8 uses `wp_bal` only.
- J-20 is not indexed; J-16 and J-35 stand in.

## Evidence files

- Unit desk check: [Campaign-Reference-2025.md](Campaign-Reference-2025.md)
- Sandbox guide: [Sandbox-Test-Guide.md](Sandbox-Test-Guide.md)
- Running PC list: [Tasks.md](Tasks.md)
