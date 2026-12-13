# Mission 10 Soviet Kuznetsov CVBG Plan

**Status:** Implemented and static-validated (`python validate_pacific_shield.py` = `0 errors`; `python -m unittest discover -s tests -v` = `43 tests OK`, covering `TC-S01`–`TC-S12`). Fresh-save runtime playtests `TC-R01`–`TC-R08` remain `[UNKNOWN]` until observed in Sea Power.  
**Date authored:** 12 Dec 2026 (Asia/Calcutta) — **Revised** after PSTF/Workshop/validator audit, then **decision-locked** from design review (same day).  
**Skills used:** `sea-power-mission-author`, `sea-power-mission-ini`, `sea-power-unit-auditor`, `sea-power-terrain-placement`, `sea-power-briefing-polish`, `sea-power-playtest-triage`, `sea-power-linear-campaign` (+ all three reference files).

Evidence labels follow `Documents/Campaign-Reference.md`: `[FILE]` = inspected local game/Workshop file; `[DOCUMENTED]` = repository/guide source; `[RUNTIME]` = observed in Sea Power; `[UNKNOWN]` = unverified until playtest.

### Locked design decisions (authoritative)

| # | Decision |
|---|---|
| D1 | Option B finale: free-steaming Soviet Kuznetsov CVBG; no PLAN surface screen. |
| D2 | `ru_cv_kuznetsov` `Variant1`; escorts = 2× Slava + Udaloy + Sovremenny. |
| D3 | Flight Deck AI **active from `t=0`** (do **not** copy PSTF disabled-deck / 30-min enable). **No** `CivilianRoute` fallback — commit to AI deck ops. |
| D4 | **Su-33 total = 18:** **2 flying at start** + **16 in hangar**. Pre-placed CAP counts against the 18 (not additive). Ready-up / follow-on launches are a **mix of anti-air and anti-ship**. |
| D5 | Player is expected to buy a carrier + air wing across the campaign if they want parity; **do not** nerf Red to carry a no-carrier player. Detection and missile exchange after EMCON breaks is intended gameplay. |
| D6 | Forward pickets **do** cycle surface-search radar (campaign standard). That is not an authoring bug. |
| D7 | Kuznetsov: **`ExcludeFromAIRadarRoutine=True`** (locked; PSTF Kiev idiom). |
| D8 | Player Air Tasking + Kadena prep stay **same as other Pacific Shield surface missions** (`ReadySlots=2`, `InProgressSlots=2`, CAP+Recon only). Player who owns a carrier launches from it. |
| D9 | Validator + unit-test rewrite for M10 is a **required** deliverable with the INI (not optional cleanup). |
| D10 | Document Workshop `3438479626` as required; note `3790775879` Su-33 overlap. Update `Campaign-Design.md` so M10 is the KJ-100A / Type 052B exception. |
| D11 | CAP standoff: PSTF does **not** use a programmatic CAP-vs-deployment clearance check (authored placement only). Pacific Shield still adds a light M10 CAP standoff check (`>= 95 NM`) because Su-33 `N001VE_Early` has datalink surface search — keep CAP from giving free `t=0` tracks. |

---

## 1. Goal

Rewrite Mission 10 (`10. Pacific Shield`) so the climax is a free-steaming **Soviet carrier battle group** with active flight-deck operations from `t=0`, not a PLAN-heavy multi-arc surface fight.

**Highlight force (required surface kills):**

| Role | Unit ID | Variant | Count | Evidence & Notes |
|---|---|---|---:|---|
| Carrier / flag | `ru_cv_kuznetsov` | `Variant1` (`Kuznetsov(1991)`, `TAVKR-113`) | 1 | `[FILE]` Workshop `3438479626`; `ServiceDate=1991\|2025` (prefer `Variant1` over `Variant2`, which is labelled `Kuznetsov(2016)`) |
| Heavy ASuW / AA | `wp_rkr_slava` | `Variant1` + `Variant2` | 2 | `[FILE]` Base game (`1982\|2022` and `1986+`); `Variant2` rearmost in Rear group |
| ASW screen | `wp_bpk_udaloy` | `Variant2` (campaign standard) | 1 | `[FILE]` Base game (`1981\|2010`); towed-sonar + `wp_ka-27` home |
| ASuW / ECM screen | `wp_em_sovremenny` | `Variant6` (campaign standard) | 1 | `[FILE]` Base game (`1986\|2010`); `Start_ECM` defensive ECM (`check_late_defensive_ecm`); FirstContact with Udaloy |

**Surface total:** 5 hostile ships (down from 12).  
**No PLAN surface ships** in Mission 10. The Soviet CVBG is the only hostile surface OOB.

---

## 2. Current Mission 10 Baseline (What We Replace)

Source of truth today:

- Mission INI: [`campaigns/pacific-shield/missions/10 Pacific Shield.ini`](../campaigns/pacific-shield/missions/10%20Pacific%20Shield.ini)
- Briefing: [`campaigns/pacific-shield/missions/10 Pacific Shield_briefing/BriefingText_en.xml`](../campaigns/pacific-shield/missions/10%20Pacific%20Shield_briefing/BriefingText_en.xml)
- Campaign entry: `[Mission10]` in [`campaigns/pacific-shield/campaign.ini`](../campaigns/pacific-shield/campaign.ini)
- Groups: `[Mission10]` in [`campaigns/pacific-shield/surface_tactical_groups.ini`](../campaigns/pacific-shield/surface_tactical_groups.ini)
- Roster doc: `[PLAN_Mission10_*]` in [`campaigns/pacific-shield/enemy_theater_roster.ini`](../campaigns/pacific-shield/enemy_theater_roster.ini)

Current Red surface: 9 PLAN + 1 Udaloy + 1 Sovremenny + 1 Slava (4 tactical groups).  
Current enemy air: Zhejiang `airfield_small_1` + 7 `CivilianRoute` PLAN waves; `plaaf_kj100a` AWACS; `wp_ka-27` / `plan_ka-28` / `plan_z-9c`.  
Current coastal land: 8 units (2 Cross Slot, 3 Rubezh, 1 SA-2, 1 SA-8, 1 PLAN airfield).  
Current victory: all 12 surface + all 3 subs (`MinimumUnits=15`).  
`TaskForceModeFinalMission=True` already set — keep.

---

## 3. Audit Against Installed `pacific-strike-task-force` Reference

Inspected directly at `StreamingAssets/original/campaigns/pacific-strike-task-force/` (`campaign.ini` `[Mission29]`, `missions/10 Vengeance at Luzon.ini`, `missions/09 Shadows off Palawan.ini`, `missions/05 Strike on the Monster.ini`, `enemy_theater_roster.ini`, and `10 Vengeance at Luzon_briefing/BriefingText_en.xml`) `[FILE]`.

### 3.1 What `pacific-strike-task-force` Mission 10 (`10 Vengeance at Luzon`) Actually Does

