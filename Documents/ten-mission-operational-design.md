# Pacific Shield Ten-Mission Operational Design

Evidence labels: `[DOCUMENTED]` historical or repository fact; `[ASSESSMENT]` reasoned design; `[GAMEPLAY]` supported by a mission/engine pattern but not runtime-proven; `[UNKNOWN]` not verified.

## Balance and terrain update

The mission sheets below describe the earlier design. Current files have four airborne J-7s in Missions 1-3 and four J-7s plus two H-6D anti-ship bombers in Missions 4-10. These are finite pre-positioned aircraft, not recurring sorties. Enemy surface groups have been moved farther from the player anchor and contact outlines recalculated. Each mission adds an optional PLAN warship, with two added in Mission 10; existing designated-ship objectives are unchanged. Mission 9 also reroutes the merchant and other traffic, while keeping its original three designated targets and merchant-arrival objective.

Every mission now configures a friendly airfield for player airbase preparation: Clark in Missions 1 and 6, Tsuiki in Missions 4 and 7, and Kadena otherwise. Clark and Tsuiki are assumed coalition-access sites in this fictional scenario, not claims of U.S. ownership. Aircraft must be available to the player, and distance may limit their usefulness; preparation, launch and recovery are unverified.

Estimated threat outlines are now configured for both campaign and briefing maps. Deployment rectangles and authored surface routes have been screened against the installed low-resolution terrain raster. The validator samples surface routes and warns about land crossings; raster checks do not replace in-game terrain, deployment, airbase, weapon or balance tests.

## Campaign timeline

| # | Date / time | Area | Escalation and operation |
|---|---|---|---|
| 1 | 3 Oct 2005, 1400 mission time | Hainan coastal approaches, 19.1N 111.4E | Investigate PLAN interceptions with one notional coastal-surveillance radar. |
| 2 | 8 Oct 2005, 1400 mission time | Taiwan Strait near Fujian, 24.5N 119.4E | Protect one merchant and defeat four PLAN raiders amid a radar and point-defence presence. |
| 3 | 12 Oct 2005, 1400 mission time | Zhejiang coastal approaches, 29.8N 122.9E | Protect an Australian relief auxiliary amid a small radar/HY-2/AAA group. |
| 4 | 16 Oct 2005, 1200 mission time | Yellow Sea near Qingdao, 36.0N 121.0E | Protect a reinforcement transport near a limited layered coastal group. |
| 5 | 20 Oct 2005, 1000 mission time | Zhoushan approaches, East China Sea, 30.0N 122.55E | Break a two-ship patrol near a notional Chinese Cross Slot surface-surveillance radar; no SAM or coastal missile is deployed. |
| 6 | 24 Oct 2005, 1400 mission time | Qiongzhou approaches near Haikou, 20.075N 110.875E | Protect one reinforcement merchant and defeat three PLAN ships near a limited notional radar/HY-2/HQ-2-proxy/AAA group. |
| 7 | 28 Oct 2005, 0800 mission time | Yellow Sea approaches near Qingdao, 36.0N 120.8E | Protect an Australian support vessel and defeat three PLAN ships near an expanded radar/HY-2/HQ-2-proxy/AAA group; no North Korean forces. |
| 8 | 1 Nov 2005, 1300 mission time | West of Kadena, 26.35N 127.2E | Protect the represented Kadena land-unit asset and destroy three PLAN ships. |
| 9 | 5 Nov 2005, 0600 mission time | Northern Taiwan Strait near Fujian, 26.025N 119.975E | Protect coalition shipping and defeat three PLAN combatants amid an expanded coastal group. |
| 10 | 10 Nov 2005, 1400 mission time | Zhejiang coastal approaches, East China Sea, 29.7N 122.55E | Defeat six PLAN surface combatants near the campaign's strongest notional coastal-defence group; submarine and aircraft kills are optional. |

