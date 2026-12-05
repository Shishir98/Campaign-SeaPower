# Pacific Shield Campaign Design

Evidence labels: `[DOCUMENTED]` historical or repository fact; `[ASSESSMENT]` reasoned design; `[GAMEPLAY]` supported by a mission/engine pattern but not runtime-proven; `[UNKNOWN]` not verified.

## Balance and terrain update

Hostile surface forces use three approximate deployment bands measured from the nearest edge of the recommended U.S. deployment rectangle: forward 45-70 nm, main 80-110 nm and outer 120-175 nm. Mission 1 introduces forward and outer elements; the main group appears from Mission 2. Existing non-escort ships are clustered by group, and late missions place larger formations across all three bands. The separate Type 052B in each mission remains in its distant KJ-100A escort orbit, roughly 290-298 nm from the rectangle; it is not part of the surface-group bands. Its position and patrol, the KJ-100A patrol, and all aircraft operations are unchanged.

The deployment ellipse is an estimated starting-position area, not a detection or weapon-engagement boundary. Surface ships retain their configured weapon ranges: Type 053H3 and Type 054 YJ-83 up to 85 nm, Sovremenny SS-N-22 up to 50 nm, Jianghu II HY-1/SY-1A up to 23.6 nm, and Slava SS-N-12 up to 300 nm. The Slava remains in the outer group; the Udaloy remains an ASW escort. These file maxima do not guarantee detection, identification, cueing or engagement.

| Mission | Non-escort surface-ship clearance from deployment rectangle edge (nearest / median / farthest, nm) | Forward group | Main group | Outer group |
|---|---:|---|---|---|
| 1 | 57.9 / 58.2 / 140.0 | 2 Type 053H3 | — | 1 Type 053H3 |
| 2 | 61.0 / 98.0 / 132.1 | Type 053H3 | Type 053H3, Jianghu II | Type 053H3, Jianghu II |
| 3 | 47.2 / 92.2 / 158.2 | Type 053H3, Sovremenny | Type 053H3, Type 054, Udaloy | Type 053H3, 2 Jianghu II |
| 4 | 47.4 / 100.0 / 146.1 | Type 053H3, Sovremenny | Type 054, Udaloy | 2 Jianghu II |
| 5 | 47.3 / 91.9 / 138.0 | Type 053H3, Sovremenny | Type 053H3, Udaloy | Type 053H3 |
| 6 | 47.2 / 105.0 / 162.1 | Type 053H3, Sovremenny | Type 054, Udaloy | Type 053H3, Jianghu II |
| 7 | 47.4 / 97.0 / 152.0 | Type 053H3, Sovremenny | Jianghu II, Udaloy | Type 053H3, Jianghu II |
| 8 | 47.5 / 102.2 / 170.3 | Type 054, Sovremenny | Type 053H3, Type 054 | Jianghu II, Udaloy, Slava |
| 9 | 47.5 / 94.0 / 158.1 | Type 053H3, Sovremenny | Type 053H3, Type 054 | Type 053H3, Udaloy, Slava |
| 10 | 47.0 / 106.0 / 174.4 | 2 Type 053H3, Sovremenny | 2 Type 053H3, 2 Type 054 | 2 Type 053H3, Udaloy, Slava |

Distances are calculated from the mission INI starting positions and the actual rectangle geometry. Missions 3-10 include two or three Soviet-aligned ships as before. No surface-band exception was required; Mission 1 intentionally omits the main band to introduce the arrangement gradually. Group starts are kept within a 15 nm radius of their group center where the low-resolution terrain raster permits.

