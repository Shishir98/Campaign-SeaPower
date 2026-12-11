---
name: sea-power-mission-ini
description: Edit Sea Power mission .ini files directly for conditional triggers, weather and sea state actions, custom air groups, teleports and formations, side transfers, popup/intel/objective messages, voice lines, scripted attacks, CivilianRoute aircraft spawning, and XML briefings. Use when authoring or debugging Sea Power mission .ini syntax outside the Mission Editor.
---

# Sea Power Mission INI Reference

Based on Techno's "Mission Creation Community Guide" (`id=3392721470`). Note: many of these features have since been added to the Mission Editor UI, but the `.ini` schemas below remain useful when editing mission `.ini` files directly or building briefings.

## Core Workflow & Caveats

- **Editor overwrite rule:** Manual `.ini` edits are lost if you reopen and save the mission in the Mission Editor, or launch it from the editor (which recompiles). Build unit positions and waypoints in the Mission Editor first, then do manual `.ini` logic edits and test via the **Scenarios** menu.
- **Counts must match:** When adding triggers or civilian routes manually, update `NumberOfTriggers` and `NumberOfCivilianRoutes` in `[Mission]`.
- **Comment characters:** Avoid `#` or `/` inside message text or trigger names; they can be parsed as comments and break the mission file.
- **Trigger timing:** Triggers set to fire right at mission start or during heavy time acceleration may not fire reliably.
- **Official references in base game:**
  - `StreamingAssets/original/documentation/Mission Editor. Triggers and conditions.docx`
  - `StreamingAssets/original/missions/Demo/MissionFileInformation.ini`
  - `StreamingAssets/original/missions/Warsaw Pact/Breakthrough.ini`

## Conditional Triggers

A trigger has three parts: definition (`Name`, `Description`), conditions (`Condition_<Name>_*`), and actions (`Action_*`):

```ini
[Trigger1]
Name=MissionFail_CarrierLost
Description=Ends mission if the player carrier is sunk
Condition_NimitzSunk_Description=Checks if the Nimitz is sunk
Condition_NimitzSunk_Type=UnitDestroyed
Condition_NimitzSunk_Units=Taskforce1Vessel1
Condition_NimitzSunk_MinimumUnits=1
ConditionsCompleted=
Action_Taskforce1_Message=Taskforce1MissionFail_CarrierLostMessage
Action_EndMission=True
Action_Victory=Taskforce2
```

- Time values are in seconds from mission start; positions are in NM relative to mission center.
- Combine multiple conditions in `ConditionsCompleted` using logical operators (`AND`, `OR`, `NOT`), e.g., `UnitLost` `AND NOT` `UnitsInTheArea`.

## Weather & Sea State

Inside a trigger:

```ini
Action_SetSeaState=3
Action_SetClouds=Clear
Action_SetRain=True
Action_SetThunderstorm=False
Action_SetSnow=False
Action_SetFog=False
```

- `Action_SetSeaState`: `0`–`12` (`1`–`10` recommended).
- `Action_SetClouds`: `Clear`, `Scattered`, `Scattered_1`, `Scattered_2`, `Broken`, `Broken_2`, `Broken_3`, `Overcast`.
- `Action_SetThunderstorm=True` only works when clouds are `Overcast`.
- Sea state and weather affect ambient noise and submarine detection.

## Custom Air Groups

Overwrite the default air wing on any carrier or airbase:

```ini
[Taskforce2Vessel7]
Type=wp_takr_kiev
VariantReference=Variant1
CustomAirGroup=True
FlightDeckAIDisabled=True
wp_yak-38=Squadron2,12|Squadron4,12
wp_ka-25=Default,4
wp_ka-27=Squadron1,16
```

- `CustomAirGroup=True` clears the default air group; omitting aircraft lines spawns the unit with no aircraft.
- Aircraft unsupported by the platform are ignored; counts are capped by platform hangar capacity.
- `FlightDeckAIDisabled=True` prevents autonomous AI launches (useful when controlling launches via `CivilianRoute`).
- Aircraft IDs are listed in `StreamingAssets/original/aircraft`.

## Teleports, Formations & Changing Sides

### Teleports & Formations
`Action_TeleportToPositon` (note game spelling) spawns multiple units on top of each other unless they belong to a default formation in `[Mission]`:

```ini
Taskforce1_Formation1=Taskforce1Vessel1,Taskforce1Vessel2|My Teleport Squadron|LineAbreast|0.5|OverrideSpawnPositions
```

Format: `UnitList|FormationName|FormationType|SpacingNM|OverrideSpawnPositions`

- Default formation types: `Loose`, `Circle`, `Vic`, `Echelon`, `LineAbreast`, `LineAstern`, `Box` (`Convoy` and `Battlegroup` are WIP).
- `OverrideSpawnPositions` (optional) reforms units into the formation shape and spacing on teleport. Disbanding the formation causes units to teleport into one point.

### Changing Sides
`Action_UnitTransferToTaskForce` swaps a unit's side (blue/red/green) and clears its existing orders. Re-issue orders in the same trigger:

```ini
Action_UnitHeading=125
Action_UnitTelegraph=2
Action_UnitVelocityInKnots=10
Action_UnitWaypoints=-5.2,0,-7.4|-2.4,0,-7.82|-1.23,0,-5.67
```

## Messages: Pop Up, Intelligence & Objectives

### Pop Up Messages
Pauses the game and shows `Title|Body|Button`:

```ini
; Inside [TriggerN]
Action_Taskforce1_Message=Taskforce1MissionEndMessage

; Inside [Language_en]
Taskforce1MissionEndMessage=<size=40><color=Lime>MISSION COMPLETE |Well done, you have completed your objectives.\n\nThis operation is a success.|Exit Mission
```