No mission teleports units. Dates leave time for trackable transit and refit, but exact player task-group basing and readiness remain [UNKNOWN] until save/reload behavior is tested. Player assets survive through the campaign; retained losses and ammunition are game-persistent only after runtime confirmation.

The authored mission difficulty ratings are 3/5 for Missions 1-2, 4/5 for Missions 3-8, and 5/5 for Missions 9-10; campaign rating is 4/5. These file-level ratings and increased late-campaign threat profiles are intended to raise pressure, but actual balance and star display remain [UNKNOWN] until play-tested.

## Global orders of battle

**Blue:** U.S. carrier, surface, submarine and aircraft assets plus optional Japan/Australia units already defined in the coalition roster.

**Red:** Fixed PLAN surface groups use locally dated 053H3 variants 1-4, Type 054 variants 1-2, and Jianghu II variants 1-2; Han submarines appear in missions 3, 9 and 10; finite J-7C Squadron1 flights are used. Coastal presence scales from one to four units in Missions 1-4; Mission 5 is intentionally sensor-focused with one radar, then Missions 6, 7, 9 and 10 use 4, 5, 6 and 7 units. Mission 10 has two Cross Slot radars, three HY-2 launchers, one SA-2 proxy for HQ-2 and one Type 65 AAA unit. Mission 8 remains beyond plausible mainland coverage. Sites are scenario assumptions, not verified historical coordinates; no continuous air-defence or missile-coverage claim is made. No Type 052C or Project 956EM hull, North Korean force, or J-10A is authored.

**Neutral/third party:** Merchant, fishing and civilian air traffic. Taiwan remains neutral. Australian-named relief/support vessels are civilian/auxiliary mission entities, not RAN warships. No Japanese facility or scripted Australian combat escort is deployed; an Adelaide-class ship remains an optional player roster purchase.

## Mission sheets

### 1 - Shipping Contact

- **Operating area:** Hainan coastal approaches; 19.1N, 111.4E.
- **Blue objective:** Identify and destroy the small South Sea Fleet patrol; preserve at least one deployable player vessel.
- **Red:** Two 053H3 frigates and limited J-7 reaction flights.
- **Land role:** One notional China-variant Cross Slot radar. Its configured 80 km maximum does not establish detection or cueing; exact siting is not claimed.
- **Difficulty/pacing:** 45-60 minutes; stagger the air threat 10-15 minutes after opening contact.
- **Zones:** Engine-supported deployment zone [UNKNOWN]; operating and possible contact areas are map graphics [ASSESSMENT].
- **Outcome:** Victory on both designated frigates destroyed. Defeat on no player vessels. Neutral loss penalty [UNKNOWN].
- **Continuity:** A first victory supplies 250 points and 250 cap.

### 2 - Taiwan Strait Lifeline

- **Operating area:** Taiwan Strait approaches near Fujian, 24.5N 119.4E.
- **Blue objective:** Escort one designated merchant north and destroy the raider formation.
- **Red:** Four PLAN ships and two finite J-7 flights.
- **Land role:** One Cross Slot radar and one Type 65 AAA unit represent light surveillance and local point defence. Their dates, sites and runtime effect remain [UNKNOWN].
- **Support:** One designated merchant and neutral traffic; no Japanese airbase or Australian combat escort is deployed.
- **Zones:** One convoy route, one arrival line and three search sectors; patrol/search zones are graphics unless triggers are proven [GAMEPLAY].
- **Outcome:** Merchant arrives and all designated raiders destroyed.
- **Continuity:** 400 points/cap; no Australian purchase is required.

### 3 - Quiet Water

