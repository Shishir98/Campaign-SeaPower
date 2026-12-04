# Pacific Shield: Enemy Ships, Aircraft, and Loadouts by Mission

## Scope and reading the entries

This document records the hostile vessels, submarines, and aircraft authored in each mission file, including the explicit variant and aircraft loadout references. It covers Taskforce 2 assets; neutral merchant traffic and friendly/player units are excluded. Land based radar, missile, SAM, and AAA units are outside this air and naval inventory.

`VariantReference` identifies the hull/airframe variant in the installed unit definition. The enemy theater roster lists the variants available to the campaign but does not replace the mission's explicit variant choice. `LoadoutVariant` is reported exactly as authored for aircraft. The campaign `MaxLoadoutYear=2005` is configured, but runtime enforcement is unverified. Ship weapon stores are not individually specified in the mission files; do not infer a precise missile or ammunition count from a hull variant alone.

Enemy aircraft are staged in finite groups. The mission file sets most aircraft to `Disabled=True` initially and timed triggers enable the waves. This describes authored setup, not verified runtime launch, recovery, or AI behavior. Each mission has one KJ-100A reconnaissance aircraft. J-7C and H-6D counts change across missions; J-10As enter in Mission 8 and increase in the final two missions.

## Mission-by-mission order of battle

| Mission | Hostile ships and submarines | Hostile aircraft and authored loadouts |
|---|---|---|
| **1. Shipping Contact** | 3 Type 053H3 frigates (`plan_type_053h3_p1`): Variant1 ×1, Variant2 ×2; 1 Type 052B destroyer/air-defense escort (`plan_type_052b_2004`): Variant1. | 4 J-7C fighters (`pla_j-7c`, Squadron1): Strike ×2; AirToAir ×2. 1 KJ-100A AEW/recon aircraft (`plaaf_kj100a`, Squadron1): Recon. **Total: 5.** |
| **2. Taiwan Strait Lifeline** | 2 Jianghu II frigates (`plan_ff_jianghu2`): Variant1 ×1, Variant2 ×1; 3 Type 053H3 frigates: Variant2 ×1, Variant3 ×2; 1 Type 052B escort: Variant1. | 6 J-7C fighters: Strike ×2; AirToAir ×4. 1 KJ-100A: Recon. **Total: 7.** |
| **3. Quiet Water** | 2 Jianghu II frigates: Variant1 ×1, Variant2 ×1; 3 Type 053H3 frigates: Variant2 ×1, Variant3 ×2; 1 Type 054 frigate (`plan_type_054_p1`): Variant1; 1 Han-class submarine (`plan_ssn_han`): Variant1; Soviet-aligned 1 Udaloy-class destroyer (`wp_bpk_udaloy`): Variant2 and 1 Sovremenny-class destroyer (`wp_em_sovremenny`): Variant6; 1 Type 052B escort: Variant1. | 4 J-7C: Strike ×2; AirToAir ×2. 2 H-6D bombers (`pla_h-6d`, Squadron1): AntiShip ×2. 1 KJ-100A: Recon. **Total: 7.** |
| **4. Northern Coastal Screen** | 2 Type 053H3 frigates: Variant2; 2 Jianghu II frigates: Variant1; 1 Type 054 frigate: Variant1; Soviet-aligned 1 Udaloy-class destroyer: Variant2 and 1 Sovremenny-class destroyer: Variant6; 1 Type 052B escort: Variant1. | 6 J-7C: Strike ×2; AirToAir ×4. 2 H-6D: AntiShip ×2. 1 KJ-100A: Recon. **Total: 9.** |
| **5. Sensor Shadow** | 3 Type 053H3 frigates: Variant1 ×2, Variant3 ×1; Soviet-aligned 1 Udaloy-class destroyer: Variant2 and 1 Sovremenny-class destroyer: Variant6; 1 Type 052B escort: Variant1. | 4 J-7C: Strike ×2; AirToAir ×2. No H-6D bombers. 1 KJ-100A: Recon. **Total: 5.** |
| **6. Coastal Spear** | 2 Type 053H3 frigates: Variant1; 1 Type 054 frigate: Variant2; 1 Jianghu II frigate: Variant1; Soviet-aligned 1 Udaloy-class destroyer: Variant2 and 1 Sovremenny-class destroyer: Variant6; 1 Type 052B escort: Variant1. | 4 J-7C: Strike ×2; AirToAir ×2. 2 H-6D: AntiShip ×2. 1 KJ-100A: Recon. **Total: 7.** |
| **7. Northern Intercept** | 2 Type 053H3 frigates: Variant1 and Variant2; 2 Jianghu II frigates: Variant1; Soviet-aligned 1 Udaloy-class destroyer: Variant2 and 1 Sovremenny-class destroyer: Variant6; 1 Type 052B escort: Variant1. | 6 J-7C: Strike ×2; AirToAir ×4. 2 H-6D: AntiShip ×2. 1 KJ-100A: Recon. **Total: 9.** |
| **8. Airfield Watch** | 1 Type 053H3 frigate: Variant1; 1 Jianghu II frigate: Variant1; 2 Type 054 frigates: Variant2; Soviet-aligned 1 Udaloy-class destroyer: Variant2, 1 Sovremenny-class destroyer: Variant6, and 1 Slava-class cruiser (`wp_rkr_slava`): Variant1; 1 Type 052B escort: Variant1. | 4 J-7C: Strike ×2; AirToAir ×2. 2 H-6D: AntiShip ×2. 2 J-10A fighters (`plaaf_j-10a`, Squadron1): AirToAir ×2. 1 KJ-100A: Recon. **Total: 9.** |
| **9. Strait Pressure** | 3 Type 053H3 frigates: Variant2 ×1, Variant3 ×2; 1 Type 054 frigate: Variant2; 1 Han-class submarine: Variant1; Soviet-aligned 1 Udaloy-class destroyer: Variant2, 1 Sovremenny-class destroyer: Variant6, and 1 Slava-class cruiser: Variant1; 1 Type 052B escort: Variant1. | 6 J-7C: Strike ×2; AirToAir ×4. 2 H-6D: AntiShip ×2. 2 J-10A: AirToAir ×2. 1 KJ-100A: Recon. **Total: 11.** |
| **10. Pacific Shield** | 6 Type 053H3 frigates: Variant1 ×1, Variant2 ×1, Variant3 ×3, Variant4 ×1; 2 Type 054 frigates: Variant1 and Variant2; 1 Han-class submarine: Variant3; Soviet-aligned 1 Udaloy-class destroyer: Variant2, 1 Sovremenny-class destroyer: Variant6, and 1 Slava-class cruiser: Variant1; 1 Type 052B escort: Variant1. | 8 J-7C: Strike ×2; AirToAir ×6. 4 H-6D: AntiShip ×4. 4 J-10A: AirToAirIntercept ×2; Strike ×2. 1 KJ-100A: Recon. **Total: 17.** |