- **Free-steaming Kiev Strike Group (`Taskforce2_Formation3`):** `wp_takr_kiev` (`Taskforce2Vessel1`, `Telegraph=4`, `Heading=147`, 4 waypoints) is **not** moored/immobilized; she leads a 5-ship `Loose|1.5|OverrideSpawnPositions` formation (`Kiev`, `Kara`, `Udaloy`, `Boris Chilikin`, and difficulty-gated `Sovremenny`) with explicit `StationPosition=` offsets and `StationRole=` (`AAW`/`ASW`) on escorts.
- **Why Kiev's flight deck is disabled at start:** `10 Vengeance at Luzon.ini` sets **`FlightDeckAIDisabled=True`** on `Taskforce2Vessel1` (`Kiev`) and `Taskforce2Vessel14`, tied to an opening tropical storm (`SeaState=4`, `Thunderstorm,Rain,Fog`), then enables flight decks via **`[Trigger7]` (`t=1800`, `Action_EnableFlightDeckAI=True`)**. (`09 Shadows off Palawan.ini` uses the same delayed-enable pattern on its enemy airfield at `t=1200`.)
- **Other PSTF coding/behavior patterns observed `[FILE]`:**
  - `ExcludeFromAIRadarRoutine=True` on `Kiev` and `Boris Chilikin` so AI radar cycling does not light up the carrier's big air-search radars unprompted.
  - `DynamicGenerationSlot=True`, `RandomSpawnCenter`/`RandomSpawnRange=250`, `SpawnByVariableAND=07ASlavaDestroyed,IsFalse`, and `SpawnDifficulty=Moderate,Difficult`.
  - Two-stage victory trigger (`Trigger3` `UnitDestroyed` -> `Action_EnableTriggers=Trigger4`), plus `UnitDetected` + `Time` -> `Action_ObjectivesUnHide` (`Trigger9` optional Slava objective) and `PopupStyle=NavalMessage` (`{TaskForceName}`, `{FlagshipName}`, `MessageRole=Outro`).
  - `GameplayAnchors` (`RetreatPoint_Red_1`) paired with `RetreatAfterWeaponsExpended=True` on missile boats.
  - `[Mission29]` in `campaign.ini`: `TaskForceModeFinalMission=True`, `TaskForceModeAirbasePrepReadySlots=2`, `TaskForceModeAirbasePrepInProgressSlots=4`, `TaskForceModeAirTaskingFlight1/2/3`, followed by `[Mission30]` Breaking News and `[Mission31]` Combat Record `FreeEvent`s.
  - `05 Strike on the Monster.ini` (Kirov capital-ship reference): `IsValuableUnit=True` on `wp_rkr_kirov`, tight `Udaloy + Kara + Sovremenny` screen, and a reactive waypoint trigger (`Trigger5`) rerouting Kirov if its recon MPAs are destroyed.

### 3.2 What We Deliberately Do Differently vs. What We Reference

| Mechanism | `pacific-strike-task-force` M10 (`[FILE]`) | Pacific Shield M10 (This Plan) | Rationale |
|---|---|---|---|
| Carrier hull & era | `wp_takr_kiev` (`1975–1993`) + Yak-38 / Ka-27 | `ru_cv_kuznetsov` `Variant1` (`1991–2025`) + Su-33 / Ka-27 | Strict 2005 service-date screen; Kiev out of service by 1993 |
| Carrier Flight Deck AI | **`FlightDeckAIDisabled=True` at start**, enabled at `t=1800` via `Trigger7` | **Enabled at `t=0`** (omit `FlightDeckAIDisabled`) + `FlightDeck_ReadyUpTasks` (ready at `0`s) | Explicit design rule: active carrier ops from mission start, not storm-delayed |
| Carrier air group config | Relies on Kiev default `[AirGroup]` (`CustomAirGroup` omitted) | Explicit `CustomAirGroup=True` + explicit `FlightDeck_AccountableAmmunitionCategory_*` | Guarantees controlled Su-33/Ka-27 counts and `SovietAdvancedASM` / `AirTorpedo` stock |
| Enemy spawn determinism | `DynamicGenerationSlot=True` + `RandomSpawnRange=250` + variable-gated Slava | **Fixed authored spawns** (no dynamic generation / random spawn radius) | Required by Pacific Shield's deterministic terrain, echelon-band, and contact-oval validators |
| Formation cohesion | Native `Taskforce2_Formation3` (`Loose\|1.5\|OverrideSpawnPositions`) + `StationPosition` | **Reference pattern:** native `Taskforce2_Formation1/2` (`Loose\|1.5`, **no** `OverrideSpawnPositions`) + parallel `Waypoints` on every vessel | Keeps escorts screening Kuznetsov without shifting start positions or breaking per-ship waypoint checks (see EC-10) |
| Carrier EMCON vs AI radar | `ExcludeFromAIRadarRoutine=True` on `Kiev` | `RadarsActive=False` + **`ExcludeFromAIRadarRoutine=True` locked** on Kuznetsov | Prevents 444 km `Sky_Watch` from auto-radiating (D7) |
| Player land-air support | Finale uses `PrepInProgressSlots=4` + dual Recon flights | **Same as other Pacific Shield surface missions** (`PrepReady/InProgress=2`, one CAP flight + one Recon) | D8 — player who bought a carrier uses their own flight deck |
| Defeat & Victory triggers | Flagship loss = instant defeat (`Trigger2`); 2-stage win (`Trigger3` -> `Trigger4`) | Pacific Shield standard: all 5 ships + 3 subs destroyed (`AND NOT` player-vessels-lost); defeat on `HasNoUnitsOfType(Taskforce1, Vessel)` | Preserves campaign-wide Task Force Mode rules (`TaskForceRequireFlagship=False`) and validator victory-chain tests |
| Optional polish from PSTF | `PopupStyle=NavalMessage`, `Action_Forecast`, timed radio-intercept intel, `IsValuableUnit=True` | **Optional v1.1 / polish candidates** (keep v1 triggers minimal and deterministic; `IsValuableUnit=True` on Kuznetsov is safe to evaluate) | Borrow clean presentation/behavioral idioms without adding brittle trigger complexity |

### 3.3 Base-Game Carrier Flight-Deck Authoring Reference (`[FILE]`)

Confirmed across base-game missions (`linear-campaign-proto-1/missions/05A` & `05B`, `strike-group-molniya-campaign/missions/01–04`, `Carriers At War`, `AR07`/`AR08`):

- `FlightDeck_ReadyUpTaskN=unit_id,Squadron,Loadout,Count,SecondsRemaining`: the **5th parameter is seconds remaining until ready at mission start** (`0` = ready on deck immediately at `t=0`; `300`/`600`/`1800` = staggered prep still in progress).
- `CustomAirGroup=True` clears the vessel's default `[AirGroup]`; omitting `FlightDeck_AccountableAmmunitionCategory_*` risks inheriting base-file defaults (which on `ru_cv_kuznetsov.ini` is `SovietAdvancedASM,1/1`!).
- Omitting `FlightDeckAIDisabled` leaves Flight Deck AI active from `t=0`.

---

## 4. Target Narrative (Option B)

**Premise:** An alternate-history Soviet Pacific Fleet carrier battle group built around *Admiral Kuznetsov* enters the East China Sea for the decisive engagement. A reduced Chinese coastal-defense tier and a thin three-submarine barrier (including a Chinese Han SSN) support the approaches, but the **Kuznetsov CVBG is the centerpiece objective**.

**Player job:** Locate the CVBG, survive and defeat its Su-33 air wing and long-range cruise missile umbrella, and sink all five Soviet surface combatants plus all three submarines.

**Tone shift from current M10:** From "PLAN multi-arc surface melee with Soviet rear" to "decisive carrier battle group hunt under active Su-33 CAP and SS-N-12/SS-N-19 threat."

---

## 5. Surface Order of Battle, Formations, and Tactical Groups

### 5.1 Hulls and Stations

| Section (proposed) | Type | Variant | Nation | Echelon / Group | Sensors & Hardware Notes (`[FILE]`) |
|---|---|---|---|---|---|
| `Taskforce2Vessel1` | `ru_cv_kuznetsov` | `Variant1` | Soviet | Rear / CVBG core | `RadarsActive=False`; **`ExcludeFromAIRadarRoutine=True` locked** (444 km `Sky_Watch`); **NO towed array** (hull sonar `MG-342` only); `Gurzuf` ECM; 12× `wp_ss-n-19` (`BlockedByFlightDeck=True`) |
| `Taskforce2Vessel2` | `wp_rkr_slava` | `Variant1` | Soviet | Rear / CVBG core | `RadarsActive=False`; towed-capable (`TOWED_SONAR_SURFACE_TYPES`), optional towed/sonar discipline; 16× SS-N-12 + 64× SA-N-6 |
| `Taskforce2Vessel3` | `wp_rkr_slava` | `Variant2` | Soviet | Rear **rearmost** | `RadarsActive=False`; physically rearmost ship in Rear group (within `<= 3 NM` margin check); 16× SS-N-12 + 64× SA-N-6 |
| `Taskforce2Vessel4` | `wp_bpk_udaloy` | `Variant2` | Soviet | FirstContact | `RadarsActive=False`; `TowedArrayDeployed=True`; cycles `Sonar_On,Towed_On` / `Sonar_Off,Towed_Off`; `HomeBase` for `Taskforce2Helicopter1` (`wp_ka-27`) |
| `Taskforce2Vessel5` | `wp_em_sovremenny` | `Variant6` | Soviet | FirstContact | `RadarsActive=False`; **NO towed array**; cycles `Sonar_On` / `Sonar_Off` **and** forward-picket `SurfaceSearch_On` / `AirSearch_Off,SurfaceSearch_Off` (campaign standard — D6); carries `Start_ECM` defensive ECM |

