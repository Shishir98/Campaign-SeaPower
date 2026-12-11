# Task Force Mode Reference

Source: Triassic Games, "How to Create a Linear Campaign in Sea Power" (Dec 2026), sections 7 to 12 and 15 to 16. Linear basics are in [reference-linear-campaign.md](reference-linear-campaign.md). Airbases, variables, and dynamic generation are in [reference-airbases-variables.md](reference-airbases-variables.md).

## Contents
- Turn on Task Force Mode (7)
- Mission generation and anchors (7, 9)
- Points vs Waves (7)
- Purchase roster, prices, purchase options, difficulty presets (8)
- Generation types: Generated, Replaced, Authored (9)
- Threat display (9)
- Multiple task forces, deployment limits, zones, replacement slots (10)
- Waves reinforcements, formations, refit (11)
- Air Tasking and aircraft preparation (12)
- Repairs, rearm, timed repairs, ports, ammo stock (15)
- Rewards, commanders, ribbons, flagship, final mission (16)

## 7. Turn on Task Force Mode

Merge into existing `[TaskForceMode]` in `campaign.ini`:

```ini
[TaskForceMode]
Enabled=True
EnableCommander=False
DefaultTaskForceName=Task Group 1
RosterFile=player_task_force_roster.ini
UnitAcquisitionRules=points
DefaultUnitAcquisitionRule=points
StartingPoints=300
PointCap=300
ShipIncludesAirwing=True
PurchaseLoadouts=False
EnableStoresEditor=False
BasicShipLoadoutVariants=Default|Early
CrewSkillInitial=Trained
DamageToAllowRepair=Light,Moderate
DamageToDisallowRepair=Heavy
RepairPointsCost=Light,0.1|Moderate,0.25
```

- `StartingPoints` is what the player can spend. `PointCap` is the maximum fleet value they can own.
- `RosterFile` names the purchase roster.
- Commander progression and stores management are off in this first setup.

Mission entry (merge into existing `[Mission1]`):

```ini
[Mission1]
TaskForceModeMissionGenerationType=Generated
TaskForceModeIncludesTaskForce=True
TaskForceModeEnableTaskForceBuilder=True
TaskForceModeRearm=True
TaskForceModeRepair=True
```

- Add the same lines to other missions that should use the force.
- Mission Editor, starting ship (unit Campaign Values box): `TaskForceModeAnchor=True`. Keep other existing values in the box.
- The game copies the mission to a separate launch version. Your original mission stays editable.

### Points vs Waves

| Feature | Points | Waves |
|---|---|---|
| Buy units through Task Force Builder | Available when enabled | No normal purchasing |
| Starting points and fleet value limit | Used | No spendable balance or points cap |
| Completion point and fleet-cap rewards | Awarded | Not awarded |
| Scheduled reinforcement groups | `CampaignForcePresetsPoints` | `CampaignForcePresets` |
| Repairs | Can cost points; timed repairs have no point charge | No point charge; repair restrictions still apply |
| `WavesAutoEquipLoadout` refit | Does not apply | Available |

Use Points when the player should spend a budget. Use Waves when you decide which ships arrive and when.

## 8. Purchase roster, prices, difficulty

### Roster file

`player_task_force_roster.ini` beside `campaign.ini`:

```ini
[AllowedVessels]
usn_ddg_kidd=Variant3,Variant4
usn_ff_knox=Variant1,Variant3

[AllowedSubmarines]
usn_ssn_permit=Variant3

[AllowedAircraft]
usn_p-3c=Squadron14

[AllowedHelicopters]
usn_sh-2f=Squadron8
```

- Ships and submarines use **variant** IDs. Aircraft and helicopters use **squadron** IDs.
- The roster is the broad list. A mission can narrow it with `TaskForceModeAllowedRosterUnits`, but cannot add a unit missing from the roster.

### Prices