Hostile submarines in Missions 3, 9 and 10 remain 40-60 nm from the nearest surface-deployment rectangle edge. Hostile land units retain their 100 nm minimum clearance and the existing coastal-weapon range check. Surface deployment rectangles measure 32-40 nm per side, depending on local terrain. Every mission now has a separate submarine-only deployment rectangle measuring 1,000 nm per side and centered on the mission map; its broad bounds are intended to let players place purchased submarines ahead of the surface fleet. Deployment-zone restrictions remain disabled. The engine's handling of multiple typed deployment zones, actual placement bounds, and water-only placement remains unverified and needs an in-game playtest. The U.S. surface force approaches the action from offshore; the longer surface transit can require time compression.

Missions 3-7 add two Soviet-aligned ships as required targets; Missions 8-10 add three, including a Slava-class cruiser. This is an alternate-history 2005 force using variants whose installed service-date ranges include 2005; it is not a claim that the Soviet Union existed in 2005 or that these ships were historically deployed together. No Kirov variant in the local inventory meets that date.

Each mission includes one KJ-100A reconnaissance aircraft and finite timed airborne waves with varied group sizes and types. J-7C groups range from four to eight aircraft; H-6D bombers appear in Missions 3-4 and 6-10, with two in most of those missions and four in Mission 10; PLAAF J-10As appear in Missions 8-10, with two in Missions 8-9 and four in Mission 10. Mission 5 remains a smaller sensor-focused air threat without H-6Ds. J-7C loadouts mix `Strike` and `AirToAir`; H-6Ds use `AntiShip`; J-10A loadouts progress from `AirToAir` to `AirToAirIntercept` and `Strike` in Mission 10. Waves approach on multiple bearings and altitude profiles. The KJ-100A patrol remains over 270 nm from the recommended rectangle and within the configured 27 nm SAM range of a slowly moving Type 052B escort; the 270 nm threshold includes a 10 nm margin over the eligible RIM-156A's 260 nm file maximum. It does not account for player movement or aircraft. These are staged airborne reinforcements, not verified airbase launches or recurring sorties; detection, cueing and AI air-defense behavior remain unverified.

The six escort victories require a surviving player surface ship to reach the marked destination and all designated enemy ships to be destroyed, in either order. The neutral merchant or auxiliary is optional traffic; its loss no longer causes defeat. Mission 2 requests identification of the merchant at the start. The original missing-merchant and stalled-victory reports have not been reproduced in game, so their root causes and the revised trigger behavior remain unverified.

Every mission now configures a friendly airfield for player airbase preparation: Clark in Missions 1 and 6, Tsuiki in Missions 4 and 7, and Kadena otherwise. Clark and Tsuiki are assumed coalition-access sites in this fictional scenario, not claims of U.S. ownership. Aircraft must be available to the player, and distance may limit their usefulness; preparation, launch and recovery are unverified. Missions 2-10 also offer pre-mission Air Tasking for one Recon aircraft and two CAP fighters using the existing player airwing. The Recon slot accepts the `Recon` loadout; the CAP slots accept the `AirToAir` loadout. Assigned Air Tasking aircraft start airborne when the mission launches; availability, compatibility and runtime behavior still require in-game verification.

Estimated threat outlines are configured for both campaign and briefing maps, including a separate distant air-defense group. All vessel starts, patrol points, and route legs are screened at 0.25 NM intervals against the installed low-resolution terrain raster with a 30 m minimum water-depth margin; this does not represent the game's finer terrain or autonomous combat maneuvering. Raster checks do not replace in-game terrain, deployment, sonar, airbase, weapon or balance tests. The Sovremenny ships in Missions 9 and 10 have the installed `Start_ECM` defensive jammer; its activation and effectiveness are unverified, and it is not an offensive stand-off jammer. No historically unverified dedicated jammer aircraft has been added.

## Campaign timeline

