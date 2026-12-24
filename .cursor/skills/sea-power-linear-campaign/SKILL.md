---
name: sea-power-linear-campaign
description: Author linear and Task Force Mode campaigns for Sea Power, covering campaign.ini mission sequencing and results, story events, branching, unit persistence, Task Force Builder rosters and prices, Points and Waves acquisition, reinforcement formations, Air Tasking, campaign airbases, repairs and ports, campaign variables, commanders, and dynamic enemy generation. Use when creating or editing campaign.ini, [MissionN] entries, player_task_force_roster.ini, campaign_formations.ini, campaign_installations_*.ini, enemy_theater_roster.ini, campaign_localization.ini, commander_settings.ini, or Mission Editor Campaign Values boxes.
---

# Sea Power Linear Campaign Author

Based on Triassic Games' guide "How to Create a Linear Campaign in Sea Power" (Ian, Dec 2026). Detailed key reference lives in three files. Read the one that matches the task:

- [reference-linear-campaign.md](reference-linear-campaign.md): folder setup, `[Campaign]`/`[Missions]`/`[MissionN]`, results, story events, branching, unit persistence.
- [reference-task-force-mode.md](reference-task-force-mode.md): `[TaskForceMode]`, roster, prices, difficulty, generation types, multiple task forces, deployment zones, Waves, Air Tasking, aircraft prep, repairs, ports, rewards, commanders, ribbons.
- [reference-airbases-variables.md](reference-airbases-variables.md): campaign airbases, post-mission airbase actions, dynamic enemy generation, campaign variables, player choices.

This skill covers the general Sea Power campaign mechanics. For 2025 Pacific Shield invariants (required mods, named objectives, tactical groups, EMCON, validators), also follow [sea-power-mission-author](../sea-power-mission-author/SKILL.md).

## Workflow

1. **Scope the feature set.** Start with the smallest working setup: a sequence of missions, then add features one at a time (Section "Feature decision guide").
2. **Create or extend the campaign folder** (see Folder layout). Never edit base-game files under `original`; put work in a user or mod folder.
3. **Edit `campaign.ini` by merging into existing headings.** Do not add a second `[Campaign]` or `[TaskForceMode]`.
4. **Author mission-side settings in the Mission Editor** (Campaign Mission ticked in Scenario > Advanced Settings), or in a text editor using the same keys.
5. **Keep names identical everywhere.** Variable names, Airbase IDs, formation IDs, `CampaignTag`s, flight `RoleId`s, and zone IDs must match exactly across files.
6. **Verify by reading back.** Check mission numbering, every `Parents` and `Mission` reference, and every referenced file exists. Runtime behaviour is only verified in-game; state that explicitly rather than claiming it.

## Folder layout

```
StreamingAssets/
  MyCampaignMod/
    _info.ini                       [Language_en] Name= Description=
    campaigns/
      my-campaign/
        campaign.ini
        player_task_force_roster.ini
        commander_settings.ini
        campaign_formations.ini
        campaign_localization.ini
        campaign_installations_airbases.ini
        campaign_installations_ports.ini
        enemy_theater_roster.ini
        missions/
          01 Patrol.ini
          02 Intercept.ini
        art/
```

- A user campaign can also live directly in `StreamingAssets/user/campaigns/my-campaign`.
- Supporting files beside `campaign.ini` can be referenced by filename only (for example `RosterFile=player_task_force_roster.ini`).
- Mission references are written from `campaigns/` onward, with no `StreamingAssets` or mod folder: `MissionFile=campaigns/my-campaign/missions/01 Patrol.ini`.

## Where each setting goes