- Default price: `[TaskForce] TaskForceCost=` in the unit's own `.ini` file.
- Per-campaign price override: `variant_list|cost` in the roster.
- Loadout prices for this campaign: `[LoadoutPrices]` in the roster.

```ini
[AllowedVessels]
usn_ddg_kidd=Variant3,Variant4|100

[LoadoutPrices]
usn_ddg_kidd=Late,20
```

- New modded units need their own `TaskForceCost`.
- A loadout price must name a loadout the unit actually has.
- Helicopters do not count toward the fleet cap. Paid loadouts and some ammunition changes can add fleet value.

### Purchase options (in `[TaskForceMode]`)

- `ShipIncludesAirwing`: ships come with their normal aircraft.
- `PurchaseLoadouts`: paid ship and submarine loadout choices.
- `BasicShipLoadoutVariants`, `LockedShipLoadoutVariants`: fittings available at start, and fittings that unlock later.
- `MaxUnitYear`, `MaxLoadoutYear`: latest years allowed for units and fittings.
- `EnableStoresEditor`: detailed stores management default. Players can still be offered it at setup.
- `UnitDecommissionPointReturnModifier`, `UnitDismissPointReturnModifier`: refund fraction (0.25 = 25%).
- `CSARPointModifier`: rescued survivors per campaign point.
- `unit_roster_descriptions_en.ini`: optional descriptions in Builder. Bundled campaigns show the format.

Per-mission purchase narrowing and closing:

```ini
[Mission1]
TaskForceModeAllowedRosterUnits=usn_ddg_kidd,Variant3|usn_ff_knox,Variant1
TaskForceModeEnableTaskForceBuilder=False
```

- `TaskForceModeEnableTaskForceBuilder=False` closes purchasing before that mission.

### Difficulty presets

```ini
[TaskForceMode]
TaskForceDifficultyPresets=Easy|Moderate
DefaultTaskForceDifficultyPreset=Moderate

[TaskForceModeDifficulty_Easy]
Name_en=Easy
StartingPoints=400
PointCap=400
ShipIncludesAirwing=True
PurchaseLoadouts=False
InitialUnlockedLoadouts=Default|Early
RepairCostModifier=0.75
RepairTimeMultiplier=0.5
CompletionPointRewardMultiplier=1.25
DynamicGenerationFormationMultiplier=0.8
CrewSkillInitial=Trained

[TaskForceModeDifficulty_Moderate]
Name_en=Moderate
StartingPoints=300
PointCap=300
ShipIncludesAirwing=True
PurchaseLoadouts=False
InitialUnlockedLoadouts=Default|Early
RepairCostModifier=1
RepairTimeMultiplier=1
CompletionPointRewardMultiplier=1
DynamicGenerationFormationMultiplier=1
CrewSkillInitial=Trained
```

- Each preset ID in `TaskForceDifficultyPresets` needs a matching `[TaskForceModeDifficulty_<ID>]` section.
- `DynamicGenerationFormationMultiplier` affects eligible generated formations, not every enemy.
- `ShowDifficultyInWaves=True` allows difficulty selection in a Waves campaign.
- The chosen preset is saved with the campaign. Later edits to the file do not change a campaign in progress.

## 9. Generation types

`TaskForceModeMissionGenerationType` goes in the mission's `[MissionN]` entry in `campaign.ini`.

| Value | Behaviour |
|---|---|
| `Generated` | Places the player's persistent force around the starting ship, using the mission's deployment rules |
| `Replaced` | Puts selected player ships into specific surface-ship slots you prepared |
| `Authored` (or empty/omitted) | Uses only the units placed in the mission. No player fleet inserted. Good for interludes and side operations |

- Spellings are exact. An unrecognised non-empty value is treated as `Generated`.

### Generated anchor

- Select the starting ship in Groups. Enter `TaskForceModeAnchor=True` in its Campaign Values box.
- The game looks through player ships for this flag. If none has it, it uses the first player vessel.
- Extra ships removed when the force arrives: `TaskForceModePlaceholderUnit=True`.
- Leave the placeholder setting off friendly ships that should remain in the battle.