| # | Date / time | Area | Escalation and operation |
|---|---|---|---|
| 1 | 3 Oct 2005, 1400 mission time | Hainan coastal approaches, 19.1N 111.4E | Investigate PLAN interceptions with one notional coastal-surveillance radar. |
| 2 | 8 Oct 2005, 1400 mission time | Taiwan Strait near Fujian, 24.5N 119.4E | Reach the destination and defeat four PLAN raiders; merchant traffic is optional. |
| 3 | 12 Oct 2005, 1400 mission time | Zhejiang coastal approaches, 29.8N 122.9E | Reach the rendezvous and defeat designated attackers; the relief auxiliary is optional. |
| 4 | 16 Oct 2005, 1200 mission time | Yellow Sea near Qingdao, 36.0N 121.0E | Reach the corridor exit and defeat designated ships; the transport is optional. |
| 5 | 20 Oct 2005, 1000 mission time | Zhoushan approaches, East China Sea, 30.0N 122.55E | Break a two-ship patrol near a notional Chinese Cross Slot surface-surveillance radar; no SAM or coastal missile is deployed. |
| 6 | 24 Oct 2005, 1400 mission time | Qiongzhou approaches near Haikou, 20.075N 110.875E | Reach the corridor exit and defeat the designated PLAN and Soviet ships; merchant traffic is optional. |
| 7 | 28 Oct 2005, 0800 mission time | Yellow Sea approaches near Qingdao, 36.0N 120.8E | Reach the objective and defeat designated ships; the support vessel is optional and no North Korean forces are present. |
| 8 | 1 Nov 2005, 1300 mission time | West of Kadena, 26.35N 127.2E | Protect the represented Kadena land-unit asset and destroy three PLAN ships. |
| 9 | 5 Nov 2005, 0600 mission time | Northern Taiwan Strait near Fujian, 26.025N 119.975E | Reach the corridor and defeat designated ships; coalition merchant traffic is optional. |
| 10 | 10 Nov 2005, 1400 mission time | Zhejiang coastal approaches, East China Sea, 29.7N 122.55E | Defeat six PLAN surface combatants near the campaign's strongest notional coastal-defence group; submarine and aircraft kills are optional. |

No mission teleports units. Dates leave time for trackable transit and refit, but exact player task-group basing and readiness remain [UNKNOWN] until save/reload behavior is tested. Player assets survive through the campaign; retained losses and ammunition are game-persistent only after runtime confirmation.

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

**Red:** PLAN surface groups use locally dated 053H3 variants 1-4, Type 054 variants 1-2, Jianghu II variants 1-2 and one fixed Type 052B air-defense escort in every mission; Han submarines appear in Missions 3, 9 and 10. An alternate-history Soviet-aligned force uses Udaloy and Sovremenny variants from Mission 3, with Slava cruisers from Mission 8. Finite J-7C, H-6D and late-campaign J-10A waves plus one KJ-100A reconnaissance aircraft per mission are authored, with group sizes varied by mission. Coastal presence scales from one to four units in Missions 1-4; Mission 5 is intentionally sensor-focused with one radar, then Missions 6, 7, 9 and 10 use 4, 5, 6 and 7 units. Mission 10 has two Cross Slot radars, three HY-2 launchers, one SA-2 proxy for HQ-2 and one Type 65 AAA unit. Mission 8 remains beyond plausible mainland coverage. Sites are scenario assumptions, not verified historical coordinates; no continuous air-defence or missile-coverage claim is made. No Type 052C or Project 956EM hull or North Korean force is authored.

**Neutral/third party:** Merchant, fishing and civilian air traffic. Taiwan remains neutral. Australian-named relief/support vessels are civilian/auxiliary mission entities, not RAN warships. No scripted Australian combat escort is deployed; an Adelaide-class ship remains an optional player roster purchase.

## Mission sheets

### 1 - Shipping Contact

