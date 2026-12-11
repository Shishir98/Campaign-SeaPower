# Airbases, Dynamic Generation, Variables, and Player Choices

Source: Triassic Games, "How to Create a Linear Campaign in Sea Power" (Dec 2026), sections 13, 14, 17, 18, and 19. Other topics: [reference-linear-campaign.md](reference-linear-campaign.md) and [reference-task-force-mode.md](reference-task-force-mode.md).

## Contents
- Campaign airbases: define, link, condition, supplies, transfers (13)
- Post-mission airbase actions (14)
- Dynamic enemy generation (17)
- Campaign variables (18)
- Player choices and optional rules (19)

## 13. Campaign airbases

Campaign airbases keep aircraft and supplies between missions. Define the base in the campaign files. In each battle that uses it, place the airfield or its flights in the Mission Editor and link them to the base.

### Enable in campaign.ini

```ini
[TaskForceMode]
AirbasesFile=campaign_installations_airbases.ini
CampaignLocalizationFile=campaign_localization.ini

[CampaignAirbases]
PlayerSide=Side1
Side1Nation=US
Side2Nation=Soviet
```

Merge into existing sections. Add a heading only if it is missing.

### Define the base: campaign_installations_airbases.ini

```ini
[Airbases]
Bases=PatrolBase

[Airbase_PatrolBase]
Position=26.0,127.5
Side=Side1
Ownership=US
CampaignTag=campaign_airbase_PatrolBase
OperatingMode=OverallEffectiveness
Effectiveness=1
Supply=1
TrackFuel=False
Runways=09,27,3000,asphalt
Aircraft=usn_p-3c,Squadron14,2
FlightDeck_AmmoCapacity=10000/10000
FlightDeck_NumberOfAccountableAmmunitionCategories=0
CanTransferAircraft=False
AirTaskingAvailableFromMission=1
```

- Base IDs can contain letters, numbers, underscores, or hyphens.
- Each base needs a position, side, owner, and its own `CampaignTag`.
- Runways: two designations, length in metres, surface type.
- Use `|` between multiple runway or aircraft entries.
- The aircraft's squadron must also be in the campaign roster (see the Task Force Mode reference, section 8).

Name and description in `campaign_localization.ini`, under `[Language_en]`:

```ini
[Language_en]
Airbase_PatrolBase=Patrol Air Base
Airbase_PatrolBase_Description=Maritime patrol support for the campaign.
```

### Link the airfield and aircraft

- Airfield (Mission Editor, Campaign Values, no heading): `CampaignAirbase=PatrolBase` and `CampaignTag=campaign_airbase_PatrolBase`
- Airborne aircraft from this base: add `CampaignAirbase=PatrolBase` to its Campaign Values box. Its type and squadron must be in the base's inventory.
- Airborne aircraft and aircraft on the ground share the base's inventory.

### Destruction behaviour

- A linked airfield can be damaged or destroyed in battle. The campaign settings do not make it indestructible.
- Destroying the airfield does **not** automatically remove the campaign base or set its Effectiveness to zero.
- A placed and linked airfield can appear again in a later mission. Its `CampaignTag` does not give it the destroyed-unit behaviour from linear reference section 6.
- To give a strike lasting effect: connect the base's condition to campaign variables changed by mission triggers, then use post-mission actions (section 14).
- Ian (Dec 7): destroying the airbase in the tactical mission does not remove it from the campaign. Set up variables or campaign effects (for example an `AirfieldCaptured` variable) to remove it or change ownership.

### Condition and supplies

`OperatingMode` picks the value that controls aircraft availability:

- `OverallEffectiveness`: uses `Effectiveness`.
- `DetailedSupport`: uses `Supply`.

Both run 0 to 1. The proportion of each type and squadron that is available is rounded down to whole aircraft:

| Aircraft held (one type and squadron) | Effectiveness or Supply | Available before other restrictions |
|---|---|---|
| 12 | 1.0 | 12 |
| 12 | 0.75 | 9 |
| 12 | 0.5 | 6 |
| 12 | 0 | 0 |

- Unavailable aircraft remain in the base's inventory.
- Runway compatibility, ammunition, and fuel can further restrict operations.
- Changing only `Supply` does not change aircraft availability in `OverallEffectiveness` mode.
- These modes are separate from the Points or Waves choice.

Accountable ammunition (limited stock per category):

```ini
FlightDeck_NumberOfAccountableAmmunitionCategories=1
FlightDeck_AccountableAmmunitionCategory_1=AM39,5/5
```

- Choose a category used by the aircraft's loadouts.
- `stock/capacity`: first number is available, second is the maximum.
- Some stock settings accept `Unlimited`. Bundled base definitions show where.
- General `FlightDeck_AmmoCapacity` and named accountable categories are separate limits.

