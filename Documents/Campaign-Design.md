# Pacific Shield Campaign Design

Evidence labels: `[DOCUMENTED]` historical or repository fact; `[ASSESSMENT]` reasoned design; `[GAMEPLAY]` supported by a mission/engine pattern but not runtime-proven; `[UNKNOWN]` not verified.

## Balance and terrain update

The Type 052B remains in the fixed enemy order of battle for Missions 1–9, where its job and position vary by mission (rear picket in Mission 1, FirstContact only in Missions 5 and 7, and SecondEchelon in the other missions); **Mission 10 is the explicit surface-mission exception** with no PLAN surface screen, no Type 052B, and no KJ-100A AWACS, fielding instead a five-ship Soviet Kuznetsov carrier battle group. Every hostile surface ship belongs to one 2-4 ship tactical group described in `campaigns/pacific-shield/surface_tactical_groups.ini`; the mission INIs remain authoritative for vessel positions, routes and hulls. The validator checks exact group membership/cohesion and distance from the player fleet anchor: FirstContact at least 85 nm, SecondEchelon at least 110 nm, and Rear at least 150 nm. Per-mission upper bounds account for map scale. Each group has its own approach label and must travel at least 10 nm; one static picket is allowed. The Slava is assigned to Rear and remains rearmost within its group. This creates distinct opening contacts without changing ship counts, types, variants or mission IDs.

| Mission | First contact | Other echelons |
|---|---|---|
| 1 | Two 053H3 frigates, coastal transit | 053H3 + 052B rear picket |
| 2 | Two Jianghu II + 053H3, Fujian approach | Three-ship 052B northern flank |
| 3 | Udaloy + two Jianghu II, ASW screen | 052B/054 shore axis; Sovremenny transit axis |
| 4 | Udaloy/Sovremenny/Jianghu II crossing column | 052B shore-side cutoff |
| 5 | Two 053H3 lead, 052B trails | Soviet transit reserve |
| 6 | Jianghu II + 053H3 coastal lure | 052B anvil; Soviet transit reserve |
| 7 | 052B bow crossing with two 053H3 | Soviet trailing axis; Jianghu rear transit |
| 8 | Sovremenny + Jianghu II, western approach | 052B southern axis; Slava rear group |
| 9 | Udaloy + 053H3, northern transit arm | 052B southern pincer; Slava rearguard |
| 10 | Udaloy + Sovremenny, Soviet ASW/ASuW screen | Kuznetsov CVBG core (Admiral Kuznetsov + two Slava cruisers, Variant2 rearmost) |

The campaign validator checks exact hostile-ship membership, group size/cohesion, echelon bands and route travel. These checks describe authored starting positions; moving formations, detection and weapons behavior remain unverified in game. Surface ships retain their configured weapon ranges: Type 053H3 and Type 054 YJ-83 up to 85 nm, Sovremenny SS-N-22 up to 50 nm, Jianghu II HY-1/SY-1A up to 23.6 nm, Kuznetsov SS-N-19 (`BlockedByFlightDeck=True`) and Slava SS-N-12 up to 300 nm. The Kuznetsov CVBG combines organic Su-33 aviation with long-range cruise missiles, while the Udaloy provides ASW capability. File maxima do not guarantee detection, identification, cueing or engagement.

Hostile submarines in surface missions (Missions 2, 4–6, and 8–10) remain 40-60 nm from the nearest surface-deployment rectangle edge and run closed `|Loop` patrol routes with phased sensor cycling (`Sonar_On/Off`, `SurfaceSearch_On/Off`, and hardware-matched `Towed_On/Off` on `wp_ssn_victor3_imp`), while submarine-only side missions (Missions 3 and 7) use an 18-32 nm tactical band. Hostile land units retain their 100 nm minimum clearance (65 nm in sub-only side missions) and the existing coastal-weapon range check. Surface deployment rectangles (`Zone_Deployment`) measure 32-40 nm per side depending on local terrain and allow `Vessel,Submarine,Helicopter,Aircraft,Land` (matching `pacific-strike-task-force`), while every surface mission also provides a discrete forward `28-32 nm` submarine-only `Sub Patrol Box` (`Zone_SubmarineDeployment`, `AllowedUnitTypes=Submarine`, visible on both `CampaignMap` and `BriefingMap`) screened for deep water (`<= -35 m`), `>= 10 nm` shore clearance, and `>= 18 nm` hostile clearance; submarine-only Missions 3 and 7 use a single `24×24 nm` tactical `Zone_SubmarineDeployment`. Deployment-zone restrictions remain disabled. The engine's handling of multiple typed deployment zones, actual placement bounds, and water-only placement remains unverified and needs an in-game playtest. The U.S. surface force approaches the action from offshore; the longer surface transit can require time compression.

Missions 3-7 add two Soviet-aligned ships as required targets (one in sub-only Mission 3); Missions 8-9 add three, including a Slava-class cruiser; Mission 10 culminates in a five-ship Soviet Kuznetsov CVBG (`ru_cv_kuznetsov` Variant1, two `wp_rkr_slava` cruisers, `wp_bpk_udaloy` Variant2, `wp_em_sovremenny` Variant6), alongside Soviet submarines (`wp_ss_kilo`, `wp_ssn_victor3_imp`) and shipborne `wp_ka-27` ASW helicopters from Mission 3 onward. This is an alternate-history 2005 force using variants whose installed service-date ranges include 2005; it is not a claim that the Soviet Union existed in 2005 or that these ships were historically deployed together. No Kirov variant in the local inventory meets that date.