## Loadout detail and limitations

- **J-7C:** The mission files vary J-7C group size by mission and use `Strike` on two aircraft, with the remaining J-7Cs assigned `AirToAir`. The asset inventory also lists other available loadout names, but those are not selected here. Exact stores assigned to these labels are not reproduced in the mission file and require inspection of the installed aircraft definition to enumerate reliably.
- **H-6D:** Two H-6Ds appear in Missions 3–4 and 6–9; Mission 5 has none, and Mission 10 has four. All are explicitly assigned `AntiShip`.
- **KJ-100A:** One Squadron1 aircraft in every mission, explicitly assigned `Recon`.
- **J-10A:** Two Squadron1 aircraft in Missions 8–9 use `AirToAir`; Mission 10 has two `AirToAirIntercept` and two `Strike`.
- **Surface combatants and submarines:** Mission sections assign `VariantReference` but no per-ship `LoadoutVariant`. This document therefore reports the hull variants and does not claim exact onboard weapon stores. The design/matrix documents mark several weapon fits as unverified.
- **Counts are authored unit entries.** Squadron references identify the aircraft asset/squadron; exact crewed aircraft quantity behavior and runtime activation remain subject to the game’s handling of each mission entry.

## Source files

- Mission setups: `campaigns/pacific-shield/missions/*.ini`
- Variant roster: `campaigns/pacific-shield/enemy_theater_roster.ini`
- Asset and weapon evidence: `Documents/2005-asset-and-weapons-matrix.md`, `Documents/Mod-Unit-Audit.md`, and `Unit-Inventory.csv`
- Campaign loadout-year setting: `campaigns/pacific-shield/campaign.ini`