Fuel tracking:

```ini
TrackFuel=True
Fuel1Type=<fuel id from logistics files>
Fuel1Capacity=<number>
Fuel1=<stock>
FlightFuelSlot=Fuel1
```

### Availability and transfers

- `MapVisibleAfterMission`: when the map marker appears.
- `AirTaskingAvailableFromMission`: when tasking becomes available. Use a positive entry number. Zero does not mean "from the start".
- `CanTransferAircraft`, `AircraftTransferCapacity`, `AircraftTransferAllowedTypes`: transfer rules. The receiving base needs capacity and must support the aircraft.
- `Carrier=True`: base associated with a carrier. Use a consistent `CampaignTag` on the ship and a bundled carrier example.
- Carriers keep their ship damage and destruction. A sunk carrier does not return.
- Linking a carrier to a base inventory does not give its hull land-airfield behaviour.

## 14. Change airbases after a mission

### When actions run

- Numbered `CampaignAirbase...` actions run when the entry counts as complete and its result is accepted.
- They do not run when the player opens the mission card or starts the battle.
- Ending a battle without it counting as complete does not apply them.
- Aircraft losses and supply consumption are tracked separately from these actions.
- Each completion is recorded, so reopening the debrief does not award the same aircraft again.

Example in the mission's `[MissionN]` entry:

```ini
[Mission2]
CampaignAirbaseAddAircraft_1=PatrolBase,usn_p-3c,Squadron14,1
CampaignAirbaseSetEffectiveness_2=PatrolBase,0.8
CampaignAirbaseAddAmmoPoints_3=PatrolBase,500
```

- Number at the end of each key sets the order. Use each number only once per entry, even across different action types.
- The game checks all actions together before applying them. One bad entry can stop the whole group from taking effect.

### Action list (replace N with a unique positive number; BaseId is the base ID)

```
CampaignAirbaseAddAircraft_N=BaseId,type,squadron,count
CampaignAirbaseRemoveAircraft_N=BaseId,type,squadron,count
CampaignAirbaseKillAircraft_N=BaseId,type,squadron,count
CampaignAirbaseTransferAircraft_N=SourceBase,type,squadron,count,DestinationBase
CampaignAirbaseSetEffectiveness_N=BaseId,value
CampaignAirbaseAddEffectiveness_N=BaseId,value
CampaignAirbaseSetSupply_N=BaseId,value
CampaignAirbaseAddSupply_N=BaseId,value
CampaignAirbaseSetAmmoPoints_N=BaseId,amount
CampaignAirbaseAddAmmoPoints_N=BaseId,amount
CampaignAirbaseSetFuel_N=BaseId,Fuel1,amount
CampaignAirbaseAddFuel_N=BaseId,Fuel1,amount
CampaignAirbaseSetAccountableAmmo_N=BaseId,Category,amount
CampaignAirbaseAddAccountableAmmo_N=BaseId,Category,amount
CampaignAirbaseSidechange_N=BaseId,Side1,US
CampaignAirbaseRemove_N=BaseId
```

- `Set` replaces the current amount or value. `Add` changes it by the amount given.
- `RemoveAircraft` withdraws aircraft. `KillAircraft` also records them as losses.
- Transfers need two different bases on the same side. The source must have the aircraft. The destination must have space.

### Capture or remove

- `Sidechange` clears the previous side's aircraft. If the new owner should get aircraft, add them in a later numbered action.
- `CampaignAirbaseRemove_N` clears aircraft and marks the base removed. The linked base and its flights stop appearing in later missions. A later reinforcement action does not bring it back.
- Different from `Effectiveness=0`:
  - `OverallEffectiveness` mode: zero makes no aircraft available but keeps the base and inventory, so it can be restored later.
  - `DetailedSupport` mode: `Supply` controls availability instead.
- Destroying the airfield in battle does not perform either change automatically. Set the lasting effect explicitly. To tie a base's condition to battle results, use mission triggers and campaign variables.

## 17. Dynamic enemy generation

Lets the game pick ships or aircraft from a roster. Different playthroughs can face different opposition. This is separate from `TaskForceModeMissionGenerationType=Generated`, which places the player's own fleet.

### Roster reference

`campaign.ini`:

```ini
[DynamicUnitGeneration]
Taskforce2RosterFile=enemy_theater_roster.ini

[Mission2]
DynamicGenerationPersistent=True
```

`enemy_theater_roster.ini` (example for a campaign played from the opposing side; choose your own nations and hulls):

```ini
[SurfacePersistent_US]
usn_ddg_kidd=Variant2
usn_ffg_brooke=Variant5
usn_ff_knox_84=Variant17

[SubmarinesPersistent_US]
usn_ssn_skipjack=Variant3
```

### Starting ship (enemy, in Mission Editor, Campaign Values box)