Surface Missions 1, 2, 4–6, 8, and 9 each include one active, finite-fuel KJ-100A reconnaissance patrol starting on an inbound transit leg 95-260 nm from the recommended deployment rectangle before entering a rear loop 95-185 nm from the deployment rectangle, hosted under an existing deeper enemy surface group or coastal HQ-2/SA-2 air-defense umbrella. **Mission 10 is the explicit surface-mission exception (no KJ-100A AWACS and no Type 052B):** instead, *Admiral Kuznetsov* runs autonomous Flight Deck AI from `t=0` (`CustomAirGroup=True`, `ExcludeFromAIRadarRoutine=True`, `NumberOfCivilianRoutes=0`) with 18 total Su-33 fighters (2 pre-placed airborne `AirToAir` CAP orbits held `>= 95 nm` from `Zone_Deployment` plus 16 in hangar with mixed `AirToAirLongRange` and `AntiShipHeavy` ready-up tasks) and 8 hangar Ka-27s alongside 2 pre-placed Ka-27 ASW helicopters. Patrol altitudes (7,500-14,000 ft) on KJ-100A missions are matched to standoff distance so the KJ-100A remains beyond the shipboard fire-control radar horizon from the player fleet anchor on transit and loop while keeping the forward battle space within airborne surveillance reach. All hostile surface ships and submarines start in EMCON (`RadarsActive=False`), relying on airborne and coastal-radar datalink cueing while selected forward surface pickets intermittently sweep using waypoint `/SetSensors,SurfaceSearch_On` and `/SetSensors,AirSearch_Off,SurfaceSearch_Off` commands, and designated ASW surface escorts cycle active sonar (`Sonar_On/Off`) and towed arrays (`Towed_On/Off` on towed-capable hulls) alongside shipborne ASW helicopter patrols (`wp_ka-27`, `plan_ka-28`) in Missions 2–10. Attack packages remain finite and timed in Missions 1–9. In Missions 4–6 and 9, combat aircraft launch from a China-variant `airfield_small_1` enemy airbase co-located under that mission's coastal SA-8/SA-2 umbrella via military `CivilianRoute` sections (Sea Power's scripted spawn API — not civilian airliners). NeutralAircraft are unchanged. Routes launch in groups of at least two with staggered `StartTime` values; H-6D `AntiShip` waves keep fighter cover. Missions 1-2 and 8 (defensive Kadena) keep staged airborne combat aircraft and have no enemy airfield; Mission 7 keeps `wp_tu-142m` airborne because `Size=VeryLarge` exceeds small-airfield limits; Mission 10 removes the PLAN airfield in favor of Kuznetsov's autonomous flight deck. The KJ-100A in Missions 1–9 remains a pre-placed on-station AWACS patrol rather than an airfield launch. J-7C groups range from four to six aircraft in Missions 1–9; H-6D bombers appear in Missions 4, 6, 8, and 9; PLAAF J-10As appear in Missions 8–9. Type 052B placement changes by mission in Missions 1–9 and is not needed to host the KJ-100A. Detection, cueing, takeoff/recovery, carrier Flight Deck AI and AI air-defense behavior remain unverified in game.

Every mission requires destruction of every hostile surface ship and every hostile submarine (present in Missions 2–10). In escort missions, a surviving player surface ship must also reach its marked destination; arrival and kills can occur in either order. The neutral merchant or auxiliary is optional traffic; its loss no longer causes defeat. Neutral underwater wildlife (`bio_fin_whale`, `bio_humpback_whale`, `bio_blue_whale`) is placed across all ten missions as realistic passive-sonar clutter. Mission 2 requests identification of the merchant at the start. Victory-trigger behavior remains unverified in game.

