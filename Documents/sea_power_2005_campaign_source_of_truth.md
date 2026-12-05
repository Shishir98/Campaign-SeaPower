# SEA POWER — 2005 USA vs China Campaign
## Historical and Operational Source of Truth

**Document status:** Initial campaign reference (v1.0)  
**Time setting:** Calendar year 2005  
**Primary use:** Reference for AI-assisted campaign design, mission generation, force placement, and review  
**Scope:** Western Pacific, with the Taiwan Strait and the East China Sea as the default high-tension theatre; the Yellow Sea and South China Sea are included as connected regional operating areas.

> **Use with the current project:** This is a historical/evidence reference, not the active mission plan or order of battle. The current campaign is the ten-mission Pacific Shield design in [Campaign-Design.md](Campaign-Design.md); its Soviet-aligned force is an explicitly fictional alternate-history element.

---

## 1. Purpose and rules for using this document

This document is the campaign's common reference for what forces existed in 2005, how they were generally organised, what their broad roles were, and how the campaign should represent their presence in the theatre. It is intended to stop AI-generated missions from placing units randomly, using equipment from the wrong decade, or giving either side capabilities that did not exist in 2005.

### 1.1 Authority order

When generating or editing a mission, follow this order:

1. **The campaign's declared date and scenario premise.** The date is 2005 unless a mission explicitly states otherwise.
2. **The actual Sea Power installation/mod database.** This determines which platforms, sensors, weapons, and aircraft are available in the game and the values the game uses for them.
3. **This source-of-truth document.** Use it for historical context, force roles, deployment logic, and plausible patterns.
4. **Mission-specific requirements.** A mission may deliberately create an unusual concentration of forces, but it must explain why in its briefing or design notes.
5. **AI assumptions.** Assumptions are allowed only when clearly labelled. They must not silently become historical facts.

### 1.2 Evidence labels

Every important historical or scenario claim should be understood using one of these labels:

- **[DOCUMENTED]** Supported by a cited historical source or contemporary assessment.
- **[ASSESSMENT]** A reasonable interpretation of several sources, but not a verified unit-by-unit deployment record.
- **[GAMEPLAY]** A deliberate abstraction to make the campaign readable and playable.
- **[UNKNOWN]** Public evidence is insufficient to specify the detail confidently. Do not invent precision.

AI-generated mission notes should retain these labels where the distinction matters.

### 1.3 Non-negotiable AI rules

- Do not use post-2005 platforms, weapons, sensors, doctrine labels, or command systems unless a mission explicitly identifies them as anachronistic or fictional.
- Do not treat national inventory totals as forces that can all appear in one local battle.
- Do not place every ship, aircraft, submarine, or missile unit on the map at once.
- Do not create a perfect, continuous air-defence or anti-ship coverage bubble along an entire coastline.
- Do not give a unit a weapon merely because a later variant of that platform carried it. Check the 2005 fit and the game's database.
- Do not assume that a detected contact is automatically identified, continuously tracked, or within a weapon's engagement envelope.
- Do not invent exact unit positions, readiness levels, sortie rates, or battery coordinates when the sources do not establish them.
- Keep nuclear weapons outside ordinary mission play unless the campaign's escalation premise explicitly calls for them.

---

## 2. Strategic setting and balance in 2005

### 2.1 Broad strategic picture

**[DOCUMENTED / ASSESSMENT]** In 2005, the People's Liberation Army (PLA) was modernising rapidly, but its most relevant regional advantages were still strongly tied to the mainland: nearby airfields, land-based missile forces, coastal surveillance, shore-based air defence, submarines, and the ability to concentrate forces close to the Chinese coast. The PLA Navy (PLAN) was not yet a carrier navy and did not have the modern, mature blue-water force structure seen in later decades.

**[DOCUMENTED / ASSESSMENT]** The United States had a much more mature expeditionary naval and air-power system in the Western Pacific. Its advantages included carrier aviation, Aegis-equipped surface combatants, nuclear-powered attack submarines, long-range aviation, tankers, logistics, and established forward bases and access arrangements. Those advantages did not mean that every U.S. asset was permanently present or immediately available in a crisis.

### 2.2 The central asymmetry the campaign should preserve

| Area | China in 2005 | United States in 2005 |
|---|---|---|
| Geographic advantage | Strong near the mainland and in nearby seas | Strong forward presence, but dependent on distance, access, and logistics |
| Naval aviation | Land-based naval/air-force aviation; no operational Chinese aircraft carrier | Mature carrier air wings and forward-deployed carrier operations |
| Surface fleet | Mixed fleet: older ships plus a smaller number of modern imported/domestic combatants | Modern multi-role surface combatants, including Aegis cruisers and destroyers |
| Submarines | Significant diesel-electric force plus a smaller nuclear-powered force | Mature nuclear-powered attack-submarine capability |
| Air defence | Concentrated land-based SAM coverage around important areas; uneven capability elsewhere | Layered ship-based and land-based air defence, with strong carrier airborne early warning |
| Long-range strike | Regional ballistic-missile force; developing precision-strike capabilities | Carrier strike aircraft and long-range bombers, with precision weapons and extensive support infrastructure |
| Sustained operations | Strongest close to mainland bases; limitations in long-range joint sustainment | Better ability to sustain expeditionary operations, but vulnerable to distance, force availability, and access constraints |