- **Operating area:** Hainan coastal approaches; 19.1N, 111.4E.
- **Blue objective:** Identify and destroy the small South Sea Fleet patrol; preserve at least one deployable player vessel.
- **Red:** Two designated 053H3 frigates, an additional PLAN ship, reconnaissance and finite J-7 waves.
- **Land role:** One notional China-variant Cross Slot radar. Its configured 80 km maximum does not establish detection or cueing; exact siting is not claimed.
- **Difficulty/pacing:** A longer offshore approach and staged air waves; actual balance needs playtesting.
- **Zones:** Engine-supported deployment zone [UNKNOWN]; operating and possible contact areas are map graphics [ASSESSMENT].
- **Outcome:** Victory on both designated frigates destroyed. Defeat on no player vessels. Neutral loss penalty [UNKNOWN].
- **Continuity:** A first victory supplies 250 points and 250 cap.

### 2 - Taiwan Strait Lifeline

- **Operating area:** Taiwan Strait approaches near Fujian, 24.5N 119.4E.
- **Blue objective:** Reach the marked destination with a surviving surface ship and destroy the raider formation.
- **Red:** Four designated PLAN ships, an additional PLAN ship, reconnaissance and finite J-7 waves.
- **Land role:** One Cross Slot radar and one Type 65 AAA unit represent light surveillance and local point defence. Their dates, sites and runtime effect remain [UNKNOWN].
- **Support:** One designated merchant and neutral traffic; no Japanese airbase or Australian combat escort is deployed.
- **Zones:** One convoy route, one arrival line and three search sectors; patrol/search zones are graphics unless triggers are proven [GAMEPLAY].
- **Outcome:** A player surface ship arrives and all designated raiders are destroyed; the merchant is optional.
- **Continuity:** 400 points/cap; no Australian purchase is required.

### 3 - Quiet Water

- **Operating area:** Zhejiang coastal approaches, centered at 29.8N, 122.9E, with one auxiliary rendezvous and surrounding ASW sector.
- **Blue objective:** Reach the rendezvous with a surviving surface ship and destroy the designated attackers.
- **Red:** One Han-class submarine, five designated PLAN surface ships, two required Soviet-aligned ships and finite air waves.
- **Land role:** One Cross Slot radar, one four-round HY-2 launcher and one Type 65 AAA unit; no land-unit kill is required. Radar cueing, missile acquisition/firing, AAA engagement and exact sites/readiness are [UNKNOWN].
- **Blue options:** Carrier/air/ASW assets or a surface-only fleet; a purchased submarine is useful but cannot be mandatory [BLOCKER].
- **Zones:** Deployment and ASW search sectors [UNKNOWN]; no automatic omniscient detection.
- **Outcome:** A player surface ship reaches the marked area and all five designated PLAN and two Soviet-aligned ships are destroyed; the auxiliary and submarine/aircraft kills are optional.
- **Continuity:** 600 points/cap.

### 4 - Northern Coastal Screen

- **Operating area:** Yellow Sea approaches near Qingdao, centered at 36.0N, 121.0E.
- **Blue objective:** Reach the corridor exit with a surviving surface ship and destroy the designated attack group.
- **Red:** Three designated PLAN ships, two required Soviet-aligned ships and finite air waves.
- **Support:** Australian-chartered transport is a neutral mission entity; Tsuiki is configured for player airbase preparation.
- **Land role:** One Cross Slot radar, one four-round HY-2 launcher, a Soviet SA-2/HQ-2 gameplay proxy and one Type 65 AAA unit form a limited layered presence. China override, engagement and terrain are [UNKNOWN].
- **Zones:** Route, forward patrol and air intercept area; no continuous air-defence wall.
- **Outcome:** A player surface ship reaches the corridor exit and the designated surface threat is destroyed.

### 5 - Sensor Shadow

- **Operating area:** Zhoushan approaches in the East China Sea, centered at 30.0N, 122.55E. The center was shifted toward the coast so the represented site is within the database radar range; it is not the previous offshore operating area.
- **Blue objective:** Clear the maritime approach and break the designated surface patrol.
- **Red:** Two designated PLAN ships, two required Soviet-aligned ships and finite air waves, with one notional coastal radar site.
- **Land role:** One notional China-variant Cross Slot radar at 30.025N, 122.175E; the game file identifies an 80 km surface-search maximum. No SAM or coastal missile is deployed.
- **Zones:** Search/contact areas are briefing graphics, not automatic detection or cueing. Radar tracks and any data link remain [UNKNOWN].
- **Outcome:** Both designated PLAN ships and the two Soviet-aligned ships are destroyed.