Renumbering is intentional: drop all PLAN `Taskforce2Vessel*` entries. Set `[Mission] NumberOfTaskforce2Vessels=5`.

### 5.2 Native Formations + `surface_tactical_groups.ini` `[Mission10]`

Campaign invariants (`validate_pacific_shield.py`): every hostile surface ship in a **2–4 ship** group; echelons from player anchor: `FirstContact` 85–105 NM, `Rear` 150–`RearMaxNm` (default 200, currently 205); group radius `<= 15 NM`; at least `10 NM` route travel; positive `Telegraph`; initial `Heading` within `25°` of WP1 bearing; `Slava` rearmost in Rear group; `FirstContact` makeup/approach distinct from Mission 9 (`Udaloy + 053H3, northern transit arm`).

**`surface_tactical_groups.ini` `[Mission10]`:**

```ini
[Mission10]
RearMaxNm=205
Group1=FirstContact|Soviet ASW/ASuW screen|Taskforce2Vessel4,Taskforce2Vessel5
Group2=Rear|Kuznetsov CVBG core|Taskforce2Vessel1,Taskforce2Vessel2,Taskforce2Vessel3
```

**Native Mission INI formations (PSTF behavioral reference, adapted for Pacific Shield):**

```ini
Taskforce2_NumberOfFormations=2
Taskforce2_Formation1=Taskforce2Vessel4,Taskforce2Vessel5|Soviet Forward Screen|Loose|1.5
Taskforce2_Formation2=Taskforce2Vessel1,Taskforce2Vessel2,Taskforce2Vessel3|Kuznetsov CVBG|Loose|1.5
```

- **Do NOT add `|OverrideSpawnPositions`** on `Taskforce2_Formation*` (prevents the engine from shifting ships off validated `RelativePositionInNM` coordinates).
- **Keep explicit parallel `Waypoints` and positive `Telegraph` on every vessel** so `check_surface_terrain` and `check_surface_deployment_bands` validate every hull's track and depth clearance directly.
- Keep Rear CVBG spacing tight (`~2–4 NM` around Kuznetsov, well inside `SURFACE_GROUP_MAX_RADIUS_NM=15.0`) so both Slavas' SA-N-6 umbrellas overlap the carrier.

### 5.3 Placement / Terrain

Follow `sea-power-terrain-placement`:

- Surface starts/routes (sampled every `0.25 NM`): low-res `>= 10 NM` from land-cell centers, `>= 50 m` depth; high-res `>= 6 NM` / `>= 40 m`.
- Keep CVBG in open East China Sea water east of Zhejiang; do not park Kuznetsov near Zhoushan islands or coastal clutter.
- Player anchor (`Taskforce1Vessel1`) `>= 10 NM` high-res shore clearance; `Zone_Deployment` and `Zone_SubmarineDeployment` unchanged if terrain-clean.
- Update `MapSymbol_ContactArea` oval center/radii if Rear group shifts east so all 5 vessels remain inside the ellipse.
- Re-run `python validate_pacific_shield.py` after every coordinate edit.

---

## 6. Audited Unit Specifications, Air Wing, Auto-Launch, and Sensors

### 6.1 Completed Pre-Authoring Unit Audit (`[FILE]` Findings)

Direct inspection of `D:\SteamLibrary\steamapps\workshop\content\1286220\3438479626` and `3790775879` resolved §10's open questions and uncovered five critical constraints:

1. **`ru_cv_kuznetsov` (`3438479626\vessels\ru_cv_kuznetsov.ini` & `_variants.ini`):**
   - `AircraftCapacity=36`, `DeckParkSlots=12`, `GroundCrewCount=6`, `NumberOfElevators=2`, `NumberOfLaunchPoints=8` (LP1–3 ski-jump Plane/VTOL; LP4–8 Helo/VTOL), `NumberOfRecoveryPoints=2` (RP1 arrested Plane/VTOL, blocks LP1–8; RP2 Helo, blocks LP3–6).
   - **Mod file quirk `[FILE]`:** `[Elevator2]` declares `AssociatedLaunchPoints=3,7,8,9` and `[TaxiPath9]` targets `To=LaunchPoint9`, **even though `NumberOfLaunchPoints=8` and `[LaunchPoint9]` does not exist**. Treat as a mandatory runtime playtest watch item (see EC-2).
   - **Variants:** `Variant1` = `Kuznetsov(1991)` (`1991.png`, `1991|2025`); `Variant2` = `Kuznetsov(2016)` (`hull_tex.png`, `1991|2025`). **Lock `Variant1`.**
   - **Accountable ammo defaults:** Base `.ini` has `SovietAdvancedASM,1/1` while `_variants.ini` has `SovietAdvancedASM,6/6` and `AirTorpedo,80/80`. Always declare both explicitly in Mission 10 INI.
   - **Heavy organic weapons/sensors:** 12× `wp_ss-n-19` (`BlockedByFlightDeck=True`), 288× `wp_sa-n-9`, 8× Kashtan (384× `su_sa-n-11` + 30mm guns, `MissileInterceptChance=95`), 6× AK-630, 2× RBU-12000 (144× `su_rgb-12`), `MG-342` hull sonar, `Gurzuf` ECM, 4× `Sky_Watch` phased-array radar (`444 km`, `HasDataLink=True`, `TargetChannels=12`, `WeaponChannels=24`).
2. **`wp_su-33` (`3438479626\aircraft\wp_su-33.ini` & `_squadrons.ini`):**
   - `ServiceDate=1998`, `Nation=Soviet`, `CarrierCapable=True`, `Size=Small`, `Role=Fighter`.
   - **Squadrons:** Only `[Squadron1]` and `[Squadron2]` sections exist (do **not** use `Squadron3`/`Squadron4`; `Squadron3` is also banned by `STALE_ACTIVE_CONTENT`).
   - **Loadouts in `3438479626`:** `AvailableLoadouts=AirToAir,AirToAirLongRange,Strike,AntiShipHeavy,CAS`.
     - `AirToAir` (`ReadyUpTime=15` min): 4× `wp_aa-11` + 2× `wp_aa-10d` + 2× `wp_aa-10c` (8 AAMs — stronger than `AirToAirLongRange`!).
     - `AirToAirLongRange` (`ReadyUpTime=10` min): 2× `wp_aa-11` + 2× `wp_aa-10c` (4 AAMs).
     - `AntiShipHeavy` (`ReadyUpTime=30` min): 2× `wp_aa-11` + 2× `wp_aa-10c` + 1× `su_ss-n-22_air` (`SupplyCategory=SovietAdvancedASM`, `AmmoPoints=12300`, `MaxLaunchRange=135 NM`, `MaxVelocity=1555 kts`, `TerminalVelocity=1866 kts`, `IOCDate=1987`, `FOCDate=1994`).
     - **Do NOT use `AirToAirIntercept`:** section exists in file but is omitted from `AvailableLoadouts=`.
   - **Radar:** `N001VE_Early` (`Type=DirectedSearch`, **`HasDataLink=True`**, `Role=AirAndSurface`, `MaxRange=165 km` / `~89 NM`, `LookDownMultiplier=0.8`).
3. **Workshop Mod Overlap (`3790775879` *Operation Shchit Rodiny*) `[FILE]`:**
   - `3790775879` is also `enabled` in `Unit-Inventory.csv` and ships overriding `aircraft/wp_su-33.ini` and `aircraft/wp_ka-27.ini`.
   - Safe loadout intersection across **both** `3438479626` and `3790775879`: **`AirToAir`, `AirToAirLongRange`, `Strike`, `AntiShipHeavy`, `CAS`**. Do **not** use `3790775879`-only loadouts (`Recon`, `AntiShip`, `StrikeLongRange`).