This is a strategic-level comparison, not a claim that one side automatically wins any engagement.

### 2.3 Default theatre assumption

Unless the campaign's existing mission files define another location, use this geographic framework:

- **Primary:** Taiwan Strait and adjacent East China Sea approaches.
- **Secondary:** Philippine Sea and Western Pacific approaches east of Taiwan and the Ryukyu chain.
- **Northern supporting area:** Yellow Sea and approaches toward the Korean Peninsula.
- **Southern supporting area:** Northern South China Sea and approaches toward the Luzon Strait.

The campaign can use only a subset of these areas in an individual mission. Do not add Taiwan, Japan, South Korea, or other third parties as combatants unless the campaign premise says they have entered the conflict. Their bases and airspace may still matter politically and geographically.

---

## 3. Chinese force structure and deployment logic

### 3.1 PLAN fleet organisation

**[DOCUMENTED]** The PLAN was organised into three major fleets:

- **North Sea Fleet:** Headquarters and principal home port at Qingdao; associated with the Yellow Sea and Bohai approaches.
- **East Sea Fleet:** Headquarters in the Shanghai/Ningbo area; geographically relevant to the East China Sea and Taiwan Strait.
- **South Sea Fleet:** Headquartered in Guangdong; geographically relevant to the South China Sea.

A 2005 U.S. Naval Institute account describes the North Sea Fleet as organised into destroyer/frigate divisions, nuclear- and conventional-submarine divisions, an amphibious division, fast-attack craft divisions, and a fleet air arm. It also describes PLAN units operating in task units and task groups, sometimes alongside other fleets **[3]**.

**Campaign rule:** Allocate Chinese naval forces by fleet and geography. The East Sea Fleet should normally provide the largest share of Chinese naval forces for a Taiwan Strait/East China Sea crisis. North Sea and South Sea Fleet units should appear only when there is a campaign-level reason to transfer or commit them. Their appearance should not be instantaneous or cost-free.

### 3.2 Chinese surface fleet

**[DOCUMENTED]** The 2005-era surface force was a mixed inventory. It included older Luda-class destroyers and Jianghu/Jiangwei frigates, as well as more capable Luhu/Luhai designs and imported Russian Sovremenny-class destroyers. Newer ships were entering service, but the fleet should not be represented as uniformly modern.

A retrospective Congressional Research Service report, drawing on Office of Naval Intelligence data, gives a 2005 estimate of approximately **21 destroyers and 43 frigates**. These are national inventory estimates, not the number available for one campaign operation or the number ready for immediate combat **[4]**.

The Russian Sovremenny-class ships were important anti-surface combatants because of their SS-N-22/Sunburn anti-ship missiles. Do not give that weapon to unrelated Chinese ships. The 2005 fleet also operated a variety of older and newer ship-launched anti-ship missiles; exact fits must be checked ship by ship **[4, 7]**.

**Campaign rules:**

- Use a varied mix of older and newer hulls. Do not make every Chinese surface group a modern missile destroyer group.
- Older ships should have more limited air-defence and sensor capability than the newest ships in the scenario database.
- Modern Russian-supplied combatants should be scarce and treated as valuable high-end assets.
- Small missile craft and coastal patrol forces belong primarily in littoral or local-defence roles, not as substitutes for large ocean-going escorts.
- Use auxiliaries and replenishment ships where a task group is expected to remain at sea for an extended period.

### 3.3 Chinese submarines

**[DOCUMENTED]** Retrospective ONI-derived figures cited by CRS estimate that the PLAN had approximately **51 diesel-electric attack submarines, 6 nuclear-powered attack submarines, and 2 ballistic-missile submarines in 2005**. These totals include a mixture of designs, ages, and readiness levels; they are not a count of modern, equally capable boats **[4]**.

**Campaign rules:**

- Diesel-electric submarines should be a major part of China's near-seas threat. Represent them as regional assets rather than as continuously deployed global hunters.
- Nuclear-powered attack submarines may be used for longer-range patrols, but should remain a smaller part of the force.
- Older submarine classes should not receive the quietness, sensors, weapons, or endurance of later designs.
- Do not assume that every submarine has a current firing solution on every surface group it detects.
- Where the game supports it, account for transit, patrol areas, uncertainty, and limited contact-quality information rather than placing a submarine directly on top of its intended target.