- **Operating area:** Zhejiang coastal approaches, centered at 29.8N, 122.9E, with one auxiliary rendezvous and surrounding ASW sector.
- **Blue objective:** Protect an assigned auxiliary, classify contacts and defeat or dissuade a submarine and limited surface scout.
- **Red:** One Han-class submarine, five designated PLAN surface ships, and two finite J-7 flights.
- **Land role:** One Cross Slot radar, one four-round HY-2 launcher and one Type 65 AAA unit; no land-unit kill is required. Radar cueing, missile acquisition/firing, AAA engagement and exact sites/readiness are [UNKNOWN].
- **Blue options:** Carrier/air/ASW assets or a surface-only fleet; a purchased submarine is useful but cannot be mandatory [BLOCKER].
- **Zones:** Deployment and ASW search sectors [UNKNOWN]; no automatic omniscient detection.
- **Outcome:** Auxiliary reaches its marked area and all five designated surface ships are destroyed; submarine/aircraft kills are optional.
- **Continuity:** 600 points/cap.

### 4 - Northern Coastal Screen

- **Operating area:** Yellow Sea approaches near Qingdao, centered at 36.0N, 121.0E.
- **Blue objective:** Protect the reinforcement route and destroy the North Sea Fleet attack group.
- **Red:** Three PLAN ships and two finite J-7 flights.
- **Support:** Australian-chartered transport is a neutral mission entity; no Japanese land-based unit is used.
- **Land role:** One Cross Slot radar, one four-round HY-2 launcher, a Soviet SA-2/HQ-2 gameplay proxy and one Type 65 AAA unit form a limited layered presence. China override, engagement and terrain are [UNKNOWN].
- **Zones:** Route, forward patrol and air intercept area; no continuous air-defence wall.
- **Outcome:** Corridor survives and designated surface threat is destroyed.

### 5 - Sensor Shadow

- **Operating area:** Zhoushan approaches in the East China Sea, centered at 30.0N, 122.55E. The center was shifted toward the coast so the represented site is within the database radar range; it is not the previous offshore operating area.
- **Blue objective:** Clear the maritime approach and break the designated surface patrol.
- **Red:** Two PLAN surface ships and two finite J-7 flights, with one notional coastal radar site.
- **Land role:** One notional China-variant Cross Slot radar at 30.025N, 122.175E; the game file identifies an 80 km surface-search maximum. No SAM or coastal missile is deployed.
- **Zones:** Search/contact areas are briefing graphics, not automatic detection or cueing. Radar tracks and any data link remain [UNKNOWN].
- **Outcome:** Both designated surface ships are destroyed.

### 6 - Coastal Spear

- **Operating area:** Qiongzhou approaches near Haikou, centered at 20.075N, 110.875E; the center was shifted toward the coast to make the limited land representation relevant.
- **Blue objective:** Escort a reinforcement convoy through one defended sector.
- **Red:** Three PLAN ships, two finite J-7 flights, and notional land assets: one Cross Slot radar, one four-round HY-2 launcher, a Soviet SA-2 gameplay proxy for HQ-2, and one Type 65 AAA unit.
- **Land role:** The SA-2 proxy is not a native HQ-2 model; a China nation override is unverified. Radar cueing, missile launch, gun engagement, and exact 2005 site/readiness are [UNKNOWN]. No land-site kill is required.
- **Allied:** Optional player-purchased Adelaide-class frigate. No required specific purchase.
- **Zones:** Convoy corridor and arrival area are authored graphics/trigger geometry; runtime behavior is [UNKNOWN].
- **Outcome:** Merchant arrival and destruction of all three designated PLAN ships.

### 7 - Northern Intercept

- **Operating area:** Yellow Sea approaches near Qingdao, centered at 36.0N, 120.8E. The center was shifted toward the coast so the notional sites are within file-defined limits.
- **Blue objective:** Identify and stop a North Sea Fleet surface movement before it reaches a friendly support vessel.
- **Red:** Three PLAN ships, two finite J-7 flights, one Cross Slot radar, two four-round HY-2 launchers, one Soviet SA-2/HQ-2 gameplay proxy, and one Type 65 AAA unit at notional coastal coordinates.
- **Land role:** This is a higher-presence tier than Mission 6. The SA-2 model is not a native HQ-2; the China override, detection, cueing, acquisition, launch, gun engagement, exact historical sites, and terrain placement are [UNKNOWN]. Land-unit kills are not objectives.
- **Zones:** Two search sectors and a patrol route [ASSESSMENT].
- **Outcome:** Support vessel reaches its marked safe station and all three designated PLAN ships are destroyed.