```
DynamicGenerationSlot=True
DynamicGenerationRoster=Taskforce2
DynamicGenerationAllowedTypes=usn_ddg_kidd|usn_ffg_brooke|usn_ff_knox_84
DynamicGenerationMinUnits=1
DynamicGenerationMaxUnits=2
```

- The group starts from that ship's position and movement.
- `AllowedTypes` can name a class, or a particular `type,variant` pair.
- `DynamicGenerationPointBudget` offers a points budget as an alternative way to control selection.
- Keep existing Campaign Values in the box. In a text editor, merge into the ship's existing section.

### Pools

- `SurfacePersistent_` and `SubmarinesPersistent_`: individual ships that can be lost for the rest of the campaign.
- `SurfaceMajorFlagships_`: major persistent ships for rules that request them.
- `SurfaceReusable_`, `AircraftReusable_`, `HelicoptersReusable_`: reusable units. Not finite airbase inventories.
- Ship entries list variants and can include tags after `|`.
- Reusable aircraft entries give squadron and flight size, for example `Squadron1,2|Squadron2,2`.
- Roster numbers do not use the purchase roster's price format.

### Narrowing selection

- `DynamicGenerationAllowedNations`, `DynamicGenerationAllowedPools`
- `DynamicGenerationRequiredTags`, `DynamicGenerationExcludedTags`, `DynamicGenerationExcludedTypes`
- `DynamicGenerationDisallowDuplicateType`: avoid repeated types.
- `DynamicGenerationPriority`: handle higher-priority groups first.
- `DynamicGenerationFallbackTypes`: alternative choices.

### Formations

```ini
[Formation_EscortPair]
Nation=US
MinStations=2
Station1=usn_ddg_kidd
Offset1=0,0
Station2=usn_ffg_brooke|usn_ff_knox_84
Offset2=0,-2
```

- Asks for a Kidd and either a Brooke or Knox, with the second station 2 NM behind.
- `MinStations` is the minimum stations needed. The roster must have suitable available hulls.
- On the starting ship: `DynamicGenerationFormation=EscortPair`
- Also available: `GeneratedFormation` and `GeneratedFormationSpacing` for automatic arrangements (see bundled examples).
- `DynamicGenerationSpawnZone` chooses from spawn areas in the mission.
- `DynamicGenerationGroupIdentifier` names the group so supported triggers can use it.
- `PersistentTags` keep the same identity when a hull uses different type or variant references in different files.
- With persistence on, the campaign remembers ships used and their condition. Ships lost earlier reduce later selection.

## 18. Advanced: campaign variables

Variables remember what happened: a captured depot, saved convoys, a chosen route. Later missions, story events, and supply rules can read them. One setting records, another uses. A variable has no effect by itself.

### Define in the scenario box

Scenario Campaign Values (headings required):

```ini
[CampaignVariables]
DepotCaptured=False,0,
```

- Format: `name=yes/no,number,text`. All three parts exist. Usually only one is used.
- Define the variable in **each mission** that uses it. Defining it only in `campaign.ini` does not make it available during battle.
- An existing campaign value takes priority over the mission's starting value, carrying the earlier result forward.

### Change during a mission (trigger Campaign Values box, no heading)

```
Action_VariableSet=DepotCaptured,True
Action_VariableAdd=ConvoysSaved,1
Action_VariableSet=OperationRoute,Northern
```

- A trigger can only set variables that are already defined in the scenario box.
- `True`/`False` changes the yes/no part. A number changes the number part. Other text changes the text part. Other parts keep their values.
- `Action_VariableAdd` takes a negative number to subtract, or appends text to a text value.
- `Action_VariableMultiply`, `Action_VariableDivide` change a number. Divisor must be nonzero.
- `Action_VariableInvertBool` reverses True and False.
- To avoid counting the same event repeatedly, use a one-time trigger or a separate yes/no variable.

Example scenario box with several variables:

```ini
[CampaignVariables]
DepotCaptured=False,0,
ConvoysSaved=False,0,
OperationRoute=False,0,Undecided
```

- `ConvoysSaved` starts at zero. `OperationRoute` starts as the text `Undecided`.
- Keep the spelling identical everywhere it is used.

### Unlock rules (campaign.ini `[MissionN]`)

Alternatives, not three copies to paste together:

```ini
UnlockByVariableAND=DepotCaptured,IsTrue
UnlockByVariableAND=ConvoysSaved,NumberGreaterThan,2
UnlockByVariableAND=OperationRoute,StringEqual,Northern
```

Checks:
- `IsTrue`, `IsFalse`: yes/no answer.
- `NumberEqual`: exact number.
- `NumberGreaterThan`, `NumberLessThan`: strictly above or below.
- `StringEqual`: stored text.
- `BoolEqual`: compare yes/no values.

