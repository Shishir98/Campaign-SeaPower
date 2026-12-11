# Mission 10 Soviet Kuznetsov CVBG Plan

**Status:** Design plan only (no mission INI changes in this branch).  
**Decisions locked:** Option B finale highlight; `ru_cv_kuznetsov`; escort mix includes Sovremenny.  
**Date authored:** 12 Dec 2026 (Asia/Calcutta).  
**Skills used:** `sea-power-mission-author`, `sea-power-mission-ini`, `sea-power-unit-auditor`, `sea-power-terrain-placement`, `sea-power-briefing-polish`, `sea-power-playtest-triage`, `sea-power-linear-campaign` (+ all three reference files).

---

## 1. Goal

Rewrite Mission 10 (`10. Pacific Shield`) so the climax is a free-steaming **Soviet carrier battle group**, not a PLAN-heavy multi-arc surface fight.

**Highlight force (required kills):**

| Role | Unit ID | Variant | Count | Notes |
|---|---|---|---:|---|
| Carrier / flag | `ru_cv_kuznetsov` | `Variant1` (or `Variant2` if audit prefers) | 1 | Workshop `3438479626`; 2005 in range |
| Heavy ASuW / AA | `wp_rkr_slava` | `Variant1` + `Variant2` | 2 | Base game; one must be rearmost in Rear group |
| ASW screen | `wp_bpk_udaloy` | `Variant2` (current campaign standard) | 1 | Base game; Ka-27 home |
| ASuW screen | `wp_em_sovremenny` | `Variant6` (current campaign standard) | 1 | Base game; FirstContact with Udaloy |

**Surface total:** 5 hostile ships (down from 12).  
**No PLAN surface ships** in Mission 10. Carrier group is the only hostile surface OOB.

---

## 2. Current Mission 10 baseline (what we replace)

Source of truth today:

- Mission INI: [`campaigns/pacific-shield/missions/10 Pacific Shield.ini`](../campaigns/pacific-shield/missions/10%20Pacific%20Shield.ini)
- Briefing: [`campaigns/pacific-shield/missions/10 Pacific Shield_briefing/BriefingText_en.xml`](../campaigns/pacific-shield/missions/10%20Pacific%20Shield_briefing/BriefingText_en.xml)
- Campaign entry: `[Mission10]` in [`campaigns/pacific-shield/campaign.ini`](../campaigns/pacific-shield/campaign.ini)
- Groups: `[Mission10]` in [`campaigns/pacific-shield/surface_tactical_groups.ini`](../campaigns/pacific-shield/surface_tactical_groups.ini)

Current Red surface: 9 PLAN + 1 Udaloy + 1 Sovremenny + 1 Slava.  
Enemy air: Zhejiang `airfield_small_1` + 7 `CivilianRoute` PLAN waves; KJ-100A AEW; Ka-27 / Ka-28 / Z-9C.  
Victory: all 12 surface + all 3 subs.  
`TaskForceModeFinalMission=True` already set — keep.

---

## 3. Pacific Strike '85 reference (online + player reports)

Official Pacific Strike ’85 Mission 10 is **“Strike on Manila”**:

- Target is **Kiev**, immobilized in Manila Bay by an engine casualty.
- Player raids the harbor and sinks her at her moorings.
- Escorts matter: player reports emphasize a deadly **Udaloy** screen, Kiev air-wing emissions spoofing HARMs, and dense AA around the carrier group.
- Mission 5 (“Strike on the Monster”) is the other capital-ship reference: **Kirov + Udaloy + Kara**, won by large missile salvos under jamming — not by delicate single-missile shots.

**What we deliberately do differently**

| Pacific Strike ’85 M10 | Pacific Shield M10 (this plan) |
|---|---|
| 1985 Kiev | 2005 Kuznetsov (`ru_cv_kuznetsov`) |
| Immobilized harbor raid | Free-steaming CVBG with routes |
| Player surface TF vs tied-down carrier | TF Mode player force vs active air wing |
| Yak-38 era air ops (player-reported) | Su-33 + Ka-27 mixed CAP / ASuW / ASW |
| Kiev out of service by 1993 in our inventory | Kuznetsov Workshop hull in 2005 date screen |

**What we reuse as design lessons**