### Replaced slots

```ini
[Mission2]
TaskForceModeMissionGenerationType=Replaced
```

- First slot (unit box): `TaskForceModeAnchor=True` and `TaskForceModeReplacedUnitIndex=1`
- Second slot: `TaskForceModeReplacedUnitIndex=2`
- Slot order follows the index numbers. Each slot keeps its place, route, and role. The selected player ship brings its saved condition.

### Threat display

```ini
[Mission2]
TaskForceModeThreatProfileShip=True,3
TaskForceModeThreatProfileAir=True,2
TaskForceModeThreatProfileSub=False
TaskForceModeThreatProfileLand=False
```

- Display only. These do not create enemy units.
- `TaskForceModeIncludesTaskForce`, `TaskForceModeIncludesAirwing`, `TaskForceModeIncludesSubmarine` describe the forces. `IncludesTaskForce` also affects force assignment, so match them to the mission.
- Older restricted missions may use `TaskForceModeRequiredUnitType=Vessel` and `TaskForceModeMaxUnits`.

## 10. Multiple task forces and deployment

### Campaign defaults

```ini
[TaskForceMode]
EnableMultipleTaskForces=True
UseReserveTaskForce=True
DefaultTaskForceName=Task Group 1
NewTaskForceNameFormat=Task Group {0}
NewTaskForceNameStartIndex=2
DefaultManagerPresentation=Compact
MinTaskForces=1
MaxTaskForces=2
MinVessels=1
MaxVessels=6
```

- Task forces share the campaign's resources. Each does not get its own starting budget.
- Ships can be kept in Reserve.

### Per-mission limits

```ini
[Mission2]
MinTaskForces=1
MaxTaskForces=1
MinVessels=1
MaxVessels=2
MinSubmarines=0
MaxSubmarines=0
TaskForceModeDeploymentOptions=True
TaskForceModeDefaultDisposition=Formation
```

- `MinVessels` and `MaxVessels` count surface ships. Submarines have their own limits.
- Submarine-only missions: allow zero surface ships and provide suitable submarine limits and starting positions.
- `TaskForceModeAllowedVesselTypes` limits eligible surface types.
- Ships left out remain in the fleet but do not take part.
- `Formation` keeps ships in formation. `Dispersed` lets the player place ships individually in the zone.

### Deployment zones

- Draw a Deployment zone with the Mission Editor's map tools. Give it an ID and readable name. Place it over water with room for the force.
- The Mission Editor saves zones in `[MapContent]`. Older missions may use `[TaskForceModeDeploymentZones]` and `GeoPoint` sections.
- Do not combine both formats. The game does not merge them when old sections are added by hand.

Per-zone limits:

```ini
[Mission2]
TaskForceModeDeploymentZoneRestrictions=True
TaskForceModeDeploymentZone1_ZoneSection=EscortArea
TaskForceModeDeploymentZone1_SpawnAnchor=Taskforce1Vessel1
TaskForceModeDeploymentZone1_MinVessels=1
TaskForceModeDeploymentZone1_MaxVessels=2
```

- `ZoneSection` is the zone's saved ID. `SpawnAnchor` is the starting ship's vessel section name.
- More zones: `Zone2`, `Zone3`, etc.
- Other per-zone keys (same `TaskForceModeDeploymentZoneN_` prefix): `MinTaskForces`, `MaxTaskForces`, `RequiredRoles`, `ExcludedRoles`, `RequiredUnitTypes`, `MinRequiredTypeShips`, `AllowedVesselTypes`.
- Initial assignment helpers: `PreferredShips`, `PreferredUnitTypes`, `PreferredVessels`, `DefaultDestination`.

### Replaced-mission requirements

- `TaskForceModeMinFilledReplacementSlots`: how many replacement slots must be filled.
- `TaskForceModeReplacementSlotAllowedVesselTypes`: allowed types for those slots.
- Requires Replaced generation with deployment options and zone restrictions enabled.
- `TaskForceModeShowDeploymentPanel=False` hides the deployment panel on the mission card. Map deployment stays available.