4. **`wp_ka-27` (`original` base game, `1977+`):**
   - `Squadron1`–`Squadron8` exist (`ru_cv_kuznetsov_variants.ini` defaults to `Squadron6`). Use **`Squadron1`** consistently on Kuznetsov, Udaloy, and pre-placed helos so `enemy_theater_roster.ini` stays clean and matches Missions 3–9. Valid ASW loadout: `ASW` (sonobuoy ammo: `wp_rgb-nm1`).
5. **Excluded hulls:** Reject `wp_takr_kiev` (ends `1993`), `wp_su-33m` (`2022`), `wp_mig-29kr` (post-2005). Optional `wp_mig-29k` (`3838296454`) stays **out of scope for v1**.

### 6.2 Hybrid Flight-Deck & Airborne Patrol Design

1. **`CustomAirGroup=True` on Kuznetsov** with explicit Su-33 + Ka-27 wing and explicit accountable ammo (`SovietAdvancedASM` + `AirTorpedo`).
2. **Omit `FlightDeckAIDisabled`** — Flight Deck AI from `t=0` (D3). **No** `CivilianRoute` fallback path.
3. **Su-33 accounting (D4):** **18 total** = **2 pre-placed flying** + **16 in hangar** (`CustomAirGroup`). Pre-placed CAP is **not** additive on top of 18.
4. **`FlightDeck_ReadyUpTasks` mix anti-air and anti-ship** for hangar aircraft (staggered seconds OK). Pre-placed pair is opening AA CAP; hangar ready-ups continue the AA / ASuW mix.
5. **Pre-placed airborne presence:**
   - **2× `wp_su-33` (`Taskforce2Aircraft1`, `Taskforce2Aircraft2`)** — `AirToAir` loadout, `Squadron1`, `RadarsActive=True`, `UnlimitedFuel=False`, `HomeBase=Taskforce2Vessel1`, closed `|Loop` at `15,000–20,000 ft`, **`>= 95 NM` from `Zone_Deployment` edge** (D11 / EC-7: avoid free `t=0` CAP datalink tracks; later detection via pickets is intended).
   - **2× `wp_ka-27` (`Taskforce2Helicopter1`, `Taskforce2Helicopter2`)** — `ASW`, `Squadron1`, `|Loop` + `wp_rgb-nm1` drops (`HomeBase=Taskforce2Vessel4` Udaloy; `HomeBase=Taskforce2Vessel1` Kuznetsov).
6. **`NumberOfCivilianRoutes=0`** — AI deck only (D3).

### 6.3 Proposed Kuznetsov Mission INI Block

```ini
[Taskforce2Vessel1]
Type=ru_cv_kuznetsov
VariantReference=Variant1
Nation=Soviet
UnlimitedFuel=False
WeaponStatus=Free
RadarsActive=False
ExcludeFromAIRadarRoutine=True
CrewSkill=Trained
Morale=3
CustomAirGroup=True
; FlightDeckAIDisabled intentionally omitted — AI auto ops ON from t=0 (no CivilianRoute fallback)
; Su-33: 16 in hangar below + 2 pre-placed airborne CAP = 18 total (D4)
wp_su-33=Squadron1,10|Squadron2,6
wp_ka-27=Squadron1,8
FlightDeck_ReadyUpTasks=4
; Mix AA + AntiShip from hangar (pre-placed pair already covers opening AirToAir CAP)
FlightDeck_ReadyUpTask1=wp_su-33,Squadron1,AirToAirLongRange,2,0
FlightDeck_ReadyUpTask2=wp_su-33,Squadron2,AntiShipHeavy,2,0
FlightDeck_ReadyUpTask3=wp_su-33,Squadron2,AntiShipHeavy,2,900
FlightDeck_ReadyUpTask4=wp_ka-27,Squadron1,ASW,2,0
FlightDeck_AmmoCapacity=1000000/1000000
FlightDeck_NumberOfAccountableAmmunitionCategories=2
FlightDeck_AccountableAmmunitionCategory_1=SovietAdvancedASM,6/6
FlightDeck_AccountableAmmunitionCategory_2=AirTorpedo,80/80
```

**Capacity & slot budget check (`[FILE]`):**
- Su-33: **16 hangar + 2 airborne CAP = 18 total** (D4). Hangar line is `10+6=16`, not 18.
- Ka-27: `8` hangar; plus pre-placed helos with `HomeBase` (Udaloy + Kuznetsov) as authored.
- Peak if both Su-33 CAP recover into hangar: `18` Su-33 + `8` Ka-27 = `26 <= 36` (`AircraftCapacity`) — **safe**.
- Simultaneous ready-up tasks: `2+2+2+2 = 8 <= 12` (`DeckParkSlots`) — **safe**.
- `SovietAdvancedASM 6/6` caps air Moskits (matches variant default); tune only if playtest demands, not to carry no-carrier players (D5).

### 6.4 Remove PLAN Air Competition

- Remove Zhejiang PLAN `airfield_small_1` (`Taskforce2LandUnit8`) and all 7 PLAN `CivilianRoute` sections (`NumberOfCivilianRoutes=0`).
- Remove PLAN `plaaf_kj100a` AWACS (`Taskforce2Aircraft1` becomes `wp_su-33`), `plan_ka-28`, and `plan_z-9c`.
- Remove Mission 10 from `ENEMY_AIRBASE_MISSIONS` and `ENEMY_AIRBASE_EXPECTATIONS` in `validate_pacific_shield.py`.

---

## 7. Submarines, Thin Coastal Remnant, and Neutrals

### 7.1 Submarines (Keep Three-Sub Barrier — All Required Kills)

| Section | Unit ID | Variant | Nation | Sensor / Speed Policy |
|---|---|---|---|---|
| `Taskforce2Submarine1` | `plan_ssn_han` | `Variant3` | China | `RadarsActive=False`; no towed array; closed `|Loop`, `Sonar_On/Off` + `SurfaceSearch_On/Off` |
| `Taskforce2Submarine2` | `wp_ssn_victor3_imp` | `Variant4` | Soviet | `RadarsActive=False`; `TowedArrayDeployed=True`; `Telegraph >= 1`; closed `|Loop`, `Towed_On/Off` + `Sonar_On/Off` + `SurfaceSearch_On/Off` |
| `Taskforce2Submarine3` | `wp_ss_kilo` | `Variant10` | Soviet | `RadarsActive=False`; no towed array; stealth `Telegraph 1–2`; closed `|Loop`, `Sonar_On/Off` + `SurfaceSearch_On/Off` |

Placement: `40–60 NM` from `Zone_Deployment` edge; all loop waypoints (including closing leg) `>= 30 NM` from `Zone_Deployment` and terrain-clear. Retain `MapSymbol_Submarine1..3`.

### 7.2 Thin Coastal Remnant (4 Land Units — Optional Kills)

Retain a reduced Zhejiang coastal tier so coastal geography matters without overshadowing the CVBG:

| Section | Type | Variant | Nation | GeoPosition | Distance to SA-8 (`<= 5.4 NM` rule) |
|---|---|---|---|---|---|
| `Taskforce2LandUnit1` | `wp_cross_slot` | `Variant1` | China | `30.025,122.175,grounded` | `4.42 NM` (pass) |
| `Taskforce2LandUnit2` | `wp_asc_rubezh` | `Variant1` | China | `30.055,122.235,grounded` | `1.99 NM` (pass) |
| `Taskforce2LandUnit3` | `wp_asc_rubezh` | `Variant1` | China | `30.040,122.280,grounded` | `1.20 NM` (pass) |
| `Taskforce2LandUnit4` | `wp_sa-8_launcher` | `Variant1` | China | `30.030,122.260,grounded` | `0.00 NM` (SHORAD host) |

