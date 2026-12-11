# Linear Campaign Reference

Source: Triassic Games, "How to Create a Linear Campaign in Sea Power" (Dec 2026), sections 1 to 6. Task Force Mode topics are in [reference-task-force-mode.md](reference-task-force-mode.md). Airbases, variables, and dynamic generation are in [reference-airbases-variables.md](reference-airbases-variables.md).

## Contents
- Campaign text boxes and file roles
- Folder and paths
- Minimal linear campaign and sequencing
- Results ladder
- Map view
- Story events (FreeEvent, NewspaperEvent)
- Branching
- Unit persistence

## Campaign text boxes and file roles

- Mission Editor: Scenario > Advanced Settings > tick **Campaign Mission** to show Campaign Values boxes for the scenario, units, and triggers.
- Scenario box: settings with section headings (for example `[CampaignVariables]`).
- Unit box (Groups, select unit, below its controls): settings one per line, **no** vessel or aircraft heading.
- Trigger box: settings without a `[TriggerN]` heading.
- Hiding the boxes by unticking Campaign Mission does not clear their contents.
- `campaign.ini` is edited in a text editor. Keep the `.ini` extension on all supporting files.

## Folder and paths

```
StreamingAssets/MyCampaignMod/
  _info.ini
  campaigns/my-campaign/
    campaign.ini
    commander_settings.ini
    player_task_force_roster.ini
    campaign_formations.ini
    campaign_localization.ini
    campaign_installations_airbases.ini
    campaign_installations_ports.ini
    enemy_theater_roster.ini
    missions/01 Patrol.ini, 02 Intercept.ini
    art/
```

`_info.ini`:

```ini
[Language_en]
Name=My Campaign Mod
Description=A two-mission naval campaign.
```

- Enable the mod in the game's mod interface.
- Campaign can also go in `StreamingAssets/user/campaigns/my-campaign`.
- Write mission paths from `campaigns/` onward: `MissionFile=campaigns/my-campaign/missions/01 Patrol.ini`.
- Settings such as `RosterFile` and `AirbasesFile` accept just the filename when the file sits beside `campaign.ini`.
- Bundled examples to copy from: Calculus of Conflict, Pacific Strike, Strike Group Molniya, South Atlantic campaigns.

## Minimal linear campaign

Complete starting `campaign.ini` from the guide:

```ini
[File]
Base=campaigns/my-campaign/campaign.ini

[Campaign]
Type=Linear
Difficulty=2
DisplayFormat=Legacy

[Language_en]
Name=My First Campaign
Description=Two connected naval missions.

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

Rules:
- `IsUnlocked=True` makes an entry available immediately.
- `Parents=` lists the entries that must be complete first. `Parents=1,2` requires both.
- `NumberOfMissions` = total `[MissionN]` entries, including story events. Use it, not `Length`.
- Number `[MissionN]` sections in order.
- Mission Editor creates the scenario-side settings. `campaign.ini` holds sequencing and rules.

## Results ladder

`RequiredResult` is the lowest result that counts as completing the entry. Write names exactly as shown. Lowest to highest:

`CompleteDefeat`, `CrushingDefeat`, `DecisiveDefeat`, `MajorDefeat`, `Defeat`, `MinorDefeat`, `MarginalDefeat`, `TechnicalDefeat`, `PyrrhicVictory`, `Draw`, `CostlyVictory`, `MarginalVictory`, `MinorVictory`, `Victory`, `SignificantVictory`, `MajorVictory`, `DecisiveVictory`

- `RequiredResult=CostlyVictory` accepts CostlyVictory through DecisiveVictory.
- `RequiredResult=Defeat` accepts Defeat and anything better, including victories. It does not force the player to lose.
- `Incomplete` is valid and is used when `RequiredResult` is omitted. It sets no minimum.
- Choose `RequiredResult` so every outcome you want to branch on can still complete the entry (see Branching).

## Map view

Replace the existing `[Campaign]` settings (do not add a second heading):

```ini
[Campaign]
Type=Linear
Difficulty=2
DisplayFormat=MapView
CampaignMapUI=Standard
HideCompletedMissionNodes=True
```

- Works for ordinary linear and Task Force Mode campaigns.
- Uses locations and dates from the missions. Set map centres and Environment settings in the Mission Editor.

## Story events

Story events are numbered `[MissionN]` entries, count toward `NumberOfMissions`, and are edited in a text editor.

### FreeEvent

```ini
[Mission3]
Type=FreeEvent
IsUnlocked=False
IsComplete=False
Parents=2
Name_en=NEW ORDERS
Description_en=Headquarters issues the next assignment.
AssetsPath_en=campaigns/my-campaign/art
FilePath_en=campaigns/my-campaign/art/new_orders_en.xml
```

- `FilePath_en` points to the page XML/XAML.
- `AssetsPath_en` points to the folder with its images and support files.
- Copy an existing page and its images from a bundled campaign as a starting point. Page layout is XML/XAML, not INI.
- To have the next battle follow the orders, give that battle `Parents=3` (the event's entry number).
- Use an unused entry number for a new event. Editing an existing event means editing its section, not creating a second one.

### NewspaperEvent

- Builds a newspaper from fields such as `NewspaperDate_en`, `NewspaperArticle1Headline_en`, and `NewspaperArticle1Body_en`.
- Copy a complete newspaper entry from a bundled campaign for image and caption settings.
- Use FreeEvent for custom layout or multi-page documents.
- `UseAuthoredNavigation=True` for documents with their own page navigation. A simple page can omit it.
- `OriginalLanguage` and `DocumentFollowsGameLanguage` choose the language version shown.
- Different reports after different outcomes: see Branching and the variables reference.

## Branching

Branches can lead to missions or story events. They work without Task Force Mode.

Example with two routes after Mission2, driven by `DepotCaptured` (a campaign variable; setup is in the variables reference):

```ini
[Mission4]
IsUnlocked=False
Parents=2
UnlockByVariableAND=DepotCaptured,IsTrue
UnlockVariablesMission=2

[Mission5]
IsUnlocked=False
Parents=2
UnlockByVariableAND=DepotCaptured,IsFalse
UnlockVariablesMission=2
```

- Keep each entry's existing `MissionFile`, name, and description. Merge the new settings under existing headings.
- `UnlockVariablesMission=2` reads the value recorded after Mission2, even if it changes later.
- `Parents=2` still requires Mission2 to count as complete. Its `RequiredResult` must allow every outcome that can lead to either route. For example, `RequiredResult=Defeat` accepts any outcome from Defeat upward.
- `Parents=4,5` requires both entries to be complete. It does **not** rejoin mutually exclusive routes.
- To rejoin routes: have either route set the same campaign variable on finish, then open the shared mission when that variable is True.
- `SingleAttempt=True` on a mission entry allows only one recorded attempt.

## Unit persistence

Lets a ship return in later missions with its damage and remaining ammunition. Works without Task Force Mode or purchasing.

Give the unit an identity in each mission it appears in (unit Campaign Values box, or the ship's existing section in a text editor):

```
CampaignTag=PatrolEscort CampaignRearm=False CampaignRepair=False
```

- `CampaignTag` is the name the campaign uses to recognise the ship. Keep the same tag, ship type, and hull identity each time. Different units need different tags.
- The tag does not need to match the numbered vessel section.
- A surviving ship keeps its condition and ammunition. It can sit out a mission and return later with the same tag.
- A destroyed ship does not return in later missions with that tag, even if placed there and `CampaignRepair=True`. Repair fixes a survivor; it does not revive a sunk ship.
- Later appearance settings:
  - `CampaignRepair=True` returns the ship repaired.
  - `CampaignRearm=True` refills ammunition.
  - `False` (or omitted) carries the earlier damage and ammunition use forward.
- A loadout change can force a rearm because the new fitting may use different weapons.
- Conditional repair and rearm by earlier outcome: see the variables reference.
- Task Force Mode manages identities of the player's purchased or assigned ships itself. Manual `CampaignTag`s are for recurring units you place by hand.