### 3.4 Chinese naval aviation and land-based air power

**[DOCUMENTED]** The 2005-era PLAN air arm and PLAAF included a broad mix of older aircraft and a growing number of more capable Russian-origin and domestic aircraft. The North Sea Fleet's air arm was reported to operate H-6D bombers, J-7 and J-8 fighters, Q-5 attack aircraft, and Z-8/Z-9 helicopters, while Su-27 and Su-30 aircraft were replacing some older fighters **[3]**.

For campaign purposes, relevant 2005-era aircraft families may include:

- **Fighters/interceptors:** J-7, J-8, Su-27SK, Su-30 variants, and J-10 only where the exact 2005 date and the scenario's order of battle support their availability.
- **Strike/attack:** Q-5, JH-7, and suitable H-6 variants where their role and fit are supported by the game database.
- **Maritime strike:** H-6D and other specifically verified maritime-strike aircraft/variants. Do not assume all H-6s are anti-ship platforms.
- **Support:** Helicopters and maritime patrol/reconnaissance assets only when a verified 2005 platform and in-game unit are available.

**[ASSESSMENT]** Chinese land-based aviation should be the main source of fighter cover over the mainland coast and nearby waters. Its reach, persistence, and coordination should generally decline as it moves farther from mainland support. The campaign should portray improving capability, but not a fully mature, always-on airborne command, tanker, and precision-strike network.

**Campaign rules:**

- Base aircraft near their relevant military region and intended operating area.
- Use a mixture of alert/intercept flights, local combat air patrols, maritime strike, and limited strike packages where the scenario warrants them.
- Do not create endless fighter patrols. Aircraft availability must be limited by squadron size, serviceability, turnaround, and fuel.
- Do not give the Chinese side unlimited tanker support or persistent AEW coverage.
- Use older fighters in larger numbers only where the mission is meant to represent mass and local presence; do not treat them as equal to modern fighters in sensors, weapons, or survivability.

---

## 4. Chinese land-based missile and air-defence systems

### 4.1 Short-range ballistic missiles

**[DOCUMENTED]** The U.S. Department of Defense's 2006 report, describing the situation by late 2005, estimated that China had deployed approximately **710–790 mobile CSS-6 and CSS-7 short-range ballistic missiles** to garrisons opposite Taiwan. The report described continuing growth and improvements in range and accuracy **[2]**.

This figure is a national/theatre-level estimate for a Taiwan contingency. It is not an instruction to place hundreds of launchers in a mission. It also does not mean all missiles are conventional, ready, or available to a particular local commander.

**Campaign rules:**

- If the campaign includes a Taiwan-related crisis, conventional SRBM capability may be represented as a strategic pressure or limited strike capability, subject to the mission's escalation rules.
- Use the game's actual 2005-appropriate weapon entries and target rules. Do not invent modern precision or penetration performance.
- Do not use later missiles such as DF-21D anti-ship ballistic missiles as operational 2005 weapons.
- Do not mix conventional theatre missile use with strategic nuclear forces unless the mission explicitly deals with nuclear escalation.

### 4.2 Coastal anti-ship missile batteries

**[DOCUMENTED / UNKNOWN]** China had a long-standing coastal anti-ship missile capability, including older HY-series systems. Contemporary and historical sources also describe ship-, aircraft-, and coastal-launched anti-ship missile families **[7]**. However, open sources do not consistently establish the exact 2005 inventory, readiness, location, and fire-control arrangement of every coastal battery.

For a conservative 2005 representation:

- Legacy **HY-2/Silkworm-family** coastal defence systems may be used where supported by the campaign database and the chosen theatre.
- **HY-3** supersonic coastal anti-ship capability may be included only if the scenario's selected 2005 source and game database support it.
- Do not assume that every later YJ-family missile was already fielded as a shore battery in 2005.
- Do not assume that a missile's maximum published range equals the area in which a battery can reliably detect, identify, track, and engage a target.

**Deployment logic [ASSESSMENT / GAMEPLAY]:**

- Batteries should be associated with important coastal sectors, naval approaches, major ports, or defended maritime corridors.
- Use a small number of meaningful defended sectors rather than a continuous wall of launchers.
- Separate the launcher site from the sensor/command element where the mission design supports that distinction.
- Represent gaps in coverage, uncertainty, reload limitations, and vulnerability to loss of supporting sensors.
- Do not place batteries at arbitrary map points simply to create a weapon threat.

### 4.3 Ground-based air defence