Combining:
- `AND`: every condition must pass. `OR`: any one is enough.
- Separate conditions with `|`:

```ini
UnlockByVariableAND=DepotCaptured,IsTrue|ConvoysSaved,NumberGreaterThan,1
```

- `UnlockByVariableOR` accepts either condition instead.
- Missing or misspelled variables do not pass a check.
- A comparison can name another variable: `ConvoysSaved,NumberGreaterThan,ConvoysLost`.

### Check inside a mission (VariableCheck condition)

Add a `VariableCheck` condition with the trigger controls, then configure it in Campaign Values. For a condition with key `Condition1`:

```
Condition_Condition1_Variable=ConvoysSaved
Condition_Condition1_CheckType=NumberGreaterThan
Condition_Condition1_CompareTo=2
```

Use the key of an existing condition in place of `Condition1`.

### Latest value or an earlier result

- Unlock rules normally read the latest saved value. Suits running totals.
- `UnlockVariablesMission=2` reads Mission2's recorded result instead. Use for reports or branches about a battle that has a saved result.
- Saves keep values. Editing a mission's starting definition does not reset a campaign already in progress.

### Units, rearm, and supplies

- Unit appears only after a condition (unit Campaign Values box): `SpawnByVariableAND=DepotCaptured,IsTrue`
- `SpawnByVariableAND` is checked at mission load only. It does not create the unit later in battle. `SpawnByVariableOR` accepts any one condition.
- Task Force Mode rearm by variable (campaign.ini `[MissionN]`):

```ini
TaskForceModeRearmByVariableAND=SupplyShipSurvived,IsTrue
```

- `TaskForceModeRearmByVariableOR` allows alternative supply sources.
- Airbase condition and resources can link to named variables through `EffectivenessVariable`, `EffectivenessVariableMaximum`, `SupplyVariable`, and ammunition-variable settings.
- On completion, change numeric variables:

```ini
CampaignVariableSet_1=VariableId,number
CampaignVariableAdd_1=VariableId,number
```

- Use unique N values in the same sequence as any airbase actions.

### Conditional repairs for individual units

- `RearmByVariableAND/OR` and `RepairByVariableAND/OR` work in mission files. The Mission Editor's Campaign Values box does **not** accept or preserve them.
- Add them with a text editor after the final Mission Editor save. Reapply them if you save through the Mission Editor again.

Under the ship's existing section in the mission file:

```ini
RearmByVariableAND=DepotCaptured,IsTrue
```

- Leave `CampaignRearm` out of that appearance. An explicit `CampaignRearm` value takes priority over the condition.
- `RepairByVariableAND/OR` works the same way for repairs.

### Story pages and endings

- FreeEvent pages can read `Bool`, `Number`, `Text`, and `Exists` through XML/XAML bindings.
- `CampaignVariablesMission=2` selects Mission2's recorded values when available.
- `UnlockVariablesMission` separately controls whether the event opens.
- `[TaskForceMode] VictoryByVariableAND` can trigger `VictoryEvent`, the number of an unlocked ending event. The campaign victory can override the mission's normal result requirement.

### Completion flags (story events)

Flags record that something happened. Variables record mission-trigger outcomes. Keep them separate.

```ini
OnCompleteActionJSON={"setPersistentOnComplete":[{"key":"OrdersRead","value":"True"}]}
UnlockConditionsJSON={"persistentEquals":[{"key":"OrdersRead","value":"True"}]}
```

## 19. Player choices and optional rules

Campaign settings let the player choose rules at campaign start. Types: `Choice`, `Toggle`, `Number`. Define them in `campaign.ini`, not in the Mission Editor's scenario box.

```ini
[CampaignSettings]
Settings=SupplyPlan

[CampaignSetting_SupplyPlan]
Type=Choice
Options=Limited|Generous
Default=Limited
EditableInCampaign=False
DisplayAsToggle=True
Label_en=Supply Plan
Description_en=Choose the campaign's supply allocation.
OptionLabels_en=Limited|Generous
```

- If `[CampaignSettings]` exists, add the new name to its `Settings` list. Do not repeat the heading.
- The choice is saved as a campaign variable. Other rules then decide what changes. A "Generous" label adds no supplies by itself.
- `EditableInCampaign=False` keeps the choice fixed after the campaign starts. Use it for choices that set the opening inventory or reinforcement schedule.

Choose a formation file from the choice:

```ini
[TaskForceMode]
FormationsFileSetting=SupplyPlan
FormationsFile_Limited=formations_limited.ini
FormationsFile_Generous=formations_generous.ini
```

- Create both formation files with the group IDs your reinforcement entries request. Put different ships, aircraft, or arrival packages in each.
- `Label_en`, `Description_en`, `OptionLabels_en` explain the choice to the player.