All eight surface missions (M1–M2, M4–M6, M8–M10) configure a friendly airfield for player airbase preparation (`CampaignTag=airfield_small_1_Variant1_05` with 4 accountable ammo categories): Clark in Missions 1 and 6, Tsuiki in Mission 4, and Kadena in Missions 2, 5, 8, 9, and 10 (Missions 3 and 7 are submarine-only with no friendly airwing). Clark and Tsuiki are assumed coalition-access sites in this fictional scenario, not claims of U.S. ownership. Aircraft must be available to the player, and distance may limit their usefulness; preparation, launch and recovery are unverified. Missions 2, 4–6, and 8–10 also offer pre-mission Air Tasking for one Recon flight (1 aircraft) and one CAP flight (2 fighters) using the existing player airwing. Both CAP mission entries bind to `TaskForceModeAirTaskingSlot=1` (matching `pacific-strike-task-force`; in-game playtesting should confirm both CAP fighters spawn under `Slot=1` vs the Dec 2026 guide's `Slot=1`/`Slot=2` convention) and accept `AirToAir/AirToAirLongRange/AirToAirIntercept` loadouts; the Recon slot (`Slot=1`) accepts `Recon/AEW/ASW/EW` loadouts so rostered P-3C, E-2C, S-3A and EA-6B squadrons can be assigned. Their authored starts are offset 15-55 nm (about 25-40 nm) forward/flank of the player fleet anchor with `RadarsActive=False` so opening airborne patrols start silent and do not pinpoint the surface flagship at `t=0`. The game has not been used to confirm it honors these mission-file positions when assigning aircraft.

Campaign maps and briefing maps both show the operating area, surface deployment zone (`Zone_Deployment`), forward tactical submarine patrol box (`Zone_SubmarineDeployment`, labeled `Sub Patrol Box` on surface missions), essential objective markers, one broad area of estimated enemy surface activity, and hostile `UnitIcon` threat markers for submarine (`?`) and shipborne ASW helicopter (`ASW Helo (?)`) contacts across Missions 2–10. Briefing maps additionally show point-only friendly airbase/facility references. Sensor and weapon range circles, AWACS patrol areas, and air approach arrows are not drawn on either map. All surface-vessel starts, waypoint legs, and patrol loops are screened at 0.25 NM intervals against both the installed 0.05-degree low-resolution terrain raster (at least 10 NM clearance from land-cell centers and a 50 m minimum water depth) and Sea Power's 0.5-NM (`1/120-degree`) high-resolution `.lz4` terrain tiles (at least 6 NM clearance from high-resolution land cells, 10 NM for the player fleet anchor, and 40 m water depth), and both deployment rectangles (`Zone_Deployment` and `Zone_SubmarineDeployment`) are likewise checked for deep water (`<= -35 m`) and at least 10 NM shore clearance in both rasters. Static raster checks cannot capture autonomous combat maneuvering or replace in-game review of deployment, sonar, airbase, weapon or balance behavior. The Sovremenny ships in Missions 9 and 10 have the installed `Start_ECM` defensive jammer; its activation and effectiveness are unverified, and it is not an offensive stand-off jammer. No historically unverified dedicated jammer aircraft has been added.

## Campaign timeline

| # | Date / time | Area | Escalation and operation |
|---|---|---|---|
| 1 | 3 Oct 2005, 1400 mission time | Hainan coastal approaches, 19.1N 111.4E | Investigate PLAN interceptions with one notional coastal-surveillance radar. |
| 2 | 8 Oct 2005, 1400 mission time | Taiwan Strait near Fujian, 24.5N 119.4E | Reach the destination and defeat six PLAN raiders; merchant traffic is optional. |
| 3 | 12 Oct 2005, 1400 mission time | Zhejiang coastal approaches, 29.8N 122.9E | Optional submarine-only ambush (easier): destroy both hostile surface ships and the escorting Kilo submarine amid ASW helicopter cover and whale pods. |
| 4 | 16 Oct 2005, 1200 mission time | Yellow Sea near Qingdao, 36.0N 121.0E | Reach the corridor exit and destroy all seven hostile surface ships; the transport is optional. |
| 5 | 20 Oct 2005, 1000 mission time | Zhoushan approaches, East China Sea, 30.0N 122.55E | Defeat six hostile surface ships and a forward Kilo submarine near a layered coastal-defence group protecting a PLAN airfield. |
| 6 | 24 Oct 2005, 1400 mission time | Qiongzhou approaches near Haikou, 20.075N 110.875E | Reach the corridor exit and destroy all seven hostile surface ships and the forward Han submarine; merchant traffic is optional. |
| 7 | 28 Oct 2005, 0800 mission time | Eastern Yellow Sea approaches off Shandong; tactical center 36.12N 121.05E | Optional high-threat submarine-only intercept (harder): destroy all three hostile surface ships and both escorting submarines under airfield-launched ASW air and sonar pressure. |
| 8 | 1 Nov 2005, 1300 mission time | Kadena and southern Ryukyu approaches, 26.35N 127.2E | Defend Kadena while hostile surface groups and two forward submarines (Han and Kilo) approach across the island-chain operating area. |
| 9 | 5 Nov 2005, 0600 mission time | Taiwan east-coast and Ryukyu approaches; operating-area center 26.4N 121.718E | Escort coalition shipping through a broad north-south transit area and destroy all eight hostile surface ships and both forward submarines (Han and Victor III); mainland land units are background context. |
| 10 | 10 Nov 2005, 1400 mission time | Zhejiang approaches, wide East China Sea operating area, 29.7N 122.55E | Defeat a five-ship Soviet Pacific Fleet Kuznetsov carrier battle group (Admiral Kuznetsov, two Slava cruisers, Udaloy, Sovremenny) and all three hostile submarines (Han, Victor III and Kilo) under active Su-33 carrier aviation and a thin Chinese coastal tier; aircraft and coastal kills are optional. |

No mission teleports units. Dates leave time for trackable transit and refit, but exact player task-group basing and readiness remain [UNKNOWN] until save/reload behavior is tested. Player assets survive through the campaign; retained losses and ammunition are game-persistent only after runtime confirmation.

Missions 6-10 now use distinct late-campaign settings: the Qiongzhou corridor, an expanded eastern Yellow Sea intercept, Kadena and the southern Ryukyu approaches, an offshore Taiwan-to-Ryukyu transit, and a broad East China Sea finale. Their briefing-map operating and contact areas use different sizes and bearings to show the intended routes and approach axes. These graphics are planning aids, not engine-enforced boundaries.

The authored mission difficulty ratings are 3/5 for Missions 1-2, 4/5 for Missions 3-8, and 5/5 for Missions 9-10; campaign rating is 4/5. These file-level ratings and increased late-campaign threat profiles are intended to raise pressure, but actual balance and star display remain [UNKNOWN] until play-tested.

## Configured Task Force economy

These are the values currently authored in `campaigns/pacific-shield/campaign.ini`; they are not a runtime balance result. Builder access, repair and rearm are configured before every mission.

| Difficulty | Starting points | Initial point cap | Ship includes airwing | Purchase loadouts | Repair modifier |
|---|---:|---:|---|---|---:|
| Easy | 650 | 650 | Yes | No | 0.75 |
| Moderate | 500 | 500 | Yes | Yes | 1.00 |
| Difficult | 400 | 400 | No | Yes | 1.25 |

| Mission | Completion points | Point-cap increase |
|---|---:|---:|
| 1 - Shipping Contact | 250 | 250 |
| 2 - Taiwan Strait Lifeline | 400 | 400 |
| 3 - Quiet Water | 600 | 600 |
| 4 - Northern Coastal Screen | 700 | 700 |
| 5 - Sensor Shadow | 800 | 800 |
| 6 - Coastal Spear | 900 | 900 |
| 7 - Northern Intercept | 1,000 | 1,000 |
| 8 - Airfield Watch | 1,100 | 1,100 |
| 9 - Strait Pressure | 1,200 | 1,200 |
| 10 - Pacific Shield | 0 | 0 |

The configured rewards, cap increases, Builder costs, point returns, repairs and stores still need in-game verification and balancing. Exact player-unit price overrides and asset/provider evidence are in [Campaign-Reference.md](Campaign-Reference.md) and the player roster.

## Global orders of battle

**Blue:** U.S. carrier, surface, submarine and aircraft assets plus optional Japan/Australia units already defined in the coalition roster.

**Red:** PLAN surface groups in Missions 1–9 use locally dated 053H3 variants 1-4, Type 054 variants 1-2, Jianghu II variants 1-2 and one Type 052B air-defense escort per mission, assigned to different echelons and first-contact roles by mission. Forward-deployed hostile submarines appear from Mission 2 onward: Chinese Han-class SSNs (`plan_ssn_han`, Variants 1/3/4/5) in Missions 2, 4, 6, 8, 9, and 10; Soviet Kilo-class diesel-electric SSKs (`wp_ss_kilo`, Variants 2/3/6/7/10, stealth telegraph 1–2) in Missions 3, 5, 7, 8, and 10; and Soviet Victor III Improved SSNs (`wp_ssn_victor3_imp`, Variants 1/2/4, towed-array equipped) in Missions 7, 9, and 10. An alternate-history Soviet-aligned force uses Udaloy and Sovremenny variants from Mission 3, Slava cruisers from Mission 8, and culminates in Mission 10 as a standalone five-ship Soviet Kuznetsov carrier battle group (`ru_cv_kuznetsov` Variant1, two `wp_rkr_slava` cruisers, `wp_bpk_udaloy` Variant2, and `wp_em_sovremenny` Variant6, with no PLAN surface screen). Shipborne ASW helicopters (`plan_ka-28` and `wp_ka-27`) screen surface groups in Missions 2–10 while towed-capable and hull-sonar escorts cycle active sonar and towed arrays. Finite J-7C, H-6D and late-campaign J-10A waves plus one KJ-100A in every surface mission of Missions 1–9 are authored, with group sizes varied by mission; Mission 10 is the explicit exception (no KJ-100A, no Type 052B, and no PLAN airfield), replacing them with *Admiral Kuznetsov*'s autonomous Flight Deck AI and 18 `wp_su-33` fighters (2 airborne CAP + 16 hangar). Missions 4–6 and 9 add one China-variant enemy `airfield_small_1` under coastal SAM cover. Coastal presence uses the Cross Slot / Rubezh / SA-2 / SA-8 proxy set (1, 2, 3, 5, 5, 5, 5, 0, 7, and 4 total enemy land units across Missions 1–10 including airfields). Mission 10 retains a thin four-unit coastal remnant: one Cross Slot radar, two Soviet 4K51 Rubezh coastal missile proxies, and one Soviet SA-8 short-range SAM proxy (no SA-2 and no PLAN airfield). Mission 8 remains a defensive Kadena mission with no enemy airfield or mainland coastal units. Sites are scenario assumptions, not verified historical coordinates; no continuous air-defence or missile-coverage claim is made. No Type 052C or Project 956EM hull or North Korean force is authored.

**Neutral/third party:** Merchant, fishing, civilian air traffic, and deep-water whale biologics (`bio_fin_whale`, `bio_humpback_whale`, `bio_blue_whale`) in all ten missions. Taiwan remains neutral. Australian-named relief/support vessels are civilian/auxiliary mission entities, not RAN warships. No scripted Australian combat escort is deployed; an Adelaide-class ship remains an optional player roster purchase.

## Mission sheets

### 1 - Shipping Contact

- **Operating area:** Hainan coastal approaches; 19.1N, 111.4E.
- **Blue objective:** Identify and destroy the small South Sea Fleet patrol; preserve at least one deployable player vessel.
- **Red:** Four hostile PLAN surface ships, reconnaissance and finite J-7 waves.
- **Land role:** One notional China-variant Cross Slot radar. Its configured 80 km maximum does not establish detection or cueing; exact siting is not claimed.
- **Difficulty/pacing:** A longer offshore approach and staged air waves; actual balance needs playtesting.
- **Zones:** Engine-supported deployment zone [UNKNOWN]; operating and possible contact areas are map graphics [ASSESSMENT].
- **Outcome:** Victory when all four hostile surface ships are destroyed. Defeat on no player vessels. Neutral loss penalty [UNKNOWN].
- **Continuity:** A first victory supplies 250 points and 250 cap.

### 2 - Taiwan Strait Lifeline

- **Operating area:** Taiwan Strait approaches near Fujian, 24.5N 119.4E.
- **Blue objective:** Reach the marked destination with a surviving surface ship and destroy the raider formation.
- **Red:** Six hostile PLAN surface ships, one required Han-class SSN, one shipborne Ka-28 ASW helicopter, reconnaissance and finite J-7 waves.
- **Land role:** One Cross Slot radar and one Soviet SA-8 unit used as a short-range Chinese SHORAD gameplay proxy represent light surveillance and local point defence. Their dates, sites and runtime effect remain [UNKNOWN].
- **Support:** One designated merchant and neutral traffic; no Japanese airbase or Australian combat escort is deployed.
- **Zones:** One convoy route, one arrival line and three search sectors; patrol/search zones are graphics unless triggers are proven [GAMEPLAY].
- **Outcome:** A player surface ship arrives and all six hostile surface ships and the Han submarine are destroyed; the merchant is optional.
- **Continuity:** 400 points/cap; no Australian purchase is required.

### 3 - Quiet Water (Optional)

- **Operating area:** Zhejiang coastal approaches, centered at 29.8N, 122.9E, with a tactical `24×24 NM` deep-water `Zone_SubmarineDeployment` at `>= 18 NM` from all hostile starting positions (30+ NM from anchor).
- **Blue objective:** Optional `Generated` submarine-only side mission unlocked alongside Mission 4 (`Parents=2` on both Missions 3 and 4; `TaskForceModeMissionGenerationType=Generated`, `MinVessels=0`, `MaxVessels=0`, `MinSubmarines=1`, `MaxSubmarines=6`, `TaskForceModeDeploymentOptions=True`, `TaskForceModeEnableTaskForceBuilder=True`, `TaskForceModeIncludesTaskForce=False`, `TaskForceModeIncludesAirwing=False`, `TaskForceModeIncludesSubmarine=True`). Destroy both hostile surface ships and the escorting Kilo submarine.
- **Red:** Two required surface ships (`wp_bpk_udaloy`, `plan_type_052b_2004`), one required `wp_ss_kilo` SSK cycling towed/active sonar and surface-search radar, one finite shipborne ASW flight (`wp_ka-27`), two neutral surface contacts, and four whale biologics (`bio_fin_whale`, `bio_humpback_whale`).
- **Land role:** One Cross Slot radar, one four-round Soviet 4K51 Rubezh coastal missile proxy (with Plank Shave search radar), and one Soviet SA-8 short-range SAM proxy; no land-unit kill is required. Radar cueing, missile acquisition/firing, SHORAD engagement and exact sites/readiness are [UNKNOWN].
- **Blue options:** Player selects and deploys any owned submarine(s) from their Task Force (`TaskForceModePlaceholderUnit=True` on `Taskforce1Submarine1`); surface task force and airwing do not deploy. Starting engagement range is tightened to 30–40 NM (30 NM minimum) with enemy escorts and submarine running phased active/towed sonar and radar loops.
- **Zones:** Single tactical `Zone_SubmarineDeployment` visible on both `CampaignMap` and `BriefingMap`; no automatic omniscient detection.
- **Outcome:** Both hostile surface ships and the Kilo submarine are destroyed while at least one coalition submarine survives; ASW helicopter, neutral traffic, whales, and coastal land units are optional.
- **Continuity:** Optional 600 points/cap; Mission 4 unlocks from Mission 2 regardless of whether Mission 3 is played.

### 4 - Northern Coastal Screen

- **Operating area:** Yellow Sea approaches near Qingdao, centered at 36.0N, 121.0E.
- **Blue objective:** Destroy all hostile surface ships and the Han submarine, and reach the corridor exit with a surviving surface ship.
- **Red:** Seven hostile surface ships (five PLAN and two Soviet-aligned), one required Han-class SSN, two shipborne ASW helicopters (Ka-27 and Ka-28), and finite airfield-launched military sorties.
- **Support:** Australian-chartered transport is a neutral mission entity; Tsuiki is configured for player airbase preparation.
- **Land role:** One Cross Slot radar, one four-round Soviet 4K51 Rubezh coastal missile proxy, a Soviet SA-2/HQ-2 gameplay proxy, one Soviet SA-8 short-range SAM proxy, and a China-variant PLAN airfield form a limited layered presence. China override, engagement and terrain are [UNKNOWN].
- **Zones:** Route, forward patrol and air intercept area; no continuous air-defence wall.
- **Outcome:** A player surface ship reaches the corridor exit and all seven hostile surface ships and the Han submarine are destroyed.

### 5 - Sensor Shadow

- **Operating area:** Zhoushan approaches in the East China Sea, centered at 30.0N, 122.55E. The center was shifted toward the coast so the represented site is within the database radar range; it is not the previous offshore operating area.
- **Blue objective:** Clear the maritime approach and destroy all hostile surface ships and the forward Kilo submarine.
- **Red:** Six hostile surface ships (four PLAN and two Soviet-aligned), one required Kilo-class SSK, two shipborne ASW helicopters (Ka-27 and Ka-28), finite airfield-launched military sorties, and a layered coastal-defence group protecting a PLAN airfield.
- **Land role:** Cross Slot radar at 30.025N, 122.175E plus Rubezh (`30.055N, 122.235E`), SA-2/HQ-2 (`30.015N, 122.205E`) and SA-8 (`30.035N, 122.205E`) proxies (same four-unit set as Missions 4/6) and a China-variant PLAN airfield at `30.035N, 122.220E`.
- **Zones:** Search/contact areas are briefing graphics, not automatic detection or cueing. Radar tracks and any data link remain [UNKNOWN].
- **Outcome:** All six hostile surface ships and the Kilo submarine are destroyed.

### 6 - Coastal Spear

- **Operating area:** Qiongzhou approaches near Haikou, centered at 20.075N, 110.875E; the center was shifted toward the coast to make the limited land representation relevant.
- **Blue objective:** Destroy all hostile surface ships and the forward Han submarine, and reach the corridor exit with a surviving surface ship.
- **Red:** Seven hostile surface ships (five PLAN and two Soviet-aligned), one required Han-class SSN, two shipborne ASW helicopters (Ka-27 and Ka-28), finite airfield-launched military sorties, and notional land assets: one Cross Slot radar, one four-round Soviet 4K51 Rubezh coastal missile proxy, a Soviet SA-2 gameplay proxy for HQ-2, one Soviet SA-8 short-range SAM proxy, and a China-variant PLAN airfield.
- **Land role:** The Rubezh, SA-2 and SA-8 proxies are Soviet-definition units with China nation overrides rather than native Chinese models. Radar cueing, missile launch, SHORAD engagement, and exact 2005 site/readiness are [UNKNOWN]. No land-site kill is required.
- **Allied:** Optional player-purchased Adelaide-class frigate. No required specific purchase.
- **Zones:** Convoy corridor and arrival area are authored graphics/trigger geometry; runtime behavior is [UNKNOWN].
- **Outcome:** Player surface-ship arrival and destruction of all seven hostile surface ships and the Han submarine; the merchant is optional.

### 7 - Northern Intercept (Optional)

- **Operating area:** Eastern Yellow Sea approaches off Shandong, with tactical center 36.12N, 121.05E and a tactical `24×24 NM` `Zone_SubmarineDeployment` at `>= 18 NM` from all hostile starting positions (30+ NM from anchor). The operation is distinct from Mission 4's Qingdao-centered screen; coastal sites remain notional mainland defenses.
- **Blue objective:** Optional `Generated` high-threat submarine-only side mission unlocked alongside Mission 8 (`Parents=6` on both Missions 7 and 8; `TaskForceModeMissionGenerationType=Generated`, `MinVessels=0`, `MaxVessels=0`, `MinSubmarines=1`, `MaxSubmarines=6`, `TaskForceModeDeploymentOptions=True`, `TaskForceModeEnableTaskForceBuilder=True`, `TaskForceModeIncludesTaskForce=False`, `TaskForceModeIncludesAirwing=False`, `TaskForceModeIncludesSubmarine=True`). Destroy all three hostile surface ships and both escorting submarines.
- **Red:** Three required surface ships (`plan_type_052b_2004`, `wp_bpk_udaloy`, `wp_em_sovremenny`), two required submarines (`wp_ssn_victor3_imp`, `wp_ss_kilo`) cycling towed/active sonar and surface-search radar, one airfield-launched `wp_tu-142m` ASW sortie plus shipborne `wp_ka-27`, two neutral surface contacts, six whale biologics (`bio_fin_whale`, `bio_humpback_whale`, `bio_blue_whale`), Qingdao coastal-defense proxies, and a PLAN airfield ashore.
- **Land role:** This is a higher-presence tier than Mission 6. The Rubezh, SA-2 and SA-8 models are Soviet-definition gameplay proxies; the China override, detection, cueing, acquisition, launch, SHORAD engagement, exact historical sites, and terrain placement are [UNKNOWN]. Land-unit kills are not objectives.
- **Zones:** Single tactical `Zone_SubmarineDeployment` visible on both `CampaignMap` and `BriefingMap`; player deploys any owned submarine(s) from their Task Force (`TaskForceModePlaceholderUnit=True` on `Taskforce1Submarine1`).
- **Outcome:** All three hostile surface ships and both hostile submarines are destroyed while at least one coalition submarine survives; ASW aircraft, helicopter, neutral traffic, whales, and coastal land units are optional. Mission 8 unlocks from Mission 6 regardless of whether Mission 7 is played.

### 8 - Airfield Watch

- **Operating area:** Kadena and the southern Ryukyu approaches, centered at 26.35N 127.2E; the broader operating area covers western and southern approaches while the base remains represented at its actual map coordinates.
- **Blue objective:** Protect the Kadena airbase land-unit asset and destroy all eight hostile surface ships and both hostile submarines (Han and Kilo).
- **Red:** Five hostile PLAN surface ships, three Soviet-aligned surface ships, two required submarines (Han SSN and Kilo SSK), two shipborne ASW helicopters (Ka-27 and Ka-28), and finite staged airborne combat aircraft (no enemy airfield on this defensive mission).
- **Support:** The base is a protected objective and is configured for Airbase Preparation; preparation, launch and recovery remain [UNKNOWN].
- **Land role:** No enemy land radar, SAM, point-defence unit, or enemy airfield is deployed.
- **Outcome:** The Kadena asset survives and all eight hostile surface ships and both hostile submarines are destroyed.

### 9 - Strait Pressure

- **Operating area:** A north-south transit area east of Taiwan toward the Ryukyu approaches, with its briefing-map operating-area center at 26.4N, 121.718E. Mainland land units remain near the western edge as background context; no coastal radar or weapon coverage across Taiwan is implied.
- **Blue objective:** Destroy all hostile surface ships and both hostile submarines (Han and Victor III), and reach the corridor with a surviving surface ship.
- **Red:** Five PLAN and three Soviet-aligned hostile surface ships, two submarines (Han SSN and Victor III Improved SSN; all are required kills), two shipborne ASW helicopters (Ka-27 and Ka-28), finite airfield-launched military sorties, two Cross Slot radars, two four-round Soviet 4K51 Rubezh coastal missile proxies, a Soviet SA-2/HQ-2 proxy, one Soviet SA-8 short-range SAM proxy, and a China-variant PLAN airfield.
- **Neutral:** Taiwan and civilian traffic remain noncombatant; no invasion is implied.
- **Land role:** This is the first strong post-Mission-7 coastal tier. Radar cueing, Rubezh acquisition/firing, SA-2/SA-8 proxy override/engagement and exact sites/readiness are [UNKNOWN]; land units are not required kills.
- **Zones:** Search corridor and exclusion policy/graphic [UNKNOWN].
- **Outcome:** A player surface ship reaches the destination and all eight hostile surface ships and both hostile submarines are destroyed; the merchant and enemy aircraft are optional.

### 10 - Pacific Shield

- **Operating area:** Open East China Sea east of Zhejiang, centered at 29.7N, 122.55E. **Surface-mission exception:** no PLAN surface screen, no Type 052B, no KJ-100A AWACS, and no PLAN airfield; the Soviet Kuznetsov CVBG is the centerpiece finale. Actual sea/terrain placement remains [UNKNOWN].
- **Blue objective:** Destroy all five Soviet CVBG surface ships and all three hostile submarines (Han, Victor III and Kilo) while preserving at least one coalition vessel.
- **Red:** Five-ship Soviet CVBG in two native formations (`FirstContact`: `wp_bpk_udaloy` Variant2 + `wp_em_sovremenny` Variant6 with picket surface-search and `Start_ECM`; `Rear`: `ru_cv_kuznetsov` Variant1 with `ExcludeFromAIRadarRoutine=True` + `wp_rkr_slava` Variant1 & Variant2 with Variant2 rearmost), autonomous Flight Deck AI from `t=0` (`18` total `wp_su-33`: `2` pre-placed `AirToAir` CAP orbits `>= 95 nm` from `Zone_Deployment` + `16` hangar with mixed `AirToAirLongRange` and `AntiShipHeavy` ready-ups; `8` hangar `wp_ka-27` + `2` pre-placed `wp_ka-27` ASW helicopters; `SovietAdvancedASM 6/6`, `AirTorpedo 80/80`; `NumberOfCivilianRoutes=0`), three required submarines (Han SSN, Victor III Improved SSN, and Kilo SSK), and a thin four-unit Chinese coastal tier: one Cross Slot radar, two four-round Soviet 4K51 Rubezh coastal missile proxies, and one Soviet SA-8 short-range SAM proxy.
- **Land role:** Reduced coastal remnant (no SA-2, no PLAN airfield). Radar, missile, SHORAD, faction-override, terrain and engagement behavior are [UNKNOWN]; land units are optional kills and coordinates are not historical battery claims.
- **Blue options:** Standard Kadena Air Tasking and airbase preparation (`ReadySlots=2`, `InProgressSlots=2`, CAP + Recon) identical to other surface missions; players who acquired a carrier and air wing earlier deploy it directly against Kuznetsov.
- **Zones:** One operational area, forward screen + rear CVBG echelons, and three-sub barrier [ASSESSMENT]; no continuous coverage wall.
- **Outcome:** Victory when all five hostile surface ships and all three hostile submarines are destroyed and at least one coalition vessel survives (`MinimumUnits=8`). Defeat on no player vessels.
- **Pacing:** The offshore approach may require time compression; carrier deck cadence and actual duration need playtesting.

## Entity and zone classification

The estimated enemy surface-activity area broadly covers authored non-escort ship starts [FILE]. Tactical range and patrol overlays are omitted from the maps to reduce clutter and limit pre-mission detail. Following the `pacific-strike-task-force` convention, both `CampaignMap` and `BriefingMap` display `Zone_Deployment`, the forward `28-32 nm` tactical `Zone_SubmarineDeployment` (`Sub Patrol Box`, or `24×24 nm` in sub-only Missions 3 and 7), and hostile `UnitIcon` markers for submarines (`?`) and ASW helicopters (`ASW Helo (?)`). Visual/editor verification remains [UNKNOWN]. Every proposed zone must be classified as:

1. `Engine-supported gameplay zone` only after placement/trigger testing.
2. `Briefing-map graphic` for route, contact, destination or estimate labels.
3. `Estimated operational area` for radar, SAM and coastal missile ranges.

No map ring implies automatic detection, firing or entry restriction. Briefing outlines labelled `Estimated` are visual planning aids, not engine-enforced boundaries; `wp_asc_rubezh` carries `wp_ss-n-2c` with a 50 nm file launch maximum and 10 nm passive-IR seeker range, while `wp_sa-8_launcher` is a Soviet-definition short-range SHORAD proxy (5.4 nm file launch maximum) for 2005 Chinese local point defence. Shanghai, neutral Taipei and Kadena are facility point references only, with no defense radius inferred.

## Current authored forces by mission

This table summarizes the hostile units actually placed in the ten mission INIs. Use the mission INIs as the executable source for exact variants, positions, triggers and loadouts. The campaign's enemy roster is a reference list; it is not a dynamic-generation input.

| Mission | Chinese surface ships | Soviet-aligned surface ships | Submarines | Authored hostile aircraft & ASW / wildlife entries | Coastal units |
|---|---|---|---|---|---:|
| 1 - Shipping Contact | 3 Type 053H3, 1 Type 052B | - | - | 4 J-7C (2 Strike, 2 AirToAir), 1 KJ-100A (Recon) + 3 whale biologics | 1 |
| 2 - Taiwan Strait Lifeline | 2 Jianghu II, 3 Type 053H3, 1 Type 052B | - | 1 Han-class (V1) | 6 J-7C (2 Strike, 4 AirToAir), 1 KJ-100A (Recon), 1 Ka-28 (ASW) + 3 whale biologics | 2 |
| 3 - Quiet Water *(Optional submarine-only)* | 1 Type 052B | 1 Udaloy | 1 Kilo-class (V2) | 1 Ka-27 (ASW) + 4 whale biologics | 3 |
| 4 - Northern Coastal Screen | 2 Jianghu II, 1 Type 053H3, 1 Type 054, 1 Type 052B | 1 Udaloy, 1 Sovremenny | 1 Han-class (V3) | 6 J-7C (2 Strike, 4 AirToAir), 2 H-6D (AntiShip) via airfield `CivilianRoute`, 1 KJ-100A (Recon), 1 Ka-27 (ASW), 1 Ka-28 (ASW) + 4 whale biologics | 5 (incl. airfield) |
| 5 - Sensor Shadow | 3 Type 053H3, 1 Type 052B | 1 Udaloy, 1 Sovremenny | 1 Kilo-class (V3) | 4 J-7C (2 Strike, 2 AirToAir) via airfield `CivilianRoute`, 1 KJ-100A (Recon), 1 Ka-27 (ASW), 1 Ka-28 (ASW) + 4 whale biologics | 5 (incl. airfield) |
| 6 - Coastal Spear | 1 Jianghu II, 2 Type 053H3, 1 Type 054, 1 Type 052B | 1 Udaloy, 1 Sovremenny | 1 Han-class (V4) | 4 J-7C (2 Strike, 2 AirToAir), 2 H-6D (AntiShip) via airfield `CivilianRoute`, 1 KJ-100A (Recon), 1 Ka-27 (ASW), 1 Ka-28 (ASW) + 4 whale biologics | 5 (incl. airfield) |
| 7 - Northern Intercept *(Optional submarine-only)* | 1 Type 052B | 1 Udaloy, 1 Sovremenny | 1 Victor III Imp (V2), 1 Kilo-class (V6) | 1 Tu-142M (ASW, pre-positioned airborne patrol), 1 Ka-27 (ASW) + 6 whale biologics | 5 |
| 8 - Airfield Watch | 1 Jianghu II, 1 Type 053H3, 2 Type 054, 1 Type 052B | 1 Udaloy, 1 Sovremenny, 1 Slava | 1 Han-class (V5), 1 Kilo-class (V7) | 4 J-7C (2 Strike, 2 AirToAir), 2 H-6D (AntiShip), 2 J-10A (AirToAir), 1 KJ-100A (Recon), 1 Ka-27 (ASW), 1 Ka-28 (ASW) + 5 whale biologics | 0 |
| 9 - Strait Pressure | 3 Type 053H3, 1 Type 054, 1 Type 052B | 1 Udaloy, 1 Sovremenny, 1 Slava | 1 Han-class (V1), 1 Victor III Imp (V1) | 6 J-7C (2 Strike, 4 AirToAir), 2 H-6D (AntiShip), 2 J-10A (AirToAir) via airfield `CivilianRoute`, 1 KJ-100A (Recon), 1 Ka-27 (ASW), 1 Ka-28 (ASW) + 5 whale biologics | 7 (incl. airfield) |
| 10 - Pacific Shield | - | 1 Admiral Kuznetsov (V1), 2 Slava (V1, V2), 1 Udaloy (V2), 1 Sovremenny (V6) | 1 Han-class (V3), 1 Victor III Imp (V4), 1 Kilo-class (V10) | 18 Su-33 (2 pre-placed `AirToAir` CAP + 16 hangar `Squadron1/2`, AI deck active from `t=0`, mixed AA/`AntiShipHeavy` ready-ups; `0` CivilianRoutes), 8 hangar + 2 pre-placed Ka-27 (ASW) + 6 whale biologics | 4 (thin tier; no airfield) |

Aircraft figures are authored mission entries, not a runtime-confirmed aircraft count. `Squadron1` is used for the listed airframes (plus `Squadron2` for Kuznetsov's `AntiShipHeavy` Su-33 hangar stock in Mission 10); each entry's named loadout is authored in the mission INI. In Missions 1, 2, 7, and 8, hostile fixed-wing aircraft are pre-positioned airborne (Missions 1, 2, and 8 combat waves activate via timed triggers; Mission 7's `wp_tu-142m` patrols on station because `Size=VeryLarge` exceeds `airfield_small_1` limits); in Missions 4–6 and 9, hostile combat sorties launch from the mission's China-variant `airfield_small_1` via military `CivilianRoute` sections while the KJ-100A remains a pre-placed on-station AWACS patrol and shipborne ASW helicopters (`wp_ka-27`, `plan_ka-28`) fly active closed-loop screening patrols with `HomeBase` set to FlightDeck-equipped escorts. Mission 10 is the surface-mission exception: it has no KJ-100A, no Type 052B, and no PLAN airfield, relying instead on *Admiral Kuznetsov*'s autonomous Flight Deck AI (`CustomAirGroup=True`, `FlightDeckAIDisabled` omitted, `NumberOfCivilianRoutes=0`) and two pre-placed Su-33 CAP flights (`HomeBase=Taskforce2Vessel1`). Combat aircraft activate or launch in coordinated groups of two or more, with bomber packages accompanied by fighters and other flights staggered across the mission. The game has not been used to verify activation, sortie size, carrier Flight Deck AI, recovery or loadout stores. Every hostile surface ship and every hostile submarine (Missions 2–10) is a required kill.

The active campaign is China-focused, not China-only: its scenario also includes a fictional Soviet-aligned surface group beginning in Mission 3. No North Korean force is currently authored. Historical framing, variant/service-date limitations and evidence labels are in [Campaign-Reference.md](Campaign-Reference.md) and [the 2005 historical source](sea_power_2005_campaign_source_of_truth.md).

## Coastal-defense placements by mission

Coordinates below are the authored land-unit positions (latitude, longitude). They are scenario placements, not claims that a named historical battery occupied that exact site. The asset IDs and configured capabilities are described after the table.

| Mission | Authored coastal units and positions |
|---|---|
| 1 | Cross Slot radar at `19.425, 110.725` |
| 2 | Cross Slot radar at `24.575, 118.625`; SA-8 SHORAD proxy at `24.585, 118.615` |
| 3 | Cross Slot radar at `30.025, 122.325`; Rubezh ASHM proxy at `30.025, 122.275`; SA-8 SHORAD proxy at `29.975, 122.275` |
| 4 | Cross Slot radar at `36.067, 120.383`; Rubezh ASHM proxy at `36.075, 120.425`; SA-2/HQ-2 gameplay proxy at `36.125, 120.525`; SA-8 SHORAD proxy at `36.125, 120.425`; PLAN airfield at `36.118, 120.415` |
| 5 | Cross Slot radar at `30.025, 122.175`; Rubezh ASHM proxy at `30.055, 122.235`; SA-2/HQ-2 gameplay proxy at `30.015, 122.205`; SA-8 SHORAD proxy at `30.035, 122.205`; PLAN airfield at `30.035, 122.220` |
| 6 | Cross Slot radar at `20.025, 110.225`; Rubezh ASHM proxy at `19.975, 110.275`; SA-2/HQ-2 gameplay proxy at `19.975, 110.425`; SA-8 SHORAD proxy at `20.010, 110.240`; PLAN airfield at `19.990, 110.260` |
| 7 | Cross Slot radar at `36.067, 120.383`; Rubezh ASHM proxies at `36.075, 120.425` and `36.125, 120.475`; SA-2/HQ-2 gameplay proxy at `36.125, 120.525`; SA-8 SHORAD proxy at `36.125, 120.425` |
| 8 | No hostile mainland coastal units and no enemy airfield; the friendly Kadena airfield is a separate protected objective. Staged airborne enemy combat aircraft remain. |
| 9 | Cross Slot radars at `26.050, 119.420` and `26.120, 119.480`; Rubezh ASHM proxies at `26.080, 119.450` and `26.125, 119.525`; SA-2/HQ-2 gameplay proxy at `26.000, 119.550`; SA-8 SHORAD proxy at `26.065, 119.485`; PLAN airfield at `26.070, 119.475` |
| 10 | Cross Slot radar at `30.025, 122.175`; Rubezh ASHM proxies at `30.055, 122.235` and `30.040, 122.280`; SA-8 SHORAD proxy at `30.030, 122.260` (reduced thin tier; no SA-2 and no PLAN airfield) |

### Asset capabilities and limits

- **Cross Slot (`wp_cross_slot`, Variant1):** Chinese-variant, surface-search radar. The installed sensor definition gives an 80 km maximum range (about 43.2 nm), data link, one target channel and one weapon channel. This is a file value, not verified detection, identification, tracking, data-sharing or missile-cueing behavior. No exact 2005 service date or real site is claimed.
- **4K51 Rubezh ASHM proxy (`wp_asc_rubezh`, Variant1):** Soviet coastal anti-ship launcher with `Nation=China` override, chosen instead of the optical-only `pla_hy-2_launcher` so the launcher radiates an active `Plank_Shave` search radar (140 km / 75.6 nm, X-band, data link) and can be detected on player ESM. Carries four `wp_ss-n-2c` rounds (50 nm maximum launch range, 10 nm passive-IR seeker). Runtime ESM detection, targeting and firing remain unverified.
- **SA-2/HQ-2 proxy (`wp_sam_site_sa-2`, Variant1):** Soviet SA-2 model with a China nation override, used only as a limited gameplay stand-in for a legacy HQ-2 layer. It is not a native Chinese HQ-2 asset. Faction override, detection, acquisition, firing and terrain behavior are unverified.
- **SA-8 SHORAD proxy (`wp_sa-8_launcher`, Variant1):** Soviet mobile short-range SAM with `Nation=China` override, chosen instead of the optical-only `pla_aaa_type65` as a radar-equipped gameplay proxy for 2005 Chinese FM-80/FM-90/HQ-7 coastal point defence. Mounts `Pop_Group_Search` (44.4 km, X-band, `HasDataLink=False`), `Pop_Group` FCR and 18× `wp_sa-8` rounds (5.4 nm maximum launch range, 33–13,123 ft); stationed within 5.4 nm of its mission's coastal radars, Rubezh launchers, and enemy airfield. Faction override, ESM detection, and point-defence interception remain unverified.
- **Enemy PLAN airfield (`airfield_small_1`, Variant3):** China-nation base-game small airfield used in Missions 4–6 and 9 with `CustomAirGroup=True` and `FlightDeckAIDisabled=True`. Military combat sorties launch via `CivilianRoute` sections (Mission 7 keeps `wp_tu-142m` as a pre-positioned airborne patrol because `Size=VeryLarge` exceeds small-airfield limits; Mission 10 removes the PLAN airfield in favor of Kuznetsov's autonomous flight deck). Runtime takeoff, prep, recovery and damage behavior remain [UNKNOWN].

There is no selected, verified 2005 Chinese short-range SAM in the current inventory. The YJ-62 shore launcher is excluded because its ammunition file gives IOC 2010/FOC 2015; HY-3 is excluded because the inspected game text says it was not adopted. The S-300/SAM proxy considered during screening is not presented as a verified Chinese system. No continuous coastal coverage, facility-defense radius, automatic cueing or land-unit kill objective is implied. Map outlines use installed-file maxima as visual estimates only.

### Terrain and validation limits

The validator samples both the installed 0.05-degree low-resolution terrain raster (`lowres.raw`) and the installed 0.5-NM (`1/120-degree`) high-resolution `.lz4` terrain tiles across vessel routes, submarine routes, land-unit coordinates, aircraft flight paths and surface deployment zones. These checks screen authored coordinates against coarse and fine elevation grids; they do not prove autonomous runtime maneuvering, generated Task Force formation geometry, model placement, unit appearance, radar/weapon behavior or trigger behavior. The exact coordinates, mission centers and estimated map areas remain subject to in-game confirmation. See the static-validation status in [Tasks.md](Tasks.md).

### Source files

- Mission force and coastal placements: `campaigns/pacific-shield/missions/*.ini`
- Fixed force reference: `campaigns/pacific-shield/enemy_theater_roster.ini`
- Unit, variant and historical evidence: [Campaign Reference](Campaign-Reference.md), [Unit-Inventory.csv](../Unit-Inventory.csv), and [2005 source of truth](sea_power_2005_campaign_source_of_truth.md)