**[DOCUMENTED]** By 2004, China had received the final shipment of four S-300PMU-1/SA-20 surface-to-air missile battalions from Russia, according to the 2005 U.S. Department of Defense report. The same report discusses the fielding of the FM-90 short-range surface-to-air missile system. Older HQ-2/SA-2 systems remained part of the broader air-defence picture. The presence of these systems did not mean that China had a uniform, seamless, modern integrated air-defence network over every coastal province **[1]**.

Use the following broad categories:

| Layer | 2005-era representation | Campaign role |
|---|---|---|
| Long-/medium-range SAM | Limited S-300PMU-1 sites; legacy HQ-2 where appropriate | Defend selected high-value areas and important approaches |
| Short-range SAM | FM-90 and other verified short-range systems | Local defence of airfields, ports, command sites, or SAM clusters |
| Point defence | AAA and MANPADS where supported by the database | Protect individual facilities and ground units at close range |
| Early warning | Ground radar sites and reporting networks | Provide warning and cueing, not perfect identification of every contact |

**Campaign rules:**

- Concentrate the most capable SAMs around a limited number of important assets, not uniformly along the coastline.
- Use short-range systems and AAA to defend selected local sites; do not let them create a theatre-wide umbrella.
- SAM coverage must depend on the game's sensor, radar, terrain, and weapon mechanics.
- Do not assign later systems such as HQ-9 in large numbers, HQ-22, HQ-16, S-400, or modern integrated systems to 2005 units unless the campaign intentionally uses an alternate-history mod.
- A SAM site should have a defensible purpose: protect a base, port, radar/command node, missile facility, or important urban/industrial centre.
- Air-defence units should not all be fully active and perfectly coordinated at mission start unless the scenario explains why.

---

## 5. United States forces and deployment logic

### 5.1 Forward naval presence

**[DOCUMENTED]** The USS *Kitty Hawk* (CV-63), with Carrier Air Wing Five (CVW-5), was forward-deployed to Yokosuka, Japan, in 2005. Its 2005 operating periods included Western Pacific deployments and exercises. This provides a strong historical anchor for a U.S. carrier presence in a 2005 Western Pacific campaign, but it does not mean the carrier should be placed at sea in every mission **[6]**.

**Campaign rules:**

- Use one forward-deployed carrier group as a plausible baseline for a regional crisis, unless the scenario timeline justifies reinforcement by another carrier.
- Build the carrier group as a coherent formation: carrier, appropriate escorts, and supporting submarine/logistics elements where the mission calls for them.
- The carrier's location should reflect the campaign timeline, operating area, threat level, and mission objective. It should not be permanently parked next to the Chinese coast.
- Keep the carrier air wing's aircraft mix consistent with the specific 2005 CVW-5 fit or the exact game database entries. Do not substitute later Super Hornet-era or modern aircraft without checking the date.
- Carrier operations require a supporting screen and a usable operating area. Avoid generating a lone carrier with no supporting ships unless that is a deliberate scenario setup.

### 5.2 U.S. surface and submarine forces

**[ASSESSMENT]** U.S. surface formations should generally be more capable of sustained blue-water operations than Chinese surface groups in this period. A carrier strike group may include Aegis-equipped Ticonderoga-class cruisers and Arleigh Burke-class destroyers, along with other escorts as historically and scenario-appropriate. U.S. nuclear-powered attack submarines provide an additional independent undersea capability.

**Campaign rules:**

- Make escorts serve recognisable roles: area/local air defence, anti-submarine warfare, surface warfare, and close protection.
- Do not give every escort identical weapons or sensors; use the specific ship's 2005 fit from the game database.
- Submarines should have independent patrol assignments and uncertain contact pictures, not function as omniscient scouts.
- Include replenishment, logistics, and transit constraints for longer operations.

### 5.3 U.S. land-based air power and regional bases

**[DOCUMENTED]** The United States maintained major forward air infrastructure in Japan and South Korea. In addition, Guam's Andersen Air Force Base supported bomber deployments: B-52s began continuous deployments there in February 2004, and U.S. officials reported B-2 operations from Andersen in April 2005. F-15 fighters also temporarily deployed to Andersen in April 2005. These examples show that Guam was an important bomber and rotational deployment location, but do not justify treating every aircraft type as permanently stationed there **[5]**.

Potential regional bases to represent when present in the mission's geography and political premise include:

- **Japan:** Kadena, Misawa, Yokota, and other relevant U.S./host-nation facilities.
- **South Korea:** Osan and Kunsan, subject to the campaign's political premise and basing permissions.
- **Guam:** Andersen AFB for bomber rotations, support, and long-range operations.
- **Carrier:** CVW-5 operating from *Kitty Hawk* rather than being treated as a land-based squadron.

**Campaign rules:**