1. Carrier + **Udaloy** is the hard AA/ASW shell; do not under-escort the carrier.
2. Slava / Sovremenny provide long- and mid-range ASuW punch (Slava SS-N-12 ~300 nm file max; Sovremenny SS-N-22 ~50 nm).
3. Air-wing emissions and CAP matter; the fight is not “just shoot the hull.”
4. Keep mission completable in roughly one play session; Pacific Strike authors aimed ~1–2 hours.

Engine authoring references (Mission Creation Community Guide / Flight Deck notes):

- `CustomAirGroup=True` overwrites default deck inventory; unsupported types are ignored; counts clamp to hangar capacity.
- Omit `FlightDeckAIDisabled` so AI auto-launches CAP / AEW / attack packages from the deck.
- Use `FlightDeckAIDisabled=True` + `CivilianRoute` only when you need fully scripted orbits/loadouts.
- Prep times require `FlightDeck_ReadyUpTaskN=aircraft,squadron,loadout,count,seconds` so routes/AI are not stuck waiting to ready.
- Ships with ASW helos default-ready one ASW helo unless suppressed.

---

## 4. Target narrative (Option B)

**Premise:** Alternate-history Soviet Pacific Fleet CVBG enters the East China Sea for the decisive engagement. Chinese coastal batteries and a thin undersea barrier support from shore, but the **Kuznetsov group is the objective**.

**Player job:** Find, attrit air cover, and sink the five-ship Soviet CVBG plus the three-sub barrier while surviving carrier aviation and coastal fires.

**Tone shift from current M10:** From “PLAN multi-arc surface melee with Soviet rear” to “carrier hunt under Soviet CAP and SS-N-12 umbrella.”

---

## 5. Surface order of battle and tactical groups

### 5.1 Hulls and stations

| Section (proposed) | Type | Variant | Nation | Station | Sensors |
|---|---|---|---|---|---|
| `Taskforce2Vessel1` | `ru_cv_kuznetsov` | V1 | Soviet | Rear / CVBG core | `RadarsActive=False` start; intermittent AirSearch later if needed |
| `Taskforce2Vessel2` | `wp_rkr_slava` | V1 | Soviet | Rear | EMCON; no forward radar spam |
| `Taskforce2Vessel3` | `wp_rkr_slava` | V2 | Soviet | Rear **rearmost** | EMCON; long-range SS-N-12 threat |
| `Taskforce2Vessel4` | `wp_bpk_udaloy` | V2 | Soviet | FirstContact | Sonar/Towed cycle via `/SetSensors` |
| `Taskforce2Vessel5` | `wp_em_sovremenny` | V6 | Soviet | FirstContact | Sonar cycle; ASuW picket |

Renumbering is intentional: drop all PLAN `Taskforce2Vessel*` entries. Update `[Mission] NumberOfTaskforce2Vessels=5`.

### 5.2 `surface_tactical_groups.ini` `[Mission10]`

Campaign rule: every hostile surface ship in a **2–4 ship** group; echelons from player anchor: FirstContact ≥ 85 NM, SecondEchelon ≥ 110 NM, Rear ≥ 150 NM; Slava rearmost in its Rear group.

Proposed:

```ini
[Mission10]
RearMaxNm=205
Group1=FirstContact|Soviet ASW/ASuW screen|Taskforce2Vessel4,Taskforce2Vessel5
Group2=Rear|Kuznetsov CVBG core|Taskforce2Vessel1,Taskforce2Vessel2,Taskforce2Vessel3
```

- Udaloy + Sovremenny lead (≥ 85 NM), own approach axis, ≥ 10 NM route travel.
- Kuznetsov + both Slavas in Rear (≥ 150 NM); **Vessel3 (Slava V2) physically rearmost** in that group.
- Optional cohesion: keep CVBG Rear group tight (formation spacing ~1–2 NM) so the carrier never fights alone (Pacific Strike lesson).

### 5.3 Placement / terrain

Follow `sea-power-terrain-placement`:

- Surface starts/routes: low-res ≥ 10 NM from land-cell centers, ≥ 50 m depth; high-res ≥ 6 NM / ≥ 40 m.
- Keep CVBG in open East China Sea water east of Zhejiang; do not park Kuznetsov inside coastal clutter.
- Player anchor (`Taskforce1Vessel1`) ≥ 10 NM shore.
- Re-run `python validate_pacific_shield.py` after every coordinate edit.

Operating area can remain map center `29.7N, 122.55E` unless open-water clearance forces a slight eastward shift of the Rear group.

---

## 6. Air wing, auto-launch, patrols, sensors

### 6.1 Design choice (concrete)