Removed: second Cross Slot, third Rubezh, SA-2 proxy, PLAN `airfield_small_1`. All 4 keep `RadarsActive=True`, `>= 100 NM` from `Zone_Deployment`, no `Waypoints`, no positive `Telegraph`. Update `COASTAL_DEFENSE_EXPECTATIONS[10]` accordingly.

### 7.3 Neutrals / Biologics & Map Symbols

- Keep existing 6 `NeutralVessel*`, 2 `NeutralAircraft*`, and 6 `NeutralBiologic*` whale pods unless map crowding warrants trimming.
- **MapSymbol sync:** Remove `MapSymbol_Helicopter3` (now 2 hostile helos -> `MapSymbol_Helicopter1..2`, `NumberOfSymbols=9`). Keep `MapSymbol_Submarine1..3`, `MapSymbol_OperatingArea`, `MapSymbol_ContactArea`, `MapSymbol_Facility`, `MapSymbol_Airbase`.

---

## 8. Victory, Triggers, and Player-Facing Copy

### 8.1 Victory & Defeat Conditions

- **`Trigger1` (`Start`):** `Time=5` -> `Action_Taskforce1_Message=Taskforce1StartMessage`.
- **`Trigger2` (Victory):** `UnitDestroyed` of **all 5 surface ships + all 3 submarines** (`Taskforce2Submarine1,Taskforce2Submarine2,Taskforce2Submarine3,Taskforce2Vessel1,Taskforce2Vessel2,Taskforce2Vessel3,Taskforce2Vessel4,Taskforce2Vessel5`), **`Condition_Condition1_MinimumUnits=8`**, `AND NOT` `HasNoUnitsOfType(Taskforce1, Vessel)` -> `Action_Taskforce1_Message=Taskforce1PlayerVictoryMessage`, `Action_EndMission=True`, `Action_Victory=Taskforce1`, `Action_ObjectivesCompleted=DestroyAllHostileShips`.
- **`Trigger3` (Defeat):** `HasNoUnitsOfType(Taskforce1, Vessel)` -> `Action_Taskforce1_Message=Taskforce1PlayerDefeatMessage`, `Action_EndMission=True`, `Action_Victory=Taskforce2`, `Action_ObjectivesFailed=DestroyAllHostileShips`.
- Enemy aircraft and coastal land units remain **optional** kills.

### 8.2 Player-Facing Text (Triple Sync — Briefing Skill & Validator Requirements)

Update all three in lockstep and satisfy `check_briefing_date` + `test_briefings_match_required_hostile_kill_policy`:

1. `campaign.ini` `[Mission10]`:
   - `Description_en`: includes **`10 November 2005`**, Soviet Kuznetsov CVBG, Zhejiang approaches.
   - `MissionIntro_en`: explicitly names the 5 Soviet CVBG ships and **`Han`**, **`Victor III`**, and **`Kilo`** required submarine kills; notes thin Chinese coastal batteries and carrier aviation are optional kills.
2. `10 Pacific Shield.ini` `[Language_en]`:
   - `Description`, `Taskforce1StartMessage` (includes **`November 10th, 2005`**), `Objective_DestroyAllHostileShips`, remove stale `Taskforce2LandUnit5..8` overrides and `MapSymbol_Helicopter3Label_en`.
   - Update `[Mission]` counts: `NumberOfTaskforce2Vessels=5`, `NumberOfTaskforce2Submarines=3`, `NumberOfTaskforce2Aircraft=2`, `NumberOfTaskforce2Helicopters=2`, `NumberOfTaskforce2LandUnits=4`, `NumberOfCivilianRoutes=0` (or omitted), `NumberOfTriggers=3`.
3. `BriefingText_en.xml`:
   - Date: `10 November 2005`.
   - Must retain validator-checked phrases: `MAP ESTIMATES`, `engine-enforced engagement boundaries`, `no facility-defense radius implied`, and exact kill-policy sentence `All hostile surface ships and all three hostile submarines (Han, Victor III and Kilo) are required kills.`
   - Purge all stale references to 9 PLAN ships, Type 052B/054/053H3, PLAN airfield, KJ-100A, Ka-28, Z-9C, SA-2, and southern transit arc.

---

## 9. Edge Cases & Mitigations

### 9.1 Flight Deck, Carrier Systems, and Mod Quirks

- **EC-1 — `BlockedByFlightDeck=True` on Kuznetsov's 12× SS-N-19 (`[FILE]`):** Kuznetsov's `[WeaponSystem5]` (`wp_ss-n-19`) sets `BlockedByFlightDeck=True`. Continuous launch/recovery cycles may block SS-N-19 firing, or an SS-N-19 salvo may pause flight deck launches. *Mitigation:* Observe in runtime (`TC-R04`); stagger `ReadyUpTasks` so the deck is not continuously saturated.
- **EC-2 — Workshop `3438479626` missing `LaunchPoint9` (`[FILE]`):** `ru_cv_kuznetsov.ini` declares `NumberOfLaunchPoints=8`, yet `[Elevator2]` lists `AssociatedLaunchPoints=3,7,8,9` and `[TaxiPath9]` routes `To=LaunchPoint9`. *Mitigation:* Check Unity `Player.log` during `TC-R01`/`TC-R02` for `NullReferenceException` or helicopter deck-taxi hangs on Elevator 2. Do not edit Workshop files; if Elevator 2 helo launches stall, adjust `ReadyUpTask4` or keep Ka-27 ASW pre-placed.
- **EC-3 — `FlightDeck_ReadyUpTaskN` timer semantics & deck/hangar saturation:** Non-zero 5th arguments delay readiness. Simultaneous ready aircraft `<= 12` (`DeckParkSlots`). Su-33 **18 total** (16 hangar + 2 CAP) + Ka-27 hangar/airborne must stay `<= 36` when recovered. Do **not** author hangar `wp_su-33` counts that already include the 2 flying CAP (would become 20).
- **EC-4 — Accountable ammo starvation (`SovietAdvancedASM` & `AirTorpedo`):** Base `ru_cv_kuznetsov.ini` defaults to `SovietAdvancedASM,1/1`, while `su_ss-n-22_air` (`AntiShipHeavy`) consumes `SovietAdvancedASM`. *Mitigation:* Always declare `FlightDeck_NumberOfAccountableAmmunitionCategories=2`, `SovietAdvancedASM,6/6`, and `AirTorpedo,80/80` under `CustomAirGroup=True`.
- **EC-5 — Active Workshop mod overlap (`3438479626` vs `3790775879`) (`[FILE]`):** Both enabled mods define `aircraft/wp_su-33.ini` with divergent loadouts. *Mitigation:* Only use intersection loadouts (`AirToAir`, `AirToAirLongRange`, `AntiShipHeavy`); never `AirToAirIntercept` or `Squadron3`/`4`; test with `3790775879` on/off (`TC-R08`).
- **EC-6 — No `CivilianRoute` on Kuznetsov (D3):** Mixing Flight Deck AI with `CivilianRoute` from the same carrier can starve ready aircraft / ammo. *Mitigation:* `NumberOfCivilianRoutes=0` permanently for M10 v1. If deck AI misbehaves in playtest, triage deck/`ReadyUpTasks` — do **not** switch to a scripted-route fallback design.

### 9.2 Sensors, Datalink, and Early-Battle Pacing

- **EC-7 — Pre-placed Su-33 CAP standoff (`N001VE_Early`) (`[FILE]`):** CAP radar has `HasDataLink=True`, `Role=AirAndSurface`, `~89 NM` range. Keep CAP orbits **`>= 95 NM` from `Zone_Deployment`** so the player is not handed free surface tracks at `t=0` from CAP alone (`TC-S05`). **This is not the same as forbidding detection:** FirstContact picket surface-search cycles (D6) and later CAP closure are intended; player EMCON + AAW defense is the point (D5).
- **EC-8 — Kuznetsov `Sky_Watch` (444 km) vs. EMCON (`[FILE]`):** AI radar routines can light `Sky_Watch` even when `RadarsActive=False` at start. *Mitigation locked (D7):* `ExcludeFromAIRadarRoutine=True` on `Taskforce2Vessel1`. Confirm in `TC-R04` that the flag holds and CVBG AAW still works.
- **EC-9 — Pre-placed airborne Su-33 RTB & sunk-`HomeBase` handling:** Pre-placed Su-33s (`UnlimitedFuel=False`, `HomeBase=Taskforce2Vessel1`) will RTB or ditch if Kuznetsov sinks. *Mitigation:* Confirm in `TC-R03`/`TC-R06` that recovery/ditch never blocks victory.