- Supports `<size=...>`, `<color=Name>`, hex `<color=#RRGGBB>`, `\n` linebreaks, and emojis.

### Intelligence Messages
Timestamped persistent log in the Intelligence tab (XAML tags do not work here):

```ini
; Inside [TriggerN]
Action_Taskforce1_Intel=StartIntel

; Inside [Language_en]
StartIntel=Primary Objective: Destroy the Weapons Complex
```

### Objectives (AAR)
Requires three parts: definition section, `[Language_en]` text, and trigger action:

```ini
[Taskforce1_Objectives]
ProtectYorktown=0,-10,Complete
DestroyTransports=10,-15,Fail
DestroyAirbase=5,0,Fail,Hidden

[Language_en]
Objective_ProtectYorktown=Main: The Yorktown must survive
Objective_DestroyTransports=Main: Identify and sink all enemy transports
Objective_DestroyAirbase=Bonus: Destroy the airbase

; Inside [TriggerN] — use comma-separated list on ONE line
Action_ObjectivesCompleted=DestroyTransports,ProtectYorktown
Action_ObjectivesFailed=ProtectYorktown
```

- Format: `ID=CompletedScore,FailedScore,StatusAtMissionEnd[,Hidden]`.
- Do **not** put multiple `Action_ObjectivesCompleted` or `Action_ObjectivesFailed` lines in one trigger; comma-separate them on a single line.
- `Hidden` hides the objective in the AAR until completed or failed.

## Voice Lines & Custom Audio

Inside a trigger:

```ini
Action_Taskforce1_VoiceMessage=NewTaskReceived
```

- Common vanilla keys: `MissionFail`, `MissionComplete`, `NewTaskReceived`, `NewIntelReceived`, `ObjectiveComplete`, `ObjectiveFailed` (full list in `StreamingAssets/original/audio/voiceover/voice.ini`).
- NATO vs WP voice is chosen automatically from the player's unit nation.
- Custom `.wav`: place the `.wav` and an updated `voice.ini` in your mod's matching folder structure, defining `<Key>=audio/voiceover/.../File.wav,<priority>`.

## Scripted Attacks & SSGN Missiles

Inside a unit section:

```ini
Attack=Taskforce2Vessel1,1,usn_agm-84,1,wp_3
```

- Template: `targetObject,timeOfAttack[,ammunitionFileName][,numberOfShots][,waypointNumber]|...`
  - `targetObject` (1st, required), `timeOfAttack` (2nd, optional, seconds from start or from reaching waypoint).
  - Remaining optional fields: ammo filename, shot count, `wp_<N>`. If the waypoint does not exist, the attack is canceled.
  - Works on any side against any target, but the unit (or its team) must have vision of the target at attack time.
- **Guided missile submarines (SSGN):** Do not fire missiles by default. Enable per-target in `[Taskforce2Submarine1]`:
  ```ini
  AllowedTargetForMissiles=Taskforce1Vessel2,Taskforce1Vessel5
  ```
  (Use `Attack=` instead if you want controlled salvos rather than an all-missile dump.)

## Civilian Routes (Scripted Unit Spawning)

Launches aircraft from an airbase or carrier along predetermined waypoints (works for any side, not just civilians). Place `[CivilianRouteN]` at top level (e.g. bottom of `.ini`) and set `NumberOfCivilianRoutes=<N>` in `[Mission]`:

```ini
[CivilianRoute3]
StartTime=600
Taskforce=Taskforce2
SpawnFrom=Taskforce2LandUnit7
DespawnAt=Taskforce2LandUnit7
UnitType=Aircraft
AllowedUnits=wp_mig-25pd,usn_f-4j
AllowedNations=all
AllowedLoadouts=AirToAirLongRange,LongRangeIntercept
EnableWeaponsAtWaypoint=1
MaxUnits=5
SpawnInGroupsOf=2
SpawnInterval=300,400
Waypoints=-12.3005,3000,-8.0941|5.4689,3000,-3.1688
```

- `SpawnFrom` must actually hold the requested aircraft (pair with `CustomAirGroup=True` and `FlightDeckAIDisabled=True` to control variants/squadrons).
- `Taskforce` is effectively overridden by the launching platform's side.
- `AllowedLoadouts=all` for units without loadouts.
- `EnableWeaponsAtWaypoint`: waypoint index where AI switches from strict waypoint-following to engaging team-detected targets.
- `SpawnInterval` acts as a spawn queue against `MaxUnits` (total live units, not groups); when a live unit lands or is destroyed, a queued unit launches immediately.
- `Waypoints`: `X,AltitudeFeet,Z` pipe-separated; use at least two waypoints.

## Briefings & Mod Folder Structure

In `[Language_en]` of the mission `.ini`:

```ini
MissionBriefingAssetsDirectory=missions/My Mod/briefings/My Mission 1 Briefing
MissionBriefingAssetsSearchPattern=*.jpg,*.png
MissionBriefingLeftPane=missions/My Mod/briefings/My Mission 1 Briefing/mm1_left.xml
MissionBriefingRightPane=missions/My Mod/briefings/My Mission 1 Briefing/mm1_right.xml
```

- Put a `_info.ini` containing `[General]` / `Hidden=True` inside the `briefings/` folder so it does not appear in the in-game scenario browser.
- Panes are `.xml` files supporting BBCode and XAML (copy a vanilla example such as `StreamingAssets/original/missions/NATO/Trollfjorden_briefing`).
- Left pane convention: 5-paragraph Operations Order (SMEAC adapted): `1. Situation`, `2. Mission`, `3. Execution`, `4. Enemy OOB`, `5. Friendly OOB`, `6. Remarks`.
- Mod root `_info.ini`: `[Language_en]` with `Name=` and `Description=`.