Use a **hybrid** that satisfies “auto launch” + “proper patrols with sensors”:

1. **`CustomAirGroup=True` on Kuznetsov** with a full mixed wing.
2. **Omit `FlightDeckAIDisabled`** so Flight Deck AI auto-launches CAP / AEW-style / attack aircraft (Mission Creation Guide behavior).
3. **`FlightDeck_ReadyUpTasks`** so CAP and AntiShip loads are ready at mission start (prep-time patches otherwise delay first launches).
4. **Supplement with scripted presence:**
   - 2× pre-placed airborne `wp_su-33` CAP on closed `|Loop` orbits, `RadarsActive=True`, altitudes ~12,000–20,000 ft, HomeBase = Kuznetsov.
   - 2× `wp_ka-27` ASW loops (one `HomeBase=Udaloy`, one `HomeBase=Kuznetsov`) with sonobuoy `AttackAtWaypoint` pattern matching current M10 Ka-27 style.
5. **Optional `CivilianRoute` ASuW packages** from Kuznetsov (`SpawnFrom=Taskforce2Vessel1`) for staggered AntiShipHeavy waves if AI strike tempo is too passive in playtest. Prefer AI-first; add routes only if needed.

If runtime shows AI + CivilianRoute fighting over the same ready pool, fall back to `FlightDeckAIDisabled=True` and fully script CAP + ASuW via CivilianRoutes + ReadyUpTasks (same wing, same sensors, less “organic” recovery).

### 6.2 Proposed CustomAirGroup (inventory-backed)

Workshop carrier package `3438479626` provides `ru_cv_kuznetsov` and `wp_su-33` (loadouts include `AirToAir`, `AirToAirLongRange`, `Strike`, `AntiShipHeavy`, `CAS`).  
`wp_ka-27` remains base-game / already used M3–10.

```ini
[Taskforce2Vessel1]
Type=ru_cv_kuznetsov
VariantReference=Variant1
Nation=Soviet
CustomAirGroup=True
; FlightDeckAIDisabled intentionally omitted — AI auto ops ON
wp_su-33=Squadron1,12|Squadron2,6
wp_ka-27=Squadron1,8
FlightDeck_ReadyUpTasks=3
FlightDeck_ReadyUpTask1=wp_su-33,Squadron1,AirToAirLongRange,4,600
FlightDeck_ReadyUpTask2=wp_su-33,Squadron2,AntiShipHeavy,4,1200
FlightDeck_ReadyUpTask3=wp_ka-27,Squadron1,ASW,2,300
FlightDeck_AmmoCapacity=1000000/1000000
; Accountable categories to be filled after unit-file audit of Su-33 / Ka-27 stores
```

**Role mix**

| Role | Airframe | Loadout | How it gets airborne |
|---|---|---|---|
| Fleet CAP / AA | Su-33 | `AirToAir` / `AirToAirLongRange` | AI auto + 2 pre-placed radar-on orbits |
| Anti-ship | Su-33 | `AntiShipHeavy` | AI auto + optional CivilianRoute waves |
| ASW / screen | Ka-27 | `ASW` | Pre-placed loops + deck ready ASW |

Do **not** use post-2005 `wp_su-33m` / `wp_mig-29kr`. Optional later add: `wp_mig-29k` (1991+, Workshop `3838296454`) only after confirming Kuznetsov accepts it and package load order is documented — **not required for v1**.

### 6.3 CAP / AEW sensor posture

- Pre-placed Su-33 CAP: `RadarsActive=True` (airborne search presence).
- Carrier and escorts: start `RadarsActive=False` (campaign EMCON invariant).
- FirstContact Udaloy/Sovremenny: waypoint `/SetSensors` sonar (and towed on Udaloy) cycles; optional intermittent `SurfaceSearch_On` if detection pacing needs a forward picket sweep.
- Drop Mission 10 PLAN KJ-100A **or** keep one distant Chinese KJ-100A as thin allied-to-Red cueing — **default: remove KJ-100A** so Soviet carrier aviation owns the air picture. Update validator AWACS-umbrella rules for M10 accordingly.

### 6.4 Remove PLAN air competition

To keep the carrier the highlight:

- Remove Zhejiang PLAN `airfield_small_1` CustomAirGroup stock and all 7 PLAN `CivilianRoute` sections.
- Remove PLAN Ka-28 / Z-9C (no PLAN FlightDeck hosts).
- Keep thin coastal land tier (see §7) without an enemy airfield, **or** keep airfield as a non-launching facility only — **default: remove enemy airfield** from M10.