### 9.3 Formations, Terrain, and Geometry

- **EC-10 — Native `Taskforce2_FormationN` vs. per-vessel waypoints & `OverrideSpawnPositions`:** PSTF omits escort `Waypoints` and uses `OverrideSpawnPositions`, which would shift ships off validated coordinates and fail `check_surface_terrain` ("hostile ship must have a movement route"). *Mitigation:* Omit `|OverrideSpawnPositions` and author parallel `Waypoints` + `Telegraph > 0` + aligned `Heading` on every vessel.
- **EC-11 — East China Sea terrain & submarine closing-leg depth:** Shifting the Rear CVBG east of Zhejiang must preserve low-res (`>= 10 NM`, `>= 50 m`) and high-res (`>= 6 NM`, `>= 40 m`) clearance on every `0.25 NM` route sample, fit within `RearMaxNm` (tune `RearMaxNm` if needed) and `MapSymbol_ContactArea` ellipse, and keep all 3 sub loops (including the closing leg `WP_last -> WP1`) deep and `>= 30 NM` from `Zone_Deployment`.

### 9.4 Combat Balance & Task Force Mode Edge Cases

- **EC-12 — High Red lethality is intentional (D5):** The CVBG’s cruise-missile and Su-33 threat is the climax. The campaign gives enough points/opportunities to buy a carrier and air wing earlier; a player who arrives without one chose a harder fight. *Do not* nerf Red OOB, cut Slavas, or inflate Kadena prep to “carry” no-carrier runs. Keep `CrewSkill=Trained`, standard Air Tasking/prep (D8), and playtest the **expected** path: player carrier + Kadena (`TC-R07`).
- **EC-13 — Partial-kill & simultaneous-loss trigger boundaries:**
  - Sinking Kuznetsov alone (or all 5 ships with 1 sub alive) must NOT trigger victory.
  - Surviving Su-33s, Ka-27s, coastal batteries, or neutral ships must NOT block victory once all 5 ships + 3 subs are sunk.
  - Simultaneous death of the last player surface vessel and the last hostile target must resolve as defeat (`<Condition1> AND NOT <Condition2>`).
  - Losing a player submarine while `>= 1` player surface vessel survives must NOT trigger defeat (`UnitType=Vessel`).
  - A player with **zero** purchased submarines must still be able to prosecute the 3-sub barrier using surface/helo/P-3C ASW.
- **EC-14 — Campaign progression & Workshop dependency (D10):**
  - Skipping optional M3/M7 still unlocks M10 via `Parents=9`.
  - `TaskForceModeFinalMission=True` keeps `CompletionPoints=0`/`CompletionCapPoints=0`; no `CampaignTag` on Kuznetsov.
  - **Required docs:** `Documents/Campaign-Reference.md` and `Documents/README.md` must state Workshop **`3438479626` is required** for Mission 10, and note that enabled **`3790775879`** can override `wp_su-33` / `wp_ka-27` definitions (use safe loadout intersection only).

---

## 10. Validator & Test Expectations to Rewrite (`validate_pacific_shield.py` + `tests/`)

**Required with the Mission 10 INI rewrite (D9)** — not a later cleanup. Exact hard-coded Mission 10 assumptions audited:

| Location | Current Hard-Coded Assumption | Required Update for Mission 10 |
|---|---|---|
| `check_soviet_required_kills` (`validate_pacific_shield.py:1847`) | `min_soviet <= len(soviet_ships) <= 3` | Allow exactly `5` Soviet ships for Mission 10 (`2–3` preserved for M4–M9; `1` for sub-only M3/M7) |
| `HELICOPTER_CAPABLE_SURFACE_TYPES` (`:203`) | Missing `ru_cv_kuznetsov` | Add `"ru_cv_kuznetsov"` so `Taskforce2Helicopter2` can set `HomeBase=Taskforce2Vessel1` |
| `ENEMY_AIRBASE_MISSIONS` / `ENEMY_AIRBASE_EXPECTATIONS` (`:92–99`) | Includes `10` (`airfield_small_1`) | Remove `10` from both |
| `COASTAL_DEFENSE_EXPECTATIONS[10]` (`:82–90`) | 7 coastal units (2 Cross Slot, 3 Rubezh, SA-2, SA-8) | Update to 4 thin units (1 Cross Slot, 2 Rubezh, 1 SA-8) |
| `check_air_operations` (`:2116–2349`) | Requires `1× plaaf_kj100a` + `1× plan_type_052b_2004` on all surface missions; non-airbase surface missions fall through to `Disabled=True` staged waves | Add explicit **Mission 10 CVBG air-operations branch** (M10 = KJ-100A / 052B exception): validate Kuznetsov `CustomAirGroup` (16 Su-33 hangar + 8 Ka-27), `ExcludeFromAIRadarRoutine=True`, `ReadyUpTasks` AA+ASuW mix, accountable ammo, `2` pre-placed Su-33 CAP (`HomeBase=Taskforce2Vessel1`, `RadarsActive=True`, **`>= 95 NM` from `Zone_Deployment`** — D11), and `NumberOfCivilianRoutes == 0` |
| `check_roster` (`:3399–3530`) | `expected_aircraft_counts[10]`, `expected_airbase_stock[10]`, `expected_helicopter_counts[10]`; only scans airbase `CustomAirGroup`, not vessel `CustomAirGroup` | Update M10 counts (`wp_su-33: 2` placed, `wp_ka-27: 2`); remove M10 from `expected_airbase_stock`; reconcile carrier hangar (`wp_su-33` `Squadron1+2` totaling **16**, `wp_ka-27` `Squadron1`) + placed CAP against `enemy_theater_roster.ini` (**18 Su-33 total**) |
| `test_awacs_proximity_and_air_wave_diversity_regression` (`tests/:443–516`) | Loops all non-sub-only missions expecting `plaaf_kj100a` | Skip AWACS/052B assertions for M10; add CVBG CAP/deck regression tests |
| `test_recon_and_staged_air_waves_are_wired_in_each_mission` (`tests/:518–633`) | Hardcodes M10 `expected_placed_loadouts`, `expected_route_loadouts`, and `staged >= 4` | Update M10 expectations to `wp_su-33` CAP + Kuznetsov `CustomAirGroup` + `0` CivilianRoutes |
| `test_shipborne_asw_helicopters_...` (`tests/:1049–1078`) | Uses `10 Pacific Shield.ini` `Taskforce2Helicopter3` (`plan_z-9c`) for negative tests | Keep `plan_z-9c` negative tests via synthetic fixture so coverage survives Z-9C removal from M10 |

**CAP clearance note (D11):** `pacific-strike-task-force` does **not** run a deployment-clearance validator on enemy CAP — aircraft are simply authored far out. Pacific Shield still enforces M10 Su-33 CAP `>= 95 NM` from `Zone_Deployment` in the new air-ops branch because `N001VE_Early` is a datalink surface sensor (EC-7).

---

## 11. Test Cases Plan

### 11.1 Static Automated Test Cases (`validate_pacific_shield.py` + `tests/test_pacific_shield_validation.py`)

Every static test case below must be implemented and pass (`python validate_pacific_shield.py` and `python -m unittest discover -s tests -v`) on the follow-up authoring branch before playtest:

| ID | Scope | Pass Criteria | Negative / Mutation Regression Check |
|---|---|---|---|
| `TC-S01` | Mission 10 OOB & `[Mission]` counts | Exact counts: `5` TF2 vessels, `3` TF2 subs, `2` TF2 aircraft, `2` TF2 helos, `4` TF2 land units, `0` CivilianRoutes, `3` triggers | Mismatching `NumberOfTaskforce2Vessels` or adding a 6th vessel fails `check_declared_sections` |
| `TC-S02` | Soviet vessel count rule | M10 has `5` Soviet ships (`ru_cv_kuznetsov`, 2× `wp_rkr_slava`, `wp_bpk_udaloy`, `wp_em_sovremenny`), all indexed 2005-in-range | 4 or 6 Soviet ships in M10 fails; 4 Soviet ships in M9 still fails (`<= 3` preserved for M4–M9) |
| `TC-S03` | Carrier `CustomAirGroup`, `ReadyUpTasks`, ammo, Su-33 18-total | `CustomAirGroup=True`; `FlightDeckAIDisabled` absent; `ExcludeFromAIRadarRoutine=True`; hangar Su-33 **16** + placed CAP **2** = **18**; ReadyUpTasks include **both** AA and `AntiShipHeavy`; `SovietAdvancedASM` & `AirTorpedo` declared; ready slots `<= 12`; capacity `<= 36` | Hangar listing 18 Su-33 **plus** 2 placed CAP (20 total), missing `ExcludeFromAIRadarRoutine`, AA-only ready-ups, or omitting `SovietAdvancedASM` fails |
| `TC-S04` | Shipborne ASW helos & `HomeBase` | `2× wp_ka-27` (`ASW`, `wp_rgb-nm1`, closed `|Loop`, `HomeBase=Taskforce2Vessel4` and `Taskforce2Vessel1`); `ru_cv_kuznetsov` in `HELICOPTER_CAPABLE_SURFACE_TYPES` | Non-flightdeck `HomeBase`, invalid loadout, or uncarried sonobuoy fails |
| `TC-S05` | Pre-placed Su-33 CAP orbit & standoff (D11) | `2× wp_su-33` (`Squadron1`, `AirToAir`, `RadarsActive=True`, `UnlimitedFuel=False`, `HomeBase=Taskforce2Vessel1`, `|Loop`, heading `<= 25°`, terrain OK, **all points `>= 95 NM` from `Zone_Deployment`**) | CAP at `50 NM`, `RadarsActive=False`, or no `|Loop` fails |
| `TC-S06` | Tactical groups, cohesion, & Slava rearmost | `Group1=FirstContact` (`Udaloy + Sovremenny`, `85–105 NM`, distinct from M9); `Group2=Rear` (`Kuznetsov + Slava V1 + Slava V2`, `150–RearMaxNm`, radius `<= 15 NM`, Slava V2 rearmost within 3 NM); all 5 vessels have routes + aligned headings | Moving Kuznetsov >3 NM behind both Slavas or omitting escort waypoints fails |
| `TC-S07` | EMCON, picket radar (D6), towed hardware | All 5 ships & 3 subs start `RadarsActive=False`; Kuznetsov has `ExcludeFromAIRadarRoutine=True` and no towed tokens; Udaloy cycles sonar/towed; **Sovremenny cycles `Sonar_On/Off` and forward `SurfaceSearch_On` / `AirSearch_Off,SurfaceSearch_Off`**; Victor III towed + `Telegraph >= 1`; Kilo `Telegraph 1–2` | Stripping picket surface-search cycles or adding towed flags to Kuznetsov fails |
| `TC-S08` | Thin coastal tier & enemy airbase removal | Exactly 4 land units (`1× Cross Slot`, `2× Rubezh`, `1× SA-8`), `RadarsActive=True`, `grounded`, within `5.4 NM` of SA-8, `>= 100 NM` from `Zone_Deployment`; zero `airfield_small_1` on Taskforce2 | Adding `airfield_small_1` to M10 or turning off `RadarsActive` on Rubezh/SA-8 fails |
| `TC-S09` | Victory/defeat trigger chain | `Trigger2` requires all 5 vessels + 3 subs (`MinimumUnits=8`, `<Condition1> AND NOT <Condition2>`); aircraft & land excluded; `Trigger3` checks `HasNoUnitsOfType(Taskforce1, Vessel)` | Dropping any vessel/sub from `Trigger2`, setting `MinimumUnits=7`, or allowing victory when player has 0 vessels fails |
| `TC-S10` | Terrain, zones, & map symbols | Low-res & high-res clearance passes for all 5 ship routes, 3 sub loops (incl. closing leg), and deployment zones; `MapSymbol_Helicopter1..2` (no `Helicopter3`), `MapSymbol_Submarine1..3`, all 5 ships inside `MapSymbol_ContactArea` oval | Moving any CVBG ship outside `MapSymbol_ContactArea` or keeping orphan `MapSymbol_Helicopter3` fails |
| `TC-S11` | Triple-sync copy & `enemy_theater_roster.ini` | `campaign.ini`, Mission INI, and `BriefingText_en.xml` match `10 November 2005`, CVBG OOB, required kill policy (`Han, Victor III and Kilo`), and map disclaimers; `enemy_theater_roster.ini` matches M10 entities + carrier air wing | Missing date, missing `victor`/`kilo`/`han` in `MissionIntro_en`, stale PLAN-airfield copy, or roster mismatch fails |
| `TC-S12` | Campaign-wide non-regression (M1–M9) | All existing M1–M9 validation checks and unit tests pass unchanged | `validate_pacific_shield.py` exits `0` with `0 errors`; `unittest` suite green |

### 11.2 In-Game Runtime Playtest Cases (Fresh Save, per `sea-power-playtest-triage`)

Static validation does **not** prove runtime behavior (`[UNKNOWN]` until observed on a fresh save and promoted to `[RUNTIME]` in `Documents/Campaign-Reference.md`):

| ID | Scenario / Procedure | Expected Runtime Observation | Failure / Triage Action |
|---|---|---|---|
| `TC-R01` | Launch M10 on fresh save with `3438479626` enabled; inspect Unity `Player.log` | Mission loads cleanly; Kuznetsov (`TAVKR-113`), 2 Slavas, Udaloy, Sovremenny, Su-33s, Ka-27s render with valid models/textures; **no `LaunchPoint9` crash/NullRef** | Record exact log stack trace; if Elevator 2 helo taxi errors occur, adjust `ReadyUpTask4` or keep Ka-27 airborne-only |
| `TC-R02` | Observe first 20 min of flight-deck activity | Hangar AI launches mixed AA / `AntiShipHeavy` per `ReadyUpTasks`; ASW helos ready; **no** `CivilianRoute` used | If deck AI stalls, triage `ReadyUpTasks` / deck park — do **not** redesign around `CivilianRoute` (D3) |
| `TC-R03` | Track pre-placed Su-33 CAP & Ka-27 ASW over 30+ min | CAP holds `>= 95 NM` standoff at start (no free `t=0` CAP datalink picture); Ka-27s buoy-drop and RTB; recover/ditch OK if Kuznetsov sinks | If CAP gives instant `t=0` tracks, shift orbit farther out |
| `TC-R04` | EMCON, pickets, `Sky_Watch`, SS-N-19 vs deck | All Red ships start silent; **`ExcludeFromAIRadarRoutine=True` holds** on Kuznetsov; Udaloy/Sovremenny cycle sonar (+ Sovremenny surface-search picket); SS-N-19 vs flight deck does not soft-lock the mission | Fix flag/routes if `Sky_Watch` auto-radiates or deck/SS-N-19 hard-locks |
| `TC-R05` | Surface formation cohesion & routes | Kuznetsov + 2 Slavas stay coherent; Udaloy + Sovremenny screen ahead; zero groundings | Tune formation spacing / parallel waypoints if escorts drift >8 NM |
| `TC-R06` | Victory, defeat, final-mission close | Kuznetsov-only kill does not win; all 5 ships + 3 subs wins with aircraft/coastal alive; all player vessels lost = defeat; finale flag closes campaign | Fix trigger list / `MinimumUnits` |
| `TC-R07` | Expected player path (~45–90 min) | **Primary:** player who bought `usn_cv_kitty_hawk` (or equivalent) + Kadena Air Tasking fights a hard CVBG action. **Optional:** no-carrier run is allowed but **not** a balance target (D5) | Do not nerf Red OOB for no-carrier comfort |
| `TC-R08` | Mod dependency docs + overlap | `3438479626` required (fails clearly if missing); safe loadouts with `3790775879` on/off; README + Campaign-Reference updated (D10) | Fix docs / loadout list if overlap breaks AntiShipHeavy |