| Setting location | Used for | Heading rule |
|---|---|---|
| Scenario "Campaign Values" box | `[CampaignVariables]` and other scenario-wide values | Include section headings |
| Unit "Campaign Values" box (select unit in Groups) | `CampaignTag`, `TaskForceModeAnchor`, `TaskForceModeReplacedUnitIndex`, `SpawnByVariable*`, `DynamicGeneration*` | No section heading |
| Aircraft "Campaign Values" box (aircraft selector) | `TaskForceModeAirTaskingRole`, `TaskForceModeAirTaskingSlot`, `CampaignAirbase` | No section heading |
| Trigger "Campaign Values" box | `Action_Variable*`, `Condition_<key>_*` | No `[TriggerN]` heading |
| `campaign.ini` | `[Campaign]`, `[Missions]`, `[MissionN]`, `[TaskForceMode]`, `[CampaignAirbases]`, `[DynamicUnitGeneration]`, `[CampaignSettings]` | Full sections |
| Supporting `.ini` files | Rosters, formations, airbases, ports, localization, commander settings, dynamic rosters | Full sections |

The Mission Editor preserves supported Campaign Values on load and save. The exceptions are the older `RearmByVariableAND/OR` and `RepairByVariableAND/OR` keys, which must be added by text editor after the last Mission Editor save.

## Feature decision guide

| Goal | Start here |
|---|---|
| Two or more missions in order | `reference-linear-campaign.md` sections 3 and the results ladder |
| Story page between battles | `FreeEvent` / `NewspaperEvent` in the linear reference, section 4 |
| Route A vs route B | Branching in linear reference, section 5 (`UnlockByVariableAND`, `UnlockVariablesMission`) |
| Ship survives into later missions | Unit persistence (`CampaignTag`), linear reference, section 6 |
| Player buys a force with points | Task Force Mode reference, sections 7 to 8 |
| Player receives scheduled groups instead of buying | Waves, Task Force Mode reference, section 11 |
| Player force placed around one start ship | `TaskForceModeMissionGenerationType=Generated` + `TaskForceModeAnchor=True` |
| Player ships fill fixed slots in a scripted layout | `Replaced` + `TaskForceModeReplacedUnitIndex`, Task Force Mode reference, section 9 |
| Several groups, reserve, deployment limits | Task Force Mode reference, section 10 |
| Airborne CAP/Recon at mission start | Air Tasking, Task Force Mode reference, section 12 |
| Land base with persistent aircraft | Airbases reference, section 13 |
| Base changes after a mission | Airbases reference, section 14 |
| Repairs taking time, ports, ammo stock | Task Force Mode reference, section 15 |
| Medals, ribbons, commander rank | Task Force Mode reference, section 16 |
| Random enemy groups | Airbases & variables reference, section 17 |
| Remember a choice or count | Airbases & variables reference, section 18 |
| Player-selectable rules | Airbases & variables reference, section 19 |

## Checklists

### First linear campaign
- [ ] `_info.ini` in the mod folder, mod enabled in-game
- [ ] `campaign.ini` has `[File] Base=`, `[Campaign] Type=Linear`, `[Missions] NumberOfMissions=<total entries including events>`
- [ ] Mission1 has `IsUnlocked=True`; later entries have `Parents=` and `IsUnlocked=False`
- [ ] Every `MissionN` has `Type`, `MissionFile`, `IsComplete`, `Name_en`, `Description_en`
- [ ] `RequiredResult` uses an exact name from the ladder (for example `CostlyVictory`)

### First Task Force Mode campaign
- [ ] `[TaskForceMode] Enabled=True`, `RosterFile`, `StartingPoints`, `PointCap`
- [ ] `player_task_force_roster.ini` lists every unit you want buyable, with `[AllowedVessels]`, `[AllowedSubmarines]`, `[AllowedAircraft]` or `[AllowedHelicopters]` as needed
- [ ] Each modded unit has `[TaskForce] TaskForceCost=` in its unit file, or a `|cost` override in the roster
- [ ] Generated mission entries have `TaskForceModeMissionGenerationType=Generated`, `TaskForceModeIncludesTaskForce=True`, `TaskForceModeEnableTaskForceBuilder=True`
- [ ] Exactly one player vessel per generated mission carries `TaskForceModeAnchor=True` (or the first player vessel is used)