### 6 - Coastal Spear

- **Operating area:** Qiongzhou approaches near Haikou, centered at 20.075N, 110.875E; the center was shifted toward the coast to make the limited land representation relevant.
- **Blue objective:** Reach the corridor exit with a surviving surface ship and destroy the designated attackers.
- **Red:** Three designated PLAN ships, two required Soviet-aligned ships, finite air waves, and notional land assets: one Cross Slot radar, one four-round HY-2 launcher, a Soviet SA-2 gameplay proxy for HQ-2, and one Type 65 AAA unit.
- **Land role:** The SA-2 proxy is not a native HQ-2 model; a China nation override is unverified. Radar cueing, missile launch, gun engagement, and exact 2005 site/readiness are [UNKNOWN]. No land-site kill is required.
- **Allied:** Optional player-purchased Adelaide-class frigate. No required specific purchase.
- **Zones:** Convoy corridor and arrival area are authored graphics/trigger geometry; runtime behavior is [UNKNOWN].
- **Outcome:** Player surface-ship arrival and destruction of all three designated PLAN and two Soviet-aligned ships; the merchant is optional.

### 7 - Northern Intercept

- **Operating area:** Yellow Sea approaches near Qingdao, centered at 36.0N, 120.8E. The center was shifted toward the coast so the notional sites are within file-defined limits.
- **Blue objective:** Reach the marked area and destroy the designated North Sea Fleet ships.
- **Red:** Three designated PLAN ships, two required Soviet-aligned ships, finite air waves, one Cross Slot radar, two four-round HY-2 launchers, one Soviet SA-2/HQ-2 gameplay proxy, and one Type 65 AAA unit at notional coastal coordinates.
- **Land role:** This is a higher-presence tier than Mission 6. The SA-2 model is not a native HQ-2; the China override, detection, cueing, acquisition, launch, gun engagement, exact historical sites, and terrain placement are [UNKNOWN]. Land-unit kills are not objectives.
- **Zones:** Two search sectors and a patrol route [ASSESSMENT].
- **Outcome:** A player surface ship reaches the marked safe station and all three designated PLAN and two Soviet-aligned ships are destroyed; the support vessel is optional.

### 8 - Airfield Watch

- **Operating area:** Sea west of Kadena, centered at 26.35N 127.2E; the base is represented at its actual map coordinates.
- **Blue objective:** Protect the Kadena airbase land-unit asset and destroy the three designated PLAN and three Soviet-aligned ships.
- **Red:** Three designated PLAN ships, three required Soviet-aligned ships and finite air waves.
- **Support:** The base is a protected objective and is configured for Airbase Preparation; preparation, launch and recovery remain [UNKNOWN].
- **Land role:** No enemy land radar, SAM, or point-defence unit is deployed.
- **Outcome:** The Kadena asset survives and the three designated PLAN and three Soviet-aligned ships are destroyed.

### 9 - Strait Pressure

- **Operating area:** Northern Taiwan Strait approaches near Fujian, centered at 26.025N, 119.975E; the shift keeps the mission's maritime focus while bringing notional coastal assets within configured ranges.
- **Blue objective:** Reach the corridor with a surviving surface ship and disrupt the designated PLAN surface movement.
- **Red:** Three designated PLAN ships, three required Soviet-aligned ships, one Han submarine, finite air waves, two Cross Slot radars, two four-round HY-2 launchers, a Soviet SA-2/HQ-2 proxy and one Type 65 AAA unit.
- **Neutral:** Taiwan and civilian traffic remain noncombatant; no invasion is implied.
- **Land role:** This is the first strong post-Mission-7 coastal tier. Radar cueing, HY-2 acquisition/firing, SA-2 proxy override/engagement, AAA behavior and exact sites/readiness are [UNKNOWN]; land units are not required kills.
- **Zones:** Search corridor and exclusion policy/graphic [UNKNOWN].
- **Outcome:** A player surface ship reaches the destination and all three designated PLAN and three Soviet-aligned ships are destroyed; the merchant is optional.