## 11. Waves: reinforcements and withdrawals

Campaign setup:

```ini
[TaskForceMode]
UnitAcquisitionRules=waves|points
DefaultUnitAcquisitionRule=waves
FormationsFile=campaign_formations.ini
CampaignLocalizationFile=campaign_localization.ini
```

- `waves|points` offers both at campaign start, with Waves selected. Use `UnitAcquisitionRules=waves` for Waves-only.
- Older files may say `historical` acquisition. Use `waves` in new campaigns.

Formation file, `campaign_formations.ini`:

```ini
[Force_Preset_Opening]
NumberOfUnits=2
FlagshipUnit=1
Unit1Vessel=usn_ddg_kidd
Unit1Variant=Variant3
Unit1Loadout=Default
Unit1FormationOffsetNm=0,0
Unit2Vessel=usn_ff_knox
Unit2Variant=Variant1
Unit2Loadout=Default
Unit2FormationOffsetNm=0,-2
```

- `Opening` is the group ID. Offsets place Unit2 two NM behind Unit1.
- Display name in `campaign_localization.ini`:

```ini
[Language_en]
ForcePreset_OpeningName=Opening Escort Group
```

Delivery in the battle's entry:

```ini
[Mission2]
Parents=1
CampaignForcePresets=Opening
HistoricalReinforcementsAfter=Mission1
HistoricalReinforcementsOnMissionOpen=True
HistoricalReinforcementsToReserve=False
```

- `HistoricalReinforcementsAfter` names the entry that must be complete first.
- `HistoricalReinforcementsOnMissionOpen=True` waits until the player opens this unlocked battle.
- `HistoricalReinforcementsToReserve=False` delivers a formed group. `True` sends applicable surface ships to Reserve.

Points mode delivery:

- Waves: `CampaignForcePresets=Opening`
- Points: `CampaignForcePresetsPoints=Opening`
- If the campaign offers both modes, keep both lines on the same entry. The game uses the one for the selected mode, so it does not deliver twice.
- If you provide only `CampaignForcePresets`, Points players will not receive that group.

Other formation options:

- `Unit1Aircraft=usn_sh-2f,Squadron8,1`: one compatible embarked aircraft for that ship.
- `IndependentAircraft=usn_p-3c,Squadron14,1`: unassigned aircraft.
- `Unit1CrewSkillOverride=Trained`: crew skill for that unit.
- `Unit1Difficulties=Easy,Moderate`: include the unit only for those difficulty choices.
- `DetachUnits=usn_ff_knox,Variant1`: withdraw that hull from the player's force.
- Each hull should have one place in the schedule. A delivery and a withdrawal of the same hull in one wave conflict.

Refit (Waves only):

```ini
[TaskForceMode]
WavesAutoEquipLoadout=Late
WavesAutoEquipLoadoutAfterMissions=3,4
```

Arranges a loadout change after successful completion of the listed entries.

## 12. Air Tasking and aircraft preparation

### Offer airborne flights

```ini
[Mission2]
TaskForceModeAirTaskingAvailable=True
TaskForceModeAirTaskingFlight1=CAP|Combat Air Patrol|Fighter|2|AirToAir/AirToAirLongRange
TaskForceModeAirTaskingFlight2=Recon|Reconnaissance|MPA/ASW/ESM/AEW|1|ASW/Recon/AntiShip/AEW
```

Format: `RoleId|DisplayName|AllowedUnitRoles|SlotCount|AllowedLoadouts`

- `RoleId` matches the aircraft's `TaskForceModeAirTaskingRole` in the mission.
- `DisplayName` is what the player sees.
- `SlotCount` is the number of aircraft positions.
- Each flight key must be unique: `Flight1`, `Flight2`, `Flight3`. Never repeat a key.
- Optional type limit: `TaskForceModeAirTaskingFlight2_AllowedUnitTypes=usn_p-3c`.