---

## 7. Submarines, coastal remnant, neutrals

### 7.1 Submarines (keep three-sub barrier)

Retain required kills:

| Sub | Variant | Role |
|---|---|---|
| `plan_ssn_han` | V3 | Chinese SSN remnant |
| `wp_ssn_victor3_imp` | V4 | Soviet SSN with towed cycles |
| `wp_ss_kilo` | V10 | Soviet SSK stealth telegraph |

Placement: 40–60 NM from surface deployment rectangle edge; closed `|Loop` patrols; EMCON + hardware-matched sensor cycles (existing M10 pattern).

Rationale: Option B removes PLAN surface, but a thin Chinese undersea presence preserves coalition ASW pressure and campaign continuity.

### 7.2 Coastal remnant (thin)

Keep a **reduced** Zhejiang coastal tier so geography still matters, without stealing the carrier spotlight:

**Default thin set (4 land units):**

- 1× Cross Slot radar  
- 2× Rubezh ASHM proxy  
- 1× SA-8 SHORAD proxy  

Remove: second Cross Slot, third Rubezh, SA-2 proxy, PLAN airfield (per §6.4).  
Update `COASTAL_DEFENSE_EXPECTATIONS` in `validate_pacific_shield.py` and Campaign-Design coastal tables.  
Land units remain **optional** kills.

### 7.3 Neutrals / biologics

Keep neutral traffic and whale biologics unless validator/map crowding forces a trim. Not required kills.

---

## 8. Victory, triggers, campaign.ini copy

### 8.1 Victory conditions

- Destroy **all 5** hostile surface ships (CVBG).
- Destroy **all 3** hostile submarines.
- At least one player vessel survives.
- Enemy aircraft and land units optional.

Update Trigger2 unit lists from 12 vessels → 5 vessels; keep defeat-on-no-player-vessels.

### 8.2 Player-facing text (triple sync — briefing skill)

Update all three in lockstep:

1. `campaign.ini` `[Mission10]` `Description_en` / `MissionIntro_en`
2. Mission INI `[Language_en]` `Description`, `Taskforce1StartMessage`, `Objective_*`
3. `BriefingText_en.xml` Enemy OOB / Mission / Remarks

Copy themes:

- Date remains **10 November 2005**.
- Enemy is the **Soviet Kuznetsov CVBG** (carrier, two Slavas, Udaloy, Sovremenny) with Su-33 / Ka-27 air wing and a three-sub barrier.
- Chinese contribution is **coastal batteries + Han SSN**, not a PLAN surface screen.
- Victory text: campaign complete when CVBG + subs are destroyed.

---

## 9. Files to change (implementation checklist)

| File | Change |
|---|---|
| `campaigns/pacific-shield/missions/10 Pacific Shield.ini` | Replace surface OOB; CustomAirGroup; helos/aircraft; routes; triggers; counts; Language_en |
| `.../10 Pacific Shield_briefing/BriefingText_en.xml` | New OOB / mission text |
| `campaigns/pacific-shield/campaign.ini` | Mission10 descriptions / intro |
| `campaigns/pacific-shield/surface_tactical_groups.ini` | Two-group CVBG layout |
| `campaigns/pacific-shield/enemy_theater_roster.ini` | M10 surface/air lists → Kuznetsov wing |
| `Documents/Campaign-Design.md` | Mission 10 sheet + force table |
| `Documents/Campaign-Reference.md` | Add Workshop `3438479626`; document Su-33/Kuznetsov evidence labels |
| `Documents/Tasks.md` | Track CVBG implementation + playtest |
| `validate_pacific_shield.py` | M10 vessel/helo/air expectations; Slava rear; AWACS rules; coastal expectations |
| `tests/test_pacific_shield_validation.py` | Update fixtures for M10 counts/groups |

Do **not** change Missions 1–9 Soviet escalation (Udaloy from M3, Slava from M8) except narrative foreshadowing in M9 briefing if desired later.

---

## 10. Unit audit gates (before authoring)

Per `sea-power-unit-auditor`:

1. Confirm `ru_cv_kuznetsov` Variant1/2 hangar capacity and accepted aircraft IDs from Workshop definition.
2. Confirm `wp_su-33` squadron IDs and loadout names match ReadyUpTask / CivilianRoute strings.
3. Confirm magazines / accountable ammo categories for Su-33 AntiShipHeavy and AirToAirLongRange.
4. Confirm Udaloy V2 and Sovremenny V6 still 2005-in-range (already used).
5. Confirm Slava V1 + V2 both 2005-in-range (yes in inventory).
6. Document Workshop dependency `3438479626` (and any transitive packs) in Campaign-Reference; do not claim load-order proof without runtime.
7. Reject Kiev (`wp_takr_kiev`, service ends 1993) for this 2005 mission.

---

## 11. Validator / test expectations to rewrite

Hard-coded M10 assumptions that will break:

- 12 hostile vessels; PLAN hull set; 4 tactical groups including southern 053H3 arc.
- Helo expectation `{wp_ka-27:1, plan_ka-28:1, plan_z-9c:1}` → e.g. `{wp_ka-27:2}` (or more if deck-launched only).
- Airbase stock `8 J-7C / 4 H-6D / 4 J-10A` and 7 CivilianRoutes → remove or replace with carrier routes.
- KJ-100A rear-umbrella checks tied to PLAN rear groups → retarget to Kuznetsov Rear group **or** disable M10 AWACS requirement.
- Victory trigger ship enumeration.
- `enemy_theater_roster.ini` agreement checks.

Acceptance for this plan’s later implementation branch:

```bash
python validate_pacific_shield.py
python -m unittest discover -s tests -v
```

Static pass is required; runtime CAP/AI launch remains `[UNKNOWN]` until playtest.

---

## 12. Playtest triage plan (after implementation)

Per `sea-power-playtest-triage`, fresh campaign save:

1. Kuznetsov appears with CustomAirGroup counts; Su-33 / Ka-27 present on Flight Deck.
2. Auto-launch: CAP gets airborne without player action; ReadyUpTasks not stuck.
3. Pre-placed CAP shows radar emissions; ASW Ka-27 loops and returns to HomeBase.
4. EMCON: ships start silent; Udaloy sonar/towed cycles fire on waypoints.
5. Victory requires all 5 surface + 3 subs; sinking only the carrier is insufficient.
6. Difficulty: without a player carrier, mission still completable (campaign rule); with player carrier, not trivial.
7. Workshop missing: mission fails clearly — document required package.

Promote findings to `[RUNTIME]` in Campaign-Reference only after observation.

---

## 13. Linear / TF Mode implications

- Keep `TaskForceModeFinalMission=True`.
- Keep Generated/Replaced player force rules unchanged unless balance requires more starting points for M10.
- Carrier kill does not need a special story-variable unless a post-mission victory event is added later.
- No `campaign_formations.ini` dynamic enemy generation required — M10 stays fully authored.
- Persistence: Kuznetsov is Mission-10-only; no CampaignTag carry-in from earlier missions.

---

## 14. Implementation sequence (next branch after this plan)

1. Unit-audit Kuznetsov / Su-33 definition files and record Workshop deps.  
2. Rewrite M10 surface OOB + tactical groups + EMCON routes.  
3. Author CustomAirGroup + ReadyUpTasks + pre-placed CAP/ASW.  
4. Strip PLAN airfield routes / PLAN surface / excess coastal.  
5. Retarget victory triggers and `[Mission]` counts.  
6. Sync campaign.ini + Language_en + BriefingText_en.xml.  
7. Update validator, unit tests, Design/Reference/Tasks docs.  
8. Static validate; then user playtest for AI launch/sensors/balance.

---

## 15. Explicit non-goals (this plan)

- Not converting Missions 1–9 to carrier battles.
- Not using Kiev / Yak-38 (Pacific Strike M10 hull) under a silent date exception.
- Not stacking a full PLAN 9-ship screen on top of the CVBG (rejected Option C).
- Not claiming runtime AI flight-deck behavior verified before playtest.
- Not editing or redistributing Workshop package files.

---

## 16. Summary OOB snapshot (post-change target)

| Category | Mission 10 target |
|---|---|
| Soviet surface | Kuznetsov, Slava×2, Udaloy, Sovremenny |
| PLAN surface | none |
| Subs | Han + Victor III Imp + Kilo (all required) |
| Carrier air | Su-33 CAP/ASuW (CustomAirGroup + AI auto + radar-on CAP orbits) |
| Helos | Ka-27 ASW (Udaloy + Kuznetsov) |
| PLAN airfield waves | removed |
| Coastal | thin remnant (radar / Rubezh / SA-8) |
| Final mission flag | yes |

This document is the implementation contract for the follow-up authoring branch.