- Distinguish permanent forward-based units from rotational or temporary deployments.
- Do not assume every base is politically available in every mission. Access may be restricted, delayed, or denied by the campaign premise.
- Aircraft operating from Japan, Korea, or Guam need realistic transit and support assumptions.
- Long-range bomber missions should account for tanker support, weapon availability, mission turnaround, and the fact that bomber presence may be rotational.
- Do not place modern stealth fighters, modern ISR drones, or post-2005 aircraft at these bases.

---

## 6. Air-power deployment patterns

This section describes mission-design patterns. It is not a claim that a specific historical unit used a particular formation on a particular date.

### 6.1 China: air defence and maritime strike

A plausible Chinese air posture for a regional crisis should include a mixture of:

- **Local air defence/interception:** Fighters operating from mainland bases to protect important airfields, ports, coastal areas, and naval units.
- **Combat air patrol:** Limited-duration patrols over selected approaches or defended sectors. Patrols must rotate and return to base.
- **Maritime strike:** H-6D or other verified maritime-strike aircraft, supported by appropriate reconnaissance and fighter cover where the mission warrants it.
- **Tactical strike:** Q-5/JH-7 or other verified attack aircraft for land or maritime missions, based on exact 2005 weapon fit.
- **Reconnaissance and maritime awareness:** Use only the sensors and aircraft actually present in the scenario database. Do not grant perfect surveillance.
- **Reserve/alert:** Keep aircraft available for reaction rather than launching the entire force at mission start.

### 6.2 United States: carrier and land-based air operations

A plausible U.S. posture may include:

- **Carrier CAP:** Fighter patrols protecting the carrier and its operating area.
- **Airborne early warning:** E-2C Hawkeye support when a carrier air wing is present and the relevant aircraft are available.
- **Strike package:** Strike aircraft with appropriate fighter escort and electronic-warfare support where available.
- **Maritime strike:** Carrier aircraft and submarines/surface ships assigned to the maritime mission, based on their actual 2005 weapons.
- **Land-based support:** Fighters, tankers, reconnaissance, and bombers from regional bases, limited by access and readiness.
- **ASW patrol:** Helicopters and fixed-wing ASW aircraft only where available in the actual 2005 force and game database.

### 6.3 Air-power realism rules for the mission generator

- Aircraft must have a home base, carrier, or explicit forward operating location.
- Every flight must have a plausible mission, operating area, fuel plan, and recovery location.
- Do not place all aircraft airborne at mission start. Use a mix of parked, alert, airborne, and unavailable aircraft.
- Do not give China continuous AEW, tanker, or electronic-warfare support unless the scenario explicitly provides the aircraft.
- Do not give the United States unlimited carrier sorties. Aircraft availability, serviceability, deck cycle, and support assets should matter.
- Fighter patrols should protect meaningful assets or sectors; avoid arbitrary circles with no mission purpose.
- Strike flights should have identifiable objectives and should not be generated simply because a target exists on the map.
- A mission should include a credible balance of combat aircraft, support aircraft, and aircraft held in reserve.

---

## 7. Land-based attack and defence

### 7.1 Chinese land-based attack capability

For a Taiwan Strait or nearby regional contingency, plausible land-based pressure may include:

- Theatre ballistic missiles (CSS-6/CSS-7 family) as a strategic or operational strike capability, subject to campaign escalation rules.
- Land-based tactical aviation against air, maritime, or fixed military targets where the mission and weapons support it.
- Maritime-strike aircraft operating from mainland airfields.
- Coastal anti-ship missile batteries covering selected maritime sectors.

**Important 2005 limit:** Do not portray China as having the later, mature, large-scale conventional land-attack cruise-missile capability often associated with later PLA modernisation. The 2005-era campaign should lean on verified ballistic-missile, aircraft, and anti-ship capabilities rather than importing later systems.

### 7.2 Chinese land-based defence

Mainland defence should not consist only of ships at sea. Important facilities should have a plausible combination of:

- Local fighter/interceptor coverage.
- Ground-based radar and command/reporting support.
- Selected medium-/longer-range SAM units.
- Short-range SAM, AAA, or MANPADS point defence where appropriate.
- Ground units protecting major airfields, ports, missile-related facilities, and command/logistics sites.
- Dispersal, concealment, alternate operating locations, or reserve elements as a gameplay representation of survivability.

Use these defences selectively. A minor airstrip, small harbour, or remote coastal town should not automatically receive the same protection as a major naval base or strategic airfield.

### 7.3 Amphibious and ground-force limitations

**[ASSESSMENT]** China had amphibious shipping and forces in 2005, but its ability to sustain a large opposed expeditionary landing was constrained by lift, coordination, protection, and logistics. Later large-deck amphibious ships and later doctrine should not be backdated into this campaign.

**Campaign rules:**