### Aircraft in the Mission Editor

- Place the aircraft, set altitude, speed, heading, and waypoints.
- Tick Campaign Mission, select the flight in Groups, then use the aircraft selector above Campaign Values to pick one aircraft.
- First CAP aircraft: `TaskForceModeAirTaskingRole=CAP` and `TaskForceModeAirTaskingSlot=1`
- Second CAP aircraft: same role, `TaskForceModeAirTaskingSlot=2`
- Recon aircraft: `TaskForceModeAirTaskingRole=Recon` and `TaskForceModeAirTaskingSlot=1`
- "Apply to all aircraft" copies the selected aircraft's full campaign text to the flight. Set different slot numbers individually afterwards.
- Helicopter flights use `TaskForceModeHelicopterTaskingFlightN`, with the same role and slot settings on helicopters.
- Flights draw from unassigned aircraft, participating ships, and campaign airbases.
- Aircraft on a ship left in Reserve are unavailable from that ship.
- Aircraft already assigned to another flight or prep task reduce what remains.

### Aircraft preparation

```ini
[Mission2]
TaskForceModeAirbasePrepAvailable=True
TaskForceModeAirbasePrepReadySlots=2
TaskForceModeAirbasePrepInProgressSlots=4
```

- Ready slots: aircraft ready to launch. In-progress slots: aircraft partially prepared.
- Counts are aircraft, not rows. They use the available aircraft inventory.
- Needs a suitable player airfield in the mission, or a campaign airbase link (see the airbases reference).
- Readiness tasks in the Mission Editor's Air Operations controls are saved as `FlightDeck_ReadyUpTasks` and `FlightDeck_ReadyUpTaskN`.

## 15. Repairs, rearm, timed repairs, ports, ammo stock

### Allow rearm and repair

```ini
[Mission2]
TaskForceModeRearm=True
TaskForceModeRepair=True
```

- `TaskForceModeRearm` restores ammunition according to supply rules.
- `TaskForceModeRepair` makes repair available. It does not repair every ship automatically.
- Points mode: ordinary repairs can cost points per `RepairPointsCost`.
- Waves repairs and timed repairs have no point charge.
- A free repair still must meet damage, facility, and availability requirements.
- `MissionResupplyRules_en` describes the mission's resupply arrangements to the player.
- Outcome-dependent rearm: see the variables reference (`TaskForceModeRearmByVariableAND/OR`).

### Timed repairs and ports

```ini
[TaskForceMode]
RepairMode=Timed
RepairDays=Light,5|Moderate,10|Heavy,30
RepairIncludesRearm=True
DamageToAllowRepair=Light,Moderate,Heavy
DamageToDisallowRepair=
PortsFile=campaign_installations_ports.ini
```

- A ship sent for light-damage repair is unavailable until the period ends. Whether it misses the next mission depends on that mission's date.
- `RepairIncludesRearm=True` includes rearm in the service.

`campaign_installations_ports.ini`:

```ini
[Ports]
Ports=SupportBase

[Port_SupportBase]
Name=Support Base
Position=26.0,127.5
Side=Side1
Ownership=US
CampaignTag=campaign_port_SupportBase
Role=RearmBase,RepairBase
TypesSupported=All
Effectiveness=1
Supply=1
Facilities=RepairFacilities,AmmunitionHandling
```

- Add `Port_SupportBase` and `Port_SupportBase_Description` under `[Language_en]` in `campaign_localization.ini`.
- Current rearm schedule: 20 knots travel and 24 hours loading.
- Some fuel and supply fields in bundled port files are reserved for future use.

### Limited ammunition stock

```ini
[TaskForceMode]
TaskForceModeLimitedAmmunition=fr_mm-38,12
```