### 8 - Airfield Watch

- **Operating area:** Sea west of Kadena, centered at 26.35N 127.2E; the base is represented at its actual map coordinates.
- **Blue objective:** Protect the Kadena airbase land-unit asset and destroy the three designated PLAN ships.
- **Red:** Three PLAN ships and two finite J-7 flights.
- **Support:** The base is only a protected objective; Airbase Preparation, launch, recovery and recurring sorties are not required and remain [UNKNOWN].
- **Land role:** No enemy land radar, SAM, or point-defence unit is deployed.
- **Outcome:** The Kadena asset survives and the three designated PLAN ships are destroyed.

### 9 - Strait Pressure

- **Operating area:** Northern Taiwan Strait approaches near Fujian, centered at 26.025N, 119.975E; the shift keeps the mission's maritime focus while bringing notional coastal assets within configured ranges.
- **Blue objective:** Disrupt an escorted PLAN surface movement and preserve coalition shipping.
- **Red:** Three PLAN surface ships, one Han submarine, two finite J-7 flights, two Cross Slot radars, two four-round HY-2 launchers, a Soviet SA-2/HQ-2 proxy and one Type 65 AAA unit.
- **Neutral:** Taiwan and civilian traffic remain noncombatant; no invasion is implied.
- **Land role:** This is the first strong post-Mission-7 coastal tier. Radar cueing, HY-2 acquisition/firing, SA-2 proxy override/engagement, AAA behavior and exact sites/readiness are [UNKNOWN]; land units are not required kills.
- **Zones:** Search corridor and exclusion policy/graphic [UNKNOWN].
- **Outcome:** Escorting combatants defeated or driven from the corridor and friendly shipping survives.

### 10 - Pacific Shield

- **Operating area:** Zhejiang coastal approaches in the East China Sea, centered at 29.7N, 122.55E. The final scenario was shifted west and its contact geometry adjusted to place the strongest notional network within configured ranges; actual sea/terrain placement remains [UNKNOWN].
- **Blue objective:** Defend the reinforced coalition group, defeat the designated immediate threat and resolve the crisis.
- **Red:** Six PLAN surface combatants, one Han submarine, two finite pre-positioned J-7 aircraft, and seven notional coastal units: two Cross Slot radars, three four-round HY-2 launchers, one Soviet SA-2/HQ-2 proxy and one Type 65 AAA unit.
- **Land role:** Strongest authored coastal tier. Radar, missile, SAM, faction-override, terrain and engagement behavior are [UNKNOWN]; the land units are not required kills and their coordinates are not historical battery claims.
- **Blue options:** Purchasable carrier, surface ships, submarines and aircraft; no required flagship or composition.
- **Zones:** One operational area, separate approach arcs and optional support orbits [ASSESSMENT]; no continuous coverage wall.
- **Outcome:** Victory on designated surface forces defeated and task force surviving. Defeat on no player vessels.
- **Pacing:** 60-75 minutes may be accepted for the finale.

## Entity and zone classification

Ship deployment ellipses use the authored surface-ship start positions; radar, missile and AAA outlines use the installed asset-definition maxima [FILE]. Visual/editor verification remains [UNKNOWN]. Every proposed zone must be classified as:

1. `Engine-supported gameplay zone` only after placement/trigger testing.
2. `Briefing-map graphic` for route, contact, destination or estimate labels.
3. `Estimated operational area` for radar, SAM and coastal missile ranges.

No map ring implies automatic detection, firing or entry restriction. Briefing outlines labelled `Estimated` are visual planning aids, not engine-enforced boundaries; HY-2's 50 nm file launch maximum is distinct from its 15 nm seeker-active range. No verified short-range Chinese SAM is staged, and Type 65 is AAA rather than an SAM. Shanghai, neutral Taipei and Kadena are facility point references only, with no defense radius inferred.