- Do not generate a large amphibious invasion force unless the campaign has established the required shipping, escorts, air cover, and follow-on logistics.
- A landing force needs a transport plan and a sustainment plan, not just landing craft placed near a beach.
- A local landing, raid, evacuation, or limited lodgement may be more plausible than a full-scale sustained invasion, depending on the scenario.
- Ground forces should be represented as protecting key facilities, supporting coastal defence, and providing local security unless the mission explicitly models a larger land campaign.

---

## 8. Engagement areas and zone framework

Use named zones to make the campaign's geography and AI decisions consistent. These are **operational/gameplay zones**, not claims about exact real-world weapons coverage.

### 8.1 Maritime zones

| Zone ID | Name | Intended use | Typical forces |
|---|---|---|---|
| `MAR-01` | Mainland Coastal Waters | Near-shore security and local defence | Coastal patrol craft, local surface groups, submarines, coastal sensors, shore-based aviation |
| `MAR-02` | Littoral Approaches | Approaches to major ports, straits, and coastal operating areas | Patrol craft, frigates/destroyers, submarines, coastal missile coverage where established |
| `MAR-03` | Taiwan Strait / Central Littoral | Main contested maritime operating area for a Taiwan-centred campaign | East Sea Fleet elements, land-based aviation, submarines, U.S./allied naval groups if committed |
| `MAR-04` | East China Sea Approaches | Wider operating area east of the mainland and around regional island chains | Surface groups, submarines, maritime patrol, carrier operations |
| `MAR-05` | Philippine Sea / Western Pacific | Outer approach and expeditionary operating space | U.S. carrier groups, submarines, long-range aviation, selected Chinese units only where justified |
| `MAR-06` | Yellow Sea / Bohai Approaches | Northern supporting theatre | North Sea Fleet, coastal defence, local aviation |
| `MAR-07` | Northern South China Sea | Southern supporting theatre | South Sea Fleet, coastal aviation, submarines, maritime patrol |

### 8.2 Air-defence zones

| Zone ID | Name | Intended use | Design rule |
|---|---|---|---|
| `AD-01` | Strategic Site Defence | Protect a major naval base, airfield, command centre, or other high-value site | Use the strongest justified local defence; do not assume coverage beyond sensors and weapons in the game |
| `AD-02` | Coastal Defence Sector | Protect a defined part of the coast or a key approach | Use limited, overlapping elements only where supported; leave gaps |
| `AD-03` | Airbase Defence | Protect aircraft, runway infrastructure, fuel, and support facilities | Combine local fighters and point/short-range defence where appropriate |
| `AD-04` | Fleet Defence Area | Protect a surface group or carrier group | Use ship sensors, escorts, and airborne warning assets actually present |
| `AD-05` | Local Point Defence | Protect an individual facility or ground formation | Short-range systems only; no theatre-wide effect |

### 8.3 Air mission areas

| Zone ID | Name | Intended use |
|---|---|---|
| `AIR-01` | Local CAP Area | Short-duration fighter patrol around a defended asset |
| `AIR-02` | Forward CAP Area | Patrol over a contested approach, with defined endurance and recovery limits |
| `AIR-03` | Maritime Strike Area | Area where anti-ship aircraft are assigned to search or strike, subject to contact quality and weapon fit |
| `AIR-04` | Intercept Area | Area where fighters are assigned to investigate or intercept unknown/hostile aircraft |
| `AIR-05` | Support Orbit | AEW, tanker, or other support orbit; only create when the platform exists and can safely operate there |
| `AIR-06` | Strike Objective Area | Named land target area with a clear mission rationale and appropriate aircraft/weapons |

### 8.4 Zone assignment rules

- Every task group, air patrol, missile battery, and defended site should have one or more named zones or a clearly stated mission objective.
- Zones should be defined by geography in the mission editor. Do not invent coordinates in this document.
- A weapon's maximum range is not the same as a zone's reliable engagement area. Sensor coverage, identification, terrain, altitude, command links, and game mechanics matter.
- Do not let a unit engage every contact in its nominal range. Mission, target class, identification, rules of engagement, and weapon suitability must also match.
- Zones may overlap, but overlapping zones must have an explicit reason and must not create an unrealistic continuous shield.
- Keep neutral and third-party airspace/territory separate from hostile zones unless the campaign premise changes.

---

## 9. Rules of engagement, contact quality, and escalation

These rules exist to keep the simulation coherent and avoid omniscient AI behaviour.

### 9.1 Contact handling

- Distinguish **unknown**, **suspected**, **identified**, and **hostile** contacts where the game permits.
- A unit should not act on information it has not detected or received through a plausible reporting chain.
- Do not assume all units share the same sensor picture instantly.
- A contact may be lost, become stale, or remain ambiguous.
- Long-range anti-ship weapons should not receive perfect targeting merely because the target is somewhere in a large sea zone.

### 9.2 Engagement logic