### 10 - Pacific Shield

- **Operating area:** Zhejiang coastal approaches in the East China Sea, centered at 29.7N, 122.55E. The final scenario was shifted west and its contact geometry adjusted to place the strongest notional network within configured ranges; actual sea/terrain placement remains [UNKNOWN].
- **Blue objective:** Defend the reinforced coalition group, defeat the designated immediate threat and resolve the crisis.
- **Red:** Six designated PLAN combatants, three required Soviet-aligned ships, one Han submarine, finite air waves, and seven notional coastal units: two Cross Slot radars, three four-round HY-2 launchers, one Soviet SA-2/HQ-2 proxy and one Type 65 AAA unit.
- **Land role:** Strongest authored coastal tier. Radar, missile, SAM, faction-override, terrain and engagement behavior are [UNKNOWN]; the land units are not required kills and their coordinates are not historical battery claims.
- **Blue options:** Purchasable carrier, surface ships, submarines and aircraft; no required flagship or composition.
- **Zones:** One operational area, separate approach arcs and optional support orbits [ASSESSMENT]; no continuous coverage wall.
- **Outcome:** Victory on designated surface forces defeated and task force surviving. Defeat on no player vessels.
- **Pacing:** The offshore approach may require time compression; actual duration needs playtesting.

## Entity and zone classification

Ship deployment estimates cover the authored surface-ship start positions, with a separate circle for the distant AWACS escort; radar, missile and AAA outlines use the installed asset-definition maxima [FILE]. Visual/editor verification remains [UNKNOWN]. Every proposed zone must be classified as:

1. `Engine-supported gameplay zone` only after placement/trigger testing.
2. `Briefing-map graphic` for route, contact, destination or estimate labels.
3. `Estimated operational area` for radar, SAM and coastal missile ranges.

No map ring implies automatic detection, firing or entry restriction. Briefing outlines labelled `Estimated` are visual planning aids, not engine-enforced boundaries; HY-2's 50 nm file launch maximum is distinct from its 15 nm seeker-active range. No verified short-range Chinese SAM is staged, and Type 65 is AAA rather than an SAM. Shanghai, neutral Taipei and Kadena are facility point references only, with no defense radius inferred.

## Current authored forces by mission

This table summarizes the hostile units actually placed in the ten mission INIs. Use the mission INIs as the executable source for exact variants, positions, triggers and loadouts. The campaign's enemy roster is a reference list; it is not a dynamic-generation input.