### Replaced mission
- [ ] `TaskForceModeMissionGenerationType=Replaced` on that entry
- [ ] Slots marked `TaskForceModeReplacedUnitIndex=1, 2, 3...` in fill order
- [ ] Triggers still point at section names that will exist after generation

### Air Tasking
- [ ] `TaskForceModeAirTaskingAvailable=True` on the entry
- [ ] Unique `TaskForceModeAirTaskingFlightN` keys (never repeat a key)
- [ ] Each aircraft has `TaskForceModeAirTaskingRole` matching a `RoleId`, and its own `TaskForceModeAirTaskingSlot`

### Campaign variable use
- [ ] Each variable is defined in the scenario box of every mission that reads or writes it
- [ ] Triggers that set variables use `Action_Variable*`
- [ ] Names are spelled identically everywhere

## Common pitfalls

- `NumberOfMissions` counts story events as well as battles. Use it, not `Length`.
- Number `[MissionN]` sections in playing order, and keep each number unique.
- `Parents=4,5` means both must complete. It does not join mutually exclusive routes. Use a shared variable to rejoin.
- A variable defined only in `campaign.ini` is not available during a battle. Define it in the mission's scenario box.
- A trigger cannot set an undefined variable.
- `SpawnByVariable*` is checked at mission load only. It does not spawn units mid-battle.
- A destroyed unit does not return in later missions, even if placed again with `CampaignRepair=True`.
- `CampaignTag` on a unit must be consistent in every mission it appears in.
- `JoinTaskForce=True` works only on vessel, submarine, aircraft, and helicopter sections. Not land units, airbases, weapons, or enemies.
- `TaskForceModeRepair=True` only makes repair available. The unit still needs repairable damage and points.
- Destroying a linked airfield in battle does not remove its campaign base. Use explicit airbase actions or a variable-driven effect (per Ian's Dec 7 clarification).
- `CampaignAirbaseRemove_N` removes a base for good. Setting `Effectiveness=0` only makes aircraft unavailable and keeps the base.
- Completion airbase actions run only when the entry counts as complete and the result is accepted. Use each action number once per entry. A bad entry can block the whole group.
- In Waves, `CampaignForcePresets` delivers the group. In Points, use `CampaignForcePresetsPoints`. If a campaign offers both, list both on the same entry. Otherwise Points players never receive the group.
- A hull should have only one delivery or withdrawal per wave. A delivery and withdrawal of the same hull in one wave conflict.
- Do not combine old `[TaskForceModeDeploymentZones]` / `GeoPoint` zones with the newer `[MapContent]` zones.
- Unrecognised `TaskForceModeMissionGenerationType` values are treated as Generated. Use exact spellings: `Generated`, `Replaced`, `Authored`.
- `RearmByVariableAND/OR` and `RepairByVariableAND/OR` are dropped by the Mission Editor. Re-add them by text editor after the last Mission Editor save.

## Examples

Minimal two-mission linear entry, from the guide:

```ini
[Missions]
NumberOfMissions=2

[Mission1]
Type=Mission
MissionFile=campaigns/my-campaign/missions/01 Patrol.ini
IsUnlocked=True
IsComplete=False
RequiredResult=CostlyVictory
Name_en=PATROL
MissionSequenceName_en=MISSION 1
Description_en=Secure the patrol area.

[Mission2]
Type=Mission
MissionFile=campaigns/my-campaign/missions/02 Intercept.ini
IsUnlocked=False
IsComplete=False
Parents=1
RequiredResult=CostlyVictory
Name_en=INTERCEPT
MissionSequenceName_en=MISSION 2
Description_en=Intercept the approaching enemy force.
```

Mission Editor Campaign Values entries. No headings in unit and trigger boxes:

- Starting player ship (unit box): `TaskForceModeAnchor=True`
- Persistent ship (unit box): `CampaignTag=PatrolEscort CampaignRearm=False CampaignRepair=False`
- Depot-capture trigger (trigger box): `Action_VariableSet=DepotCaptured,True`

Scenario box (headings required):

```ini
[CampaignVariables]
DepotCaptured=False,0,
```