- Weapons must be compatible with the target and the specific platform's 2005 fit.
- Use the game's actual seeker, sensor, range, altitude, and weapon rules.
- Do not fire every available weapon at the first contact. Preserve ammunition and allow for reload/availability constraints where the game models them.
- Shore-based batteries and SAM sites must have a defined sector/defence purpose.
- Do not turn a defensive patrol into a deliberate attack without a mission or escalation reason.

### 9.3 Escalation control

The campaign should distinguish between:

1. Peacetime surveillance and shadowing.
2. Heightened alert and defensive deployments.
3. Limited conventional engagements.
4. Sustained conventional conflict.
5. Strategic escalation.

Do not jump from a minor contact incident directly to unrestricted strategic attacks unless the campaign narrative explicitly justifies it. Nuclear use is not a default gameplay behaviour.

---

## 10. Recommended AI mission-generation workflow

Any AI assistant editing the campaign should follow this process before changing a mission:

1. **Read the campaign brief and this document.** Identify the exact date, location, political premise, and current escalation state.
2. **Inspect existing campaign files.** Identify mission IDs, unit IDs, task forces, routes, zones, objectives, and dependencies. Preserve existing IDs unless a deliberate migration is required.
3. **Build an available-force list.** Use only units in the game's database and the campaign's order of battle. Separate available, deployed, reserve, and unavailable forces.
4. **Assign strategic roles.** Decide which forces are protecting bases, conducting surveillance, escorting, patrolling, striking, or held in reserve.
5. **Assign geography.** Place units in coherent bases, ports, patrol areas, or operating zones. Avoid arbitrary distribution.
6. **Build air operations.** Ensure aircraft have a valid home base/carrier, role, mission area, and recovery plan.
7. **Build land-based defence.** Protect only the sites that deserve protection and use 2005-appropriate systems.
8. **Build maritime defence and attack.** Use task groups, submarines, coastal forces, and maritime aviation according to the selected theatre and fleet.
9. **Check sensors and engagement logic.** Ensure detection, identification, targeting, and weapon employment are not omniscient.
10. **Check timeline and availability.** Do not use a platform before commissioning, a weapon before fielding, or a rotational unit as a permanently based force.
11. **Run a mission consistency review.** Look for impossible routes, duplicated units, unsupported weapons, airbase overload, empty escorts, missing logistics, or unprotected high-value sites.
12. **Explain assumptions.** List any [ASSESSMENT], [GAMEPLAY], or [UNKNOWN] choices in the mission design notes.

### 10.1 Required mission design summary

For each mission, the AI should produce a short design note containing:

- Mission date and time window.
- Theatre and operational zones used.
- Strategic situation and escalation level.
- Blue and red objectives.
- Main task groups and their assigned roles.
- Air units, bases/carriers, patrol areas, and support assets.
- Land-based anti-ship and air-defence systems represented.
- Engagement areas and the assets they protect or threaten.
- Logistics, reinforcements, and reserve assumptions.
- Historical facts used and gameplay assumptions introduced.

---

## 11. Campaign-wide quality-control checklist

Before accepting a mission, verify:

### Date and equipment
- [ ] All platforms and weapon fits are appropriate for the mission date in 2005.
- [ ] No Chinese carrier, J-20, DF-21D, Type 055, Type 052D, Type 054A, or other post-2005 capability has slipped into the scenario as an operational 2005 asset.
- [ ] No U.S. post-2005 aircraft or systems have been added without an explicit alternate-history explanation.
- [ ] The game's database, not an AI guess, determines the platform's actual weapon and sensor fit.

### Force composition and deployment
- [ ] Forces are assigned to the correct Chinese fleet, U.S. command, base, or carrier where known.
- [ ] Ships form plausible task groups instead of being scattered randomly.
- [ ] The campaign does not deploy every national inventory asset at once.
- [ ] Submarines have plausible patrol areas and are not placed directly on top of targets without a scenario reason.
- [ ] U.S. carrier and bomber presence reflects the mission timeline and readiness premise.
- [ ] Chinese forces retain their regional, land-based advantage near the mainland.

### Air power
- [ ] Air patrols protect a meaningful asset or operating area.
- [ ] Aircraft have a valid base/carrier, fuel plan, mission, and recovery location.
- [ ] AEW, tanker, EW, and maritime patrol support exists only when the appropriate platform is available.
- [ ] Aircraft availability and sortie generation are not unlimited.

### Land-based attack and defence
- [ ] Coastal anti-ship batteries have a defined coastal sector or protected asset.
- [ ] SAM units defend selected sites rather than creating a continuous, perfect shield.
- [ ] Missile and strike systems are dated correctly and used in line with escalation rules.
- [ ] Major bases, ports, and command nodes have plausible protection without every minor site being over-defended.
- [ ] Amphibious forces have sufficient shipping, escort, air cover, and sustainment for the mission being portrayed.