- Twelve rounds of `fr_mm-38` for the whole campaign. Separate multiple types with `|`.
- Totals include rounds aboard ships and in the depot.
- Rearm moves stock from the depot to ships. It does not create new missiles.
- Rounds lost aboard a sunk ship also reduce what remains.
- Applies in both Points and Waves mode. Airbase ammunition uses the flight-deck settings in the airbases reference.

## 16. Rewards, commanders, ribbons, flagship, final mission

### Completion rewards

```ini
[Mission2]
TaskForceModeCompletionPoints=50
TaskForceModeCompletionCapPoints=50
TaskForceModeCompletionRewardedUnits=usn_p-3c,Squadron14,1
TaskForceModeLoadoutsToUnlock=Late
TaskForceModeCommanderIncreaseRank=1
TaskForceModeDebriefNoticeTitle_en=Reinforcements Available
TaskForceModeDebriefNoticeText_en=An additional patrol aircraft is now available.
```

- `CompletionPoints` adds spendable points. `CompletionCapPoints` raises the fleet value limit. Points mode only.
- `CompletionRewardedUnits` grants units in either mode, without point cost.
- `LoadoutsToUnlock` makes named fittings available.
- Debrief notice explains the reward.

### Joining units

- Tick Campaign Mission on a friendly unit placed by hand, then set `JoinTaskForce=True` with a consistent `CampaignTag` in its Campaign Values box.
- Applies to vessels, submarines, aircraft, and helicopters. Not land bases (use the airbases reference).
- If it survives, it joins at zero point cost. It keeps its skill and loadout.
- Joined aircraft become unassigned roster air units. They are not automatically assigned to a ship, deck, base, or Air Tasking slot.

### Commanders

```ini
[TaskForceMode]
EnableCommander=True
CommanderSettingsFile=commander_settings.ini
```

- Copy a bundled `commander_settings.ini` and change nations, ranks, names, and awards.
- `CommanderNations` lists available nations. `CommanderDefaultNation` selects the default. `CommanderStartingRankLevel` sets starting rank.
- `SameNationUnitDiscount` gives a purchase discount for units from the commander's nation.
- `[OfficerRanks]`: each rank record holds name, abbreviation, grade, rank level, and image path. Records are separated by `|`.
- `TaskForceModeServiceRecordOnboarding=True` on an introductory entry opens commander setup before combat.
- Commander rank is separate from crew experience. `CrewSkillInitial` and `CrewSkillThresholds` control crew skill (Green, Trained, Seasoned, Veterans, Ultra).

### Ribbons and medals

In `commander_settings.ini`:

- List ribbon IDs under `[TaskForceRibbons]`, then give each one a `[Ribbon_<ID>]` section.
- Ribbon sections can contain `Name_en`, `Precedence`, `ImagePath`, medal artwork, devices, and citation text.
- Lower `Precedence` numbers appear earlier in the ribbon rack.
- Citation text can include `{CommanderName}`, `{CommanderRank}`, and `{TaskForceName}`.
- Image paths can point to mod files or existing game artwork.
- Copy an existing ribbon entry from a bundled campaign for the full set of citation keys rather than inventing them.

Award from the mission entry:

```ini
[Mission2]
TaskForceModeRibbonAwards=combat_action_ribbon|navy_unit_commendation
```

- Restrict by nation: `navy_cross,US` (only US commanders). Multiple nations: extra comma-separated values.
- Image paths can point to mod files or existing game artwork.

### Flagship rules

- `ForceFlagshipMustSurvive=True`: the overall flagship must survive.
- Waves only: `HistoricalForceFlagship=unit_type|VariantN` designates and locks the intended hull.
- `TaskForceRequireFlagship` is a separate requirement to deploy a flagship.
- The overall force flagship and a formation leader are different roles.

### Final mission

```ini
[Mission9]
TaskForceModeFinalMission=True
```

- Marks the final Task Force Mode battle. Follow it with a story event to close the campaign.
- Ending based on several outcomes: see the variables reference (`VictoryByVariableAND`, `VictoryEvent`).