---

## 12. Files to Change (Implementation Checklist)

| File | Planned Change |
|---|---|
| `campaigns/pacific-shield/missions/10 Pacific Shield.ini` | Replace surface OOB (5 Soviet ships + 2 native formations); Kuznetsov `CustomAirGroup` (**16** Su-33 hangar + 8 Ka-27) + `ExcludeFromAIRadarRoutine=True` + mixed AA/ASuW `ReadyUpTasks` + ammo; **2** pre-placed Su-33 CAP (part of 18 total) + 2× Ka-27 ASW; thin coastal; drop PLAN airfield & CivilianRoutes; **preserve** player `Taskforce1Aircraft1–3` Air Tasking (CAP+Recon, `RadarsActive=False`, 15–55 NM); update map symbols, triggers, counts, `[Language_en]` |
| `campaigns/pacific-shield/missions/10 Pacific Shield_briefing/BriefingText_en.xml` | Sync OOB / Mission / Planning / Map Estimates copy |
| `campaigns/pacific-shield/campaign.ini` | Sync `[Mission10]` `Description_en` / `MissionIntro_en`; **keep** Air Tasking + prep identical to other surface missions (`ReadySlots=2`, `InProgressSlots=2`, CAP+Recon only — D8) |
| `campaigns/pacific-shield/surface_tactical_groups.ini` | Two-group CVBG `[Mission10]` layout (`FirstContact` + `Rear`) |
| `campaigns/pacific-shield/enemy_theater_roster.ini` | Update `[PLAN_Mission10_*]` / `[PLAN_AirGroup]` for Kuznetsov CVBG, **18** Su-33 total (16 hangar + 2 placed), Ka-27 |
| `validate_pacific_shield.py` | Required M10 rewrite (D9): Soviet count 5, `ru_cv_kuznetsov` helo-capable, CVBG air-ops branch (no KJ-100A/052B), CAP standoff, hangar 16+placed 2, thin coastal, remove M10 from `ENEMY_AIRBASE_*`, roster carrier scan |
| `tests/test_pacific_shield_validation.py` | Update M10 fixtures & `TC-S01`–`TC-S12` (preserve synthetic `plan_z-9c` coverage) |
| `Documents/Campaign-Design.md` | Update Mission 10 sheet; **explicitly state M10 is the surface-mission exception** with no KJ-100A / Type 052B (D10) |
| `Documents/Campaign-Reference.md` | Workshop **`3438479626` required** for M10; `3790775879` overlap note; `[FILE]` / `[UNKNOWN]` gates |
| `Documents/README.md` | Player-facing note: Mission 10 requires Workshop package `3438479626` (D10) |
| `Documents/Tasks.md` | Track Mission 10 CVBG implementation and `TC-R01`–`TC-R08` playtest gates |

Do **not** change Missions 1–9 Soviet escalation (Udaloy from M3, Slava from M8) except optional narrative foreshadowing in M9 briefing later.

---

## 13. Linear / Task Force Mode Implications

- Keep `TaskForceModeFinalMission=True`, `TaskForceModeCompletionPoints=0`, `TaskForceModeCompletionCapPoints=0`.
- Keep `Generated` player force rules, `TaskForceModeDeploymentZoneRestrictions=False`, `Zone_Deployment`, and `Zone_SubmarineDeployment` unchanged.
- Keep `Parents=9` (skipping optional side missions M3/M7 remains valid).
- Keep Mission 10 Air Tasking / Kadena prep **identical** to other Pacific Shield surface missions (D8).
- No `DynamicUnitGeneration` / `campaign_formations.ini` — Mission 10 stays fully authored.
- Persistence: Kuznetsov is Mission-10-only; no `CampaignTag` carry-in.
- Optional v1.1: post-M10 `FreeEvent` pages modeled on PSTF `[Mission30]`/`[Mission31]`.

---

## 14. Implementation Sequence (Next Branch)

1. Rewrite Mission 10 surface OOB, native formations, `surface_tactical_groups.ini`, and EMCON/picket routes (Sovremenny surface-search required); verify terrain clearance. **Preserve** player Air Tasking aircraft blocks.
2. Author Kuznetsov: `ExcludeFromAIRadarRoutine=True`, hangar **16** Su-33 + 8 Ka-27, mixed AA/ASuW `ReadyUpTasks`, ammo categories, **2** pre-placed Su-33 CAP (`>= 95 NM` standoff, count toward 18), 2× Ka-27 ASW.
3. Strip PLAN surface, PLAN airfield, CivilianRoutes, KJ-100A, Ka-28, Z-9C, `MapSymbol_Helicopter3`, excess coastal (leave 4-unit tier).
4. Retarget `Trigger2` (`MinimumUnits=8`), `[Mission]` counts, `MapSymbol_ContactArea`.
5. Sync `campaign.ini` copy only (do **not** change Air Tasking/prep vs other missions), Mission `[Language_en]`, briefing XML, `enemy_theater_roster.ini`.
6. Update validator + tests (`TC-S01`–`TC-S12`), `Campaign-Design.md` (M10 KJ-100A exception), `Campaign-Reference.md` + `README.md` (Workshop `3438479626`), `Tasks.md`.
7. Run `python validate_pacific_shield.py` and `python -m unittest discover -s tests -v` until 0 errors.
8. Fresh-save playtests `TC-R01`–`TC-R08`; promote `[RUNTIME]` notes.

---

## 15. Explicit Non-Goals

- Not converting Missions 1–9 to carrier battles.
- Not disabling Kuznetsov's flight deck at `t=0` / not using a `CivilianRoute` deck fallback (D3).
- Not nerfing Red so a no-carrier player has an easy finale (D5).
- Not boosting Mission 10 Kadena prep / Air Tasking beyond other surface missions (D8).
- Not using `wp_takr_kiev` / `wp_yak-38` under a silent 2005 date exception.
- Not stacking a 9-ship PLAN screen on top of the Soviet CVBG (rejected Option C).
- Not claiming runtime AI flight-deck behavior verified before playtest.
- Not editing or redistributing Workshop package files (`3438479626` / `3790775879`).

---

## 16. Summary OOB Snapshot (Post-Change Target)

| Category | Mission 10 Target |
|---|---|
| Soviet surface (5, required) | `ru_cv_kuznetsov` V1 (`ExcludeFromAIRadarRoutine=True`), `wp_rkr_slava` V1 & V2 (V2 rearmost), `wp_bpk_udaloy` V2, `wp_em_sovremenny` V6 (picket surface-search) |
| PLAN surface | None |
| Submarines (3, required) | `plan_ssn_han` V3, `wp_ssn_victor3_imp` V4, `wp_ss_kilo` V10 |
| Carrier Su-33 (AI deck `t=0`) | **18 total = 2 flying CAP + 16 hangar** (`Squadron1,10` + `Squadron2,6`); mixed AA + `AntiShipHeavy` ready-ups; `SovietAdvancedASM 6/6`, `AirTorpedo 80/80`; CAP loops `>= 95 NM` from deployment |
| Carrier / screen Ka-27 | `8×` hangar on Kuznetsov; `2×` pre-placed ASW airborne (Udaloy + Kuznetsov `HomeBase`) |
| PLAN airfield & `CivilianRoute`s | Removed (`NumberOfCivilianRoutes=0`) |
| Player air support | Same as other surface missions (Kadena prep 2/2 + CAP/Recon Air Tasking); own carrier if purchased |
| Coastal land (4, optional) | `1× wp_cross_slot`, `2× wp_asc_rubezh`, `1× wp_sa-8_launcher` |
| Final mission flag | `TaskForceModeFinalMission=True` |

This document is the implementation contract for the follow-up authoring branch.