### Engagement logic and narrative
- [ ] Contact identification and information-sharing are plausible.
- [ ] Engagements respect weapon compatibility, game mechanics, and mission objectives.
- [ ] Third-party territory, airspace, and political constraints are respected.
- [ ] Reinforcements and transfers have plausible timing.
- [ ] Mission briefing explains unusual force concentrations or exceptional readiness.

---

## 12. Known uncertainties and items to confirm against the campaign files

The following should not be guessed. Confirm them from the actual Sea Power database, existing campaign files, or a mission-specific source before implementation:

- Exact 2005 order of battle for every Chinese naval fleet and air division.
- Exact readiness and operational availability of individual submarines and older surface ships.
- Exact 2005 location and status of every coastal anti-ship missile battery.
- Exact 2005 deployment pattern and alert state of each Chinese SAM unit.
- The exact aircraft and weapon fit of CVW-5 for the selected mission date.
- Whether U.S. forces have permission to use Japanese, South Korean, or other regional bases in the campaign's political premise.
- Exact sortie rates, reload times, maintenance rates, and stockpiles. These should be gameplay parameters unless a mission-specific historical source is available.
- The precise geographical boundaries and coordinates of engagement zones in each map.

**Implementation principle:** Where a detail cannot be verified, choose a conservative, clearly labelled gameplay assumption rather than presenting a precise but unsupported historical claim.

---

## 13. Historical source list

The following sources form the initial historical basis for this document. Sources differ in date and purpose; use contemporary 2005-era material where possible and later retrospective material only for historical inventory cross-checks.

1. **U.S. Department of Defense, _The Military Power of the People's Republic of China 2005_.** Contemporary U.S. government assessment of Chinese military capabilities, including air defence systems and force modernisation. Archived by the University of North Texas Libraries:  
   https://digital.library.unt.edu/ark:/67531/metadc949854/

2. **U.S. Department of Defense, _Military Power of the People's Republic of China 2006_.** Useful for the late-2005 missile deployment estimate and the regional focus of Chinese modernisation.  
   https://www.globalsecurity.org/military/library/report/2006/2006-prc-military-power01.htm

3. **Captain Bernard D. Cole, U.S. Navy (Ret.), “U.S. Delegation Visits China's North Sea Fleet,” _U.S. Naval Institute Proceedings_, March 2005.** Contemporary description of the three-fleet organisation, Qingdao, North Sea Fleet structure, and aircraft/ship types.  
   https://www.usni.org/magazines/proceedings/2005/march/us-delegation-visits-chinas-north-sea-fleet

4. **Congressional Research Service, _China Naval Modernization: Implications for U.S. Navy Capabilities—Background and Issues for Congress_, RL33153, 25 April 2018.** Retrospective compilation of naval modernisation history and ONI-derived 2005 inventory estimates. Use carefully; the report also covers many systems that entered service after 2005.  
   https://www.everycrsreport.com/reports/RL33153.html

5. **Congressional Research Service, _Guam: U.S. Defense Deployments_, RS22570.** Historical account of U.S. air and naval deployments to Guam, including B-52 arrivals in February 2004 and reported B-2/F-15 activity in April 2005.  
   https://www.everycrsreport.com/reports/RS22570.html

6. **U.S. Navy, _Dictionary of American Naval Fighting Ships: USS Kitty Hawk (CV-63)_.** Official ship history, useful for checking the carrier's deployments and CVW-5 association.  
   https://www.history.navy.mil/research/histories/ship-histories/danfs/k/kitty-hawk-cva-63-ii.html

7. **Congressional Research Service, _China: Ballistic and Cruise Missiles_, RL97-391.** Historical overview of China's ballistic and cruise missile families; older than the campaign date, so use only for background and verify 2005 status separately.  
   https://www.everycrsreport.com/reports/97-391.html

8. **Library of Congress, _China's Air Force Enters the 21st Century_.** Historical analysis that includes a 2005 aircraft inventory table. Use as a broad cross-check, not a definitive unit-by-unit order of battle.  
   https://tile.loc.gov/storage-services/master/gdc/gdcebookspublic/20/21/76/09/67/2021760967/2021760967.pdf

---

## 14. Final principle

The campaign should not be a symmetrical fleet battle with equal numbers of modern ships and aircraft on both sides. A believable 2005 USA–China campaign should show two different military systems:

- **China:** a regionally concentrated force with mainland-based air power, coastal defence, missile pressure, submarines, and a mixed-generation navy.
- **United States:** an expeditionary force built around carrier aviation, forward bases, capable escorts, attack submarines, long-range aviation, and logistics—powerful, but constrained by time, distance, access, and availability.

Every mission should express that strategic difference through its force placement, air operations, land-based defences, engagement zones, and objectives.