| Mission | Chinese surface ships | Soviet-aligned surface ships | Submarines | Authored hostile aircraft entries | Coastal units |
|---|---|---|---|---|---:|
| 1 - Shipping Contact | 3 Type 053H3, 1 Type 052B | - | - | 4 J-7C (2 Strike, 2 AirToAir), 1 KJ-100A (Recon) | 1 |
| 2 - Taiwan Strait Lifeline | 2 Jianghu II, 3 Type 053H3, 1 Type 052B | - | - | 6 J-7C (2 Strike, 4 AirToAir), 1 KJ-100A (Recon) | 2 |
| 3 - Quiet Water | 2 Jianghu II, 3 Type 053H3, 1 Type 054, 1 Type 052B | 1 Udaloy, 1 Sovremenny | 1 Han-class | 4 J-7C (2 Strike, 2 AirToAir), 2 H-6D (AntiShip), 1 KJ-100A (Recon) | 3 |
| 4 - Northern Coastal Screen | 2 Jianghu II, 1 Type 053H3, 1 Type 054, 1 Type 052B | 1 Udaloy, 1 Sovremenny | - | 6 J-7C (2 Strike, 4 AirToAir), 2 H-6D (AntiShip), 1 KJ-100A (Recon) | 4 |
| 5 - Sensor Shadow | 3 Type 053H3, 1 Type 052B | 1 Udaloy, 1 Sovremenny | - | 4 J-7C (2 Strike, 2 AirToAir), 1 KJ-100A (Recon) | 1 |
| 6 - Coastal Spear | 1 Jianghu II, 2 Type 053H3, 1 Type 054, 1 Type 052B | 1 Udaloy, 1 Sovremenny | - | 4 J-7C (2 Strike, 2 AirToAir), 2 H-6D (AntiShip), 1 KJ-100A (Recon) | 4 |
| 7 - Northern Intercept | 2 Jianghu II, 2 Type 053H3, 1 Type 052B | 1 Udaloy, 1 Sovremenny | - | 6 J-7C (2 Strike, 4 AirToAir), 2 H-6D (AntiShip), 1 KJ-100A (Recon) | 5 |
| 8 - Airfield Watch | 1 Jianghu II, 1 Type 053H3, 2 Type 054, 1 Type 052B | 1 Udaloy, 1 Sovremenny, 1 Slava | - | 4 J-7C (2 Strike, 2 AirToAir), 2 H-6D (AntiShip), 2 J-10A (AirToAir), 1 KJ-100A (Recon) | 0 |
| 9 - Strait Pressure | 3 Type 053H3, 1 Type 054, 1 Type 052B | 1 Udaloy, 1 Sovremenny, 1 Slava | 1 Han-class | 6 J-7C (2 Strike, 4 AirToAir), 2 H-6D (AntiShip), 2 J-10A (AirToAir), 1 KJ-100A (Recon) | 6 |
| 10 - Pacific Shield | 6 Type 053H3, 2 Type 054, 1 Type 052B | 1 Udaloy, 1 Sovremenny, 1 Slava | 1 Han-class | 8 J-7C (2 Strike, 6 AirToAir), 4 H-6D (AntiShip), 4 J-10A (2 AirToAirIntercept, 2 Strike), 1 KJ-100A (Recon) | 7 |

Aircraft figures are authored mission entries, not a runtime-confirmed aircraft count. `Squadron1` is used for the listed airframes; each entry's named loadout is authored in the mission INI. Most hostile aircraft are initially disabled and enabled by timed triggers. The game has not been used to verify activation, sortie size, AI behavior, recovery or loadout stores. Surface-unit counts include fixed escort ships and do not imply that every ship is a required objective; read the mission objectives and triggers for target requirements.

The active campaign is China-focused, not China-only: its scenario also includes a fictional Soviet-aligned surface group beginning in Mission 3. No North Korean force is currently authored. Historical framing, variant/service-date limitations and evidence labels are in [Campaign-Reference.md](Campaign-Reference.md) and [the 2005 historical source](sea_power_2005_campaign_source_of_truth.md).

## Coastal-defense placements by mission

Coordinates below are the authored land-unit positions (latitude, longitude). They are scenario placements, not claims that a named historical battery occupied that exact site. The asset IDs and configured capabilities are described after the table.

| Mission | Authored coastal units and positions |
|---|---|
| 1 | Cross Slot radar at `19.425, 110.725` |
| 2 | Cross Slot radar at `24.575, 118.625`; Type 65 AAA at `24.725, 118.725` |
| 3 | Cross Slot radar at `30.025, 122.325`; HY-2 launcher at `30.025, 122.275`; Type 65 AAA at `29.975, 122.275` |
| 4 | Cross Slot radar at `36.067, 120.383`; HY-2 launcher at `36.075, 120.425`; SA-2/HQ-2 gameplay proxy at `36.125, 120.525`; Type 65 AAA at `36.125, 120.425` |
| 5 | Cross Slot radar at `30.025, 122.175` |
| 6 | Cross Slot radar at `20.025, 110.225`; HY-2 launcher at `19.975, 110.275`; SA-2/HQ-2 gameplay proxy at `19.975, 110.425`; Type 65 AAA at `20.050, 110.210` |
| 7 | Cross Slot radar at `36.067, 120.383`; HY-2 launchers at `36.075, 120.425` and `36.125, 120.475`; SA-2/HQ-2 gameplay proxy at `36.125, 120.525`; Type 65 AAA at `36.125, 120.425` |
| 8 | No hostile mainland coastal units; the friendly Kadena airfield is a separate protected objective. |
| 9 | Cross Slot radars at `26.050, 119.420` and `26.120, 119.480`; HY-2 launchers at `26.080, 119.450` and `26.125, 119.525`; SA-2/HQ-2 gameplay proxy at `26.000, 119.550`; Type 65 AAA at `26.040, 119.470` |
| 10 | Cross Slot radars at `30.025, 122.175` and `30.025, 122.275`; HY-2 launchers at `30.055, 122.235`, `30.040, 122.280` and `30.025, 122.325`; SA-2/HQ-2 gameplay proxy at `29.975, 122.275`; Type 65 AAA at `30.050, 122.210` |

### Asset capabilities and limits

- **Cross Slot (`wp_cross_slot`, Variant1):** Chinese-variant, surface-search radar. The installed sensor definition gives an 80 km maximum range (about 43.2 nm), data link, one target channel and one weapon channel. This is a file value, not verified detection, identification, tracking, data-sharing or missile-cueing behavior. No exact 2005 service date or real site is claimed.
- **HY-2 (`pla_hy-2_launcher`, Variant1):** Chinese launcher with four `plan_hy-2` rounds. The ammunition file gives FOC 1985, a 50 nm maximum launch range and a 15 nm active-seeker range. The launcher definition has visual sensing; radar cueing, acquisition, firing and practical range are unverified.
- **SA-2/HQ-2 proxy (`wp_sam_site_sa-2`, Variant1):** Soviet SA-2 model with a China nation override, used only as a limited gameplay stand-in for a legacy HQ-2 layer. It is not a native Chinese HQ-2 asset. Faction override, detection, acquisition, firing and terrain behavior are unverified.
- **Type 65 (`pla_aaa_type65`, Variant1):** Chinese-variant local point-defence gun with two 37 mm guns; the ammunition file gives a 3.5 km maximum range. It is AAA, not a short-range SAM. Its 2005 availability, local siting and runtime engagement are unverified.

There is no selected, verified 2005 Chinese short-range SAM in the current inventory. The YJ-62 shore launcher is excluded because its ammunition file gives IOC 2010/FOC 2015; HY-3 is excluded because the inspected game text says it was not adopted. The S-300/SAM proxy considered during screening is not presented as a verified Chinese system. No continuous coastal coverage, facility-defense radius, automatic cueing or land-unit kill objective is implied. Map outlines use installed-file maxima as visual estimates only.

### Terrain and validation limits

The validator samples an installed 0.05-degree terrain raster and the authored design records additional route sampling. These checks screen coordinates; they do not prove the game/editor terrain, model placement, unit appearance, radar/weapon behavior or trigger behavior. The exact coordinates, mission centers and estimated map ranges remain subject to in-game confirmation. See the static-validation status in [Tasks.md](Tasks.md).

### Source files

- Mission force and coastal placements: `campaigns/pacific-shield/missions/*.ini`
- Fixed force reference: `campaigns/pacific-shield/enemy_theater_roster.ini`
- Unit, variant and historical evidence: [Campaign Reference](Campaign-Reference.md), [Unit-Inventory.csv](../Unit-Inventory.csv), and [2005 source of truth](sea_power_2005_campaign_source_of_truth.md)
