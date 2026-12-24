#!/usr/bin/env python3
"""Generate the 2025 Pacific Shield campaign shell, missions, briefings and rosters.

FROZEN. The authored files under campaigns/pacific-shield/ are the source of truth.
Do not re-run this script; it deletes and rewrites missions/.
"""

from __future__ import annotations

import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAMPAIGN = ROOT / "campaigns" / "pacific-shield"
MISSIONS = CAMPAIGN / "missions"

# Locked from Workshop 3418252667. usaf_f-22_s6 starts in 2026 and is not used.
F22_ID = "usaf_f-22_s5"


def offset(lat: float, lon: float, east_nm: float, north_nm: float) -> tuple[float, float]:
    return lat + north_nm / 60.0, lon + east_nm / (60.0 * math.cos(math.radians(lat)))


def briefing_xml(title: str, date_text: str, situation: str, mission: str, planning: str) -> str:
    return f"""<Grid xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
      xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml">
  <TextBlock FontSize="{{StaticResource Font.Size.Header}}" TextWrapping="Wrap">
    PACIFIC SHIELD - {title}
    <LineBreak/>{date_text}
    <LineBreak/><LineBreak/>SITUATION
    <LineBreak/>{situation}
    <LineBreak/><LineBreak/>MISSION
    <LineBreak/>{mission}
    <LineBreak/><LineBreak/>PLANNING
    <LineBreak/>{planning}
    <LineBreak/><LineBreak/>MAP ESTIMATES
    <LineBreak/>Outlines labelled Estimated are planning estimates, not engine-enforced engagement boundaries. Real 2025 weapon ranges drive the start distances. Emission control and offboard sensors are the opening problem.
  </TextBlock>
</Grid>
"""


MISSION_SPECS = [
    {
        "num": 1,
        "file": "01 Spratly Shadow.ini",
        "title": "1. SPRATLY SHADOW",
        "short": "Spratly Shadow",
        "date": (2025, 11, 10),
        "date_text": "10 November 2025",
        "lat": 9.8,
        "lon": 114.5,
        "sub_only": False,
        "parents": None,
        "optional": False,
        "airbase": None,
        "situation": "A freedom-of-navigation group is ambushed as fighting starts near the Spratly reef bases. Neutral fishing and coast-guard traffic is in the area.",
        "mission": "Survive the ambush, identify contacts, and sink the PLAN surface group. Avoid neutral ships.",
        "planning": "The surface group starts 180-250 nm out. Reef airbases sit 80-160 nm away. Start radar-silent and use offboard sensors.",
        "kills": "Destroy all hostile surface ships.",
        "difficulty": 3,
        "reward": 250,
    },
    {
        "num": 2,
        "file": "02 Bashi Gate.ini",
        "title": "2. BASHI GATE",
        "short": "Bashi Gate",
        "date": (2025, 11, 15),
        "date_text": "15 November 2025",
        "lat": 20.5,
        "lon": 121.0,
        "sub_only": False,
        "parents": "1",
        "optional": False,
        "airbase": None,
        "situation": "The Luzon Strait must be cleared for coalition transit. A submarine barrier and corvette pickets hold the gate.",
        "mission": "Destroy the submarine barrier and the corvette pickets.",
        "planning": "Submarines start 40-120 nm out. Surface pickets start 150-250 nm out.",
        "kills": "Destroy all hostile surface ships and all hostile submarines.",
        "difficulty": 3,
        "reward": 400,
    },
    {
        "num": 3,
        "file": "03 Blockade Line.ini",
        "title": "3. BLOCKADE LINE",
        "short": "Blockade Line",
        "date": (2025, 11, 20),
        "date_text": "20 November 2025",
        "lat": 23.8,
        "lon": 123.0,
        "sub_only": False,
        "parents": "2",
        "optional": False,
        "airbase": "hualien",
        "situation": "A PLAN blockade picket sits east of Taiwan. A convoy must reach Hualien or Su-ao. Taiwanese ports and airbases are objectives.",
        "mission": "Break the blockade picket, escort the convoy, and keep the Taiwanese port and airbase intact.",
        "planning": "First contact is 200-250 nm. The Type 055 is in the rear at 300-400 nm. H-6K bases are 400-500 nm west.",
        "kills": "Destroy all hostile surface ships. The convoy must arrive. Taiwanese objectives must survive.",
        "difficulty": 4,
        "reward": 600,
    },
    {
        "num": 4,
        "file": "04 Quiet Waters.ini",
        "title": "4. QUIET WATERS",
        "short": "Quiet Waters",
        "date": (2025, 11, 24),
        "date_text": "24 November 2025",
        "lat": 22.8,
        "lon": 119.6,
        "sub_only": True,
        "parents": "3",
        "optional": True,
        "airbase": None,
        "situation": "Optional submarine-only strike south of the Taiwan Strait. Civilian ro-ro hulls form the amphibious staging echelon.",
        "mission": "Sink the amphibious lift and its escorts.",
        "planning": "Escorts start 30-80 nm from the submarine launch area. Surface ships and airwing do not deploy.",
        "kills": "Destroy all hostile surface ships and the hostile submarine.",
        "difficulty": 4,
        "reward": 500,
    },
    {
        "num": 5,
        "file": "05 Kadena Under Fire.ini",
        "title": "5. KADENA UNDER FIRE",
        "short": "Kadena Under Fire",
        "date": (2025, 11, 28),
        "date_text": "28 November 2025",
        "lat": 26.4,
        "lon": 127.8,
        "sub_only": False,
        "parents": "3",
        "optional": False,
        "airbase": "kadena",
        "situation": "Kadena and Japanese Type 12 batteries are under air and missile attack. A carrier group holds west of Okinawa.",
        "mission": "Protect Kadena and the Type 12 battery and destroy the hostile surface group.",
        "planning": "The carrier group is about 150 nm west of Kadena. Mainland launchers are 450-650 nm away. Raids come from 400-600 nm.",
        "kills": "Destroy all hostile surface ships. Kadena must survive.",
        "difficulty": 4,
        "reward": 800,
    },
    {
        "num": 6,
        "file": "06 Second Island Chain.ini",
        "title": "6. SECOND ISLAND CHAIN",
        "short": "Second Island Chain",
        "date": (2025, 12, 3),
        "date_text": "3 December 2025",
        "lat": 13.5,
        "lon": 144.8,
        "sub_only": False,
        "parents": "3",
        "optional": False,
        "airbase": "guam",
        "situation": "Guam and Apra Harbor are inside DF-26 range. A Type 093B is shadowing the carrier.",
        "mission": "Protect Guam, hunt the 093B, and survive the ballistic salvo.",
        "planning": "DF-26 launchers are about 1,600-1,800 nm away. Open this mission in the Mission Editor and set a play area near 2,500 nm before the first campaign run. TODO-PC: confirm play-area INI keys.",
        "kills": "Destroy the hostile submarine. Guam must survive.",
        "difficulty": 4,
        "reward": 900,
    },
    {
        "num": 7,
        "file": "07 Northern Fleet Arrives.ini",
        "title": "7. NORTHERN FLEET ARRIVES",
        "short": "Northern Fleet Arrives",
        "date": (2025, 12, 8),
        "date_text": "8 December 2025",
        "lat": 16.0,
        "lon": 117.0,
        "sub_only": False,
        "parents": "6",
        "optional": False,
        "airbase": None,
        "situation": "An alternate-history Northern Fleet group, built around Kuznetsov, is west of Luzon and moving to join the PLAN Southern Theater. The real Kuznetsov was effectively retired in 2025; this appearance is a deliberate what-if.",
        "mission": "Intercept the Northern Fleet group before it links up.",
        "planning": "The Russian surface group starts 300-450 nm out. The Yasen starts 60-150 nm out.",
        "kills": "Destroy all hostile surface ships and the hostile submarine.",
        "difficulty": 5,
        "reward": 1100,
    },
    {
        "num": 8,
        "file": "08 Sea of Japan Sortie.ini",
        "title": "8. SEA OF JAPAN SORTIE",
        "short": "Sea of Japan Sortie",
        "date": (2025, 12, 11),
        "date_text": "11 December 2025",
        "lat": 40.5,
        "lon": 136.0,
        "sub_only": False,
        "parents": "7",
        "optional": True,
        "airbase": "iwakuni",
        "situation": "Optional JMSDF-heavy intercept of a Russian Pacific Fleet sortie from Vladivostok.",
        "mission": "Stop the Varyag group and the escorting submarine.",
        "planning": "The Varyag group starts 250-400 nm out. Coastal sites are 300+ nm away. TODO-PC: Bastion ID was not in the inventory; this mission uses wp_bal only.",
        "kills": "Destroy all hostile surface ships and the hostile submarine.",
        "difficulty": 4,
        "reward": 700,
    },
    {
        "num": 9,
        "file": "09 Philippine Sea Carrier Battle.ini",
        "title": "9. PHILIPPINE SEA CARRIER BATTLE",
        "short": "Philippine Sea Carrier Battle",
        "date": (2025, 12, 15),
        "date_text": "15 December 2025",
        "lat": 22.0,
        "lon": 130.0,
        "sub_only": False,
        "parents": "7",
        "optional": False,
        "airbase": "kadena",
        "situation": "Fujian and a Liaoning stand-in for Shandong are in the Philippine Sea with a heavy escort.",
        "mission": "Defeat both carrier groups and the escorting submarine.",
        "planning": "Carrier groups start 400-600 nm out. H-6K raids come from 800+ nm. TODO-PC: no Shandong model was indexed; plan_cv_liaoning is the stand-in.",
        "kills": "Destroy all hostile surface ships and the hostile submarine.",
        "difficulty": 5,
        "reward": 1300,
    },
    {
        "num": 10,
        "file": "10 Strait of Decision.ini",
        "title": "10. STRAIT OF DECISION",
        "short": "Strait of Decision",
        "date": (2025, 12, 20),
        "date_text": "20 December 2025",
        "lat": 24.3,
        "lon": 120.0,
        "sub_only": False,
        "parents": "9",
        "optional": False,
        "airbase": "hualien",
        "situation": "The invasion echelon is in the Taiwan Strait. Remaining Russian ships support the PLAN. Taiwanese ports and airbases must survive.",
        "mission": "Sink the amphibious echelon and escorts and keep Taiwan's ports and airbases alive.",
        "planning": "The amphibious echelon starts 120-200 nm out. Coastal sites are 150-300 nm. Launchers are 400-600 nm, inside the PRC missile umbrella.",
        "kills": "Destroy all hostile surface ships. Taiwanese objectives must survive.",
        "difficulty": 5,
        "reward": 0,
    },
]


def vessel_block(section: str, unit: str, variant: str, nation: str, pos: str, heading: int, waypoints: str, extra: str = "") -> str:
    radar = "False"
    return (
        f"[{section}]\n"
        f"Type={unit}\n"
        f"VariantReference={variant}\n"
        f"UnlimitedFuel=False\n"
        f"WeaponStatus=Free\n"
        f"CrewSkill=Trained\n"
        f"Morale=3\n"
        f"Nation={nation}\n"
        f"RelativePositionInNM={pos}\n"
        f"Telegraph=3\n"
        f"Heading={heading}\n"
        f"Waypoints={waypoints}\n"
        f"RadarsActive={radar}\n"
        f"{extra}"
    )


def write_mission(spec: dict) -> None:
    num = spec["num"]
    path = MISSIONS / spec["file"]
    briefing_dir = MISSIONS / f"{spec['file'][:-4]}_briefing"
    briefing_dir.mkdir(parents=True, exist_ok=True)
    (briefing_dir / "BriefingText_en.xml").write_text(
        briefing_xml(spec["title"], spec["date_text"], spec["situation"], spec["mission"] + " " + spec["kills"], spec["planning"]),
        encoding="utf-8",
    )
    lat, lon = spec["lat"], spec["lon"]
    year, month, day = spec["date"]
    lines = [
        "[Language_en]",
        f"Name={num}. {spec['short']}",
        f"Description={spec['mission']}",
        f"MissionBriefingAssetsDirectory=campaigns\\pacific-shield\\missions\\{spec['file'][:-4]}_briefing",
        f"MissionBriefingLeftPane=campaigns\\pacific-shield\\missions\\{spec['file'][:-4]}_briefing\\BriefingText_en.xml",
        "MissionBriefingGenerateMapFromSymbols=True",
        f"MissionBriefingMapInitialLatitude={lat:.6f}",
        f"MissionBriefingMapInitialLongitude={lon:.6f}",
        "MissionBriefingMapInitialZoom=5",
        f"Taskforce1StartMessage=Title=<size=24>Pacific Shield - Mission {num}</size>\\n{spec['title']}\\n<size=24>{spec['date_text']}</size>\\nBody={spec['situation']} {spec['mission']} {spec['kills']}\\nButtonText=Start mission\\nPopupStyle=Intro",
        "Taskforce1PlayerVictoryMessage=Title=MISSION ACCOMPLISHED\\nBody=The required objectives are complete.\\nButtonText=Continue playing\\nPopupStyle=Outro",
        "Taskforce1PlayerDefeatMessage=Title=MISSION FAILED\\nBody=The task force or a required objective was lost.\\nButtonText=Continue playing\\nPopupStyle=Outro",
        f"Objective_Main={spec['kills']}",
        "MapSymbol_OperatingAreaLabel_en=Operating area",
        "MapSymbol_ContactAreaLabel_en=Possible enemy activity (estimated)",
        "Zone_DeploymentLabel_en=Task force deployment",
        "Zone_SubmarineDeploymentLabel_en=Sub Patrol Box",
        "[Environment]",
        f"Date={year},{month},{day}",
        "Time=8,0",
        "ConvertTimeToLocal=False",
        "SeaState=3",
        "Clouds=Scattered",
        "WindDirection=NE",
        f"MapCenterLatitude={lat}",
        f"MapCenterLongitude={lon}",
        "LoadBackgroundData=True",
        "; TODO-PC: set play area in the Mission Editor so launch sites and airbases are inside it.",
        "[Mission]",
        "CampaignMission=True",
        f"Difficulty={spec['difficulty']}",
        "PlayerTaskforce=Taskforce1",
        "EnemyTaskforce=Taskforce2",
    ]

    tf1_vessels = 0
    tf1_subs = 0
    tf1_air = 0
    tf1_land = 0
    tf2_vessels = 0
    tf2_subs = 0
    tf2_air = 0
    tf2_helo = 0
    tf2_land = 0
    tf3_vessels = 0
    neutral = 0
    triggers = 3
    body: list[str] = []
    groups: list[str] = []
    hostile_kills: list[str] = []

    if spec["sub_only"]:
        tf1_subs = 1
        body.append(
            "[Taskforce1Submarine1]\n"
            "Type=usn_ssn_virginia_block4\n"
            "VariantReference=Variant1\n"
            "TaskForceModePlaceholderUnit=True\n"
            "TaskForceModeAnchor=True\n"
            "RadarsActive=False\n"
            "TowedArrayDeployed=True\n"
            "UnlimitedFuel=False\n"
            "CrewSkill=Trained\n"
            "Morale=3\n"
            "RelativePositionInNM=0.00,shallow,0.00\n"
            "Telegraph=2\n"
            "Nation=US\n"
            "Heading=270\n"
            "Waypoints=-20.00,shallow,0.00\n"
        )
    else:
        tf1_vessels = 1
        extra = "TaskForceModeAnchor=True\nStationRole=Core\n"
        if num in (3, 5, 7, 9, 10):
            extra += (
                "CustomAirGroup=True\n"
                "; TODO-PC: F-35B appears only if the Nimitz AircraftSupported override is active.\n"
                "usmc_f-35b=Squadron1,4\n"
                "usn_fa-18e_blk3=Squadron1,8\n"
                "usn_f-35c=Squadron2,4\n"
                "usn_e-2d=Squadron1,2\n"
                "usn_ea-18g=Squadron1,2\n"
            )
            body.append(
                vessel_block(
                    "Taskforce1Vessel1",
                    "usn_cvn_nimitz_2025",
                    "Variant3",
                    "US",
                    "20.00,0,0.00",
                    270,
                    "-10.00,0,0.00",
                    extra,
                )
            )
        else:
            body.append(
                vessel_block(
                    "Taskforce1Vessel1",
                    "usn_ddg_burke_f2a_091_sewip",
                    "Variant2",
                    "US",
                    "20.00,0,0.00",
                    270,
                    "-10.00,0,0.00",
                    extra,
                )
            )
        if num >= 2:
            tf1_air = 3
            body.append(
                "[Taskforce1Aircraft1]\nType=usn_fa-18e_blk3\nSquadronReference=Squadron1\n"
                "TaskForceModeAirTaskingRole=CAP\nTaskForceModeAirTaskingSlot=1\n"
                "LoadoutVariant=AirToAir\nRadarsActive=False\nUnlimitedFuel=False\n"
                "CrewSkill=Trained\nMorale=3\nNation=US\nRelativePositionInNM=0.00,20000,15.00\n"
                "Telegraph=3\nHeading=270\nWaypoints=-20.00,20000,15.00\n"
            )
            body.append(
                "[Taskforce1Aircraft2]\nType=usn_fa-18e_blk3\nSquadronReference=Squadron1\n"
                "TaskForceModeAirTaskingRole=CAP\nTaskForceModeAirTaskingSlot=1\n"
                "LoadoutVariant=AirToAir\nRadarsActive=False\nUnlimitedFuel=False\n"
                "CrewSkill=Trained\nMorale=3\nNation=US\nRelativePositionInNM=0.00,20000,-15.00\n"
                "Telegraph=3\nHeading=270\nWaypoints=-20.00,20000,-15.00\n"
            )
            body.append(
                "[Taskforce1Aircraft3]\nType=usn_e-2d\nSquadronReference=Squadron1\n"
                "TaskForceModeAirTaskingRole=Recon\nTaskForceModeAirTaskingSlot=1\n"
                "LoadoutVariant=Recon\nRadarsActive=False\nUnlimitedFuel=False\n"
                "CrewSkill=Trained\nMorale=3\nNation=US\nRelativePositionInNM=5.00,25000,0.00\n"
                "Telegraph=3\nHeading=270\nWaypoints=-15.00,25000,0.00\n"
            )

    # Enemy forces per mission
    if num == 1:
        ships = [
            ("Taskforce2Vessel1", "plan_type_052d_p4", "Variant1", -200, 10, 90),
            ("Taskforce2Vessel2", "plan_type_054a_p5", "Variant1", -205, -8, 90),
            ("Taskforce2Vessel3", "plan_type_052d_p4", "Variant2", -270, 20, 90),
            ("Taskforce2Vessel4", "plan_type_054a_p5", "Variant2", -275, -16, 90),
            ("Taskforce2Vessel5", "plan_type_056a", "Variant1", -230, 0, 90),
        ]
        groups = [
            "Group1=FirstContact|Spratly opening screen|Taskforce2Vessel1,Taskforce2Vessel2,Taskforce2Vessel5",
            "Group2=SecondEchelon|Spratly second echelon|Taskforce2Vessel3,Taskforce2Vessel4",
        ]
        land = [
            ("china_small_airbase", "Variant1", 9.90, 114.00, "Fiery Cross stand-in"),
            ("china_small_airbase", "Variant2", 10.20, 114.40, "Subi stand-in"),
            ("pla_hq-9b_tel", "Variant1", 9.92, 114.02, "HQ-9B"),
            ("pla_yj-12_tel", "Variant1", 9.88, 113.98, "YJ-12B"),
        ]
        air = [("plaaf_j-11b", "Squadron1", "AirToAir"), ("plaaf_j-10c", "Squadron1", "AirToAir")]
    elif num == 2:
        ships = [
            ("Taskforce2Vessel1", "plan_type_056a", "Variant1", -180, 12, 90),
            ("Taskforce2Vessel2", "plan_type_056a", "Variant2", -190, 0, 90),
            ("Taskforce2Vessel3", "plan_type_056a", "Variant3", -200, -12, 90),
        ]
        groups = ["Group1=FirstContact|Bashi corvette pickets|Taskforce2Vessel1,Taskforce2Vessel2,Taskforce2Vessel3"]
        land = []
        air = [("plan_y-9fq", "Squadron1", "ASW")]
        tf2_subs = 3
        tf2_helo = 1
    elif num == 3:
        ships = [
            ("Taskforce2Vessel1", "plan_type_052d_p4", "Variant1", -220, 12, 90),
            ("Taskforce2Vessel2", "plan_type_054a_p5", "Variant1", -225, -10, 90),
            ("Taskforce2Vessel3", "plan_type_052d_p4", "Variant2", -280, 18, 90),
            ("Taskforce2Vessel4", "plan_type_054a_p5", "Variant2", -285, -16, 90),
            ("Taskforce2Vessel5", "plan_type_055_2026", "Variant1", -360, 0, 90),
        ]
        groups = [
            "Group1=FirstContact|Blockade picket|Taskforce2Vessel1,Taskforce2Vessel2",
            "Group2=SecondEchelon|Blockade second line|Taskforce2Vessel3,Taskforce2Vessel4",
            "Group3=Rear|Type 055 rear group|Taskforce2Vessel5",
        ]
        land = []
        air = [("plaaf_h-6k_late", "Squadron1", "AntiShip"), ("plaaf_kj-500", "Squadron1", "AEW")]
        tf3_vessels = 2
        neutral = 1
    elif num == 4:
        ships = [
            ("Taskforce2Vessel1", "civ_ms_roro_a", "Variant6", -50, 8, 90),
            ("Taskforce2Vessel2", "civ_ms_roro_ferry", "Variant1", -55, -8, 90),
            ("Taskforce2Vessel3", "plan_type_054a_p5", "Variant1", -60, 0, 90),
            ("Taskforce2Vessel4", "plan_type_056a", "Variant1", -45, 14, 90),
        ]
        groups = [
            "Group1=FirstContact|Amphibious staging lift|Taskforce2Vessel1,Taskforce2Vessel2,Taskforce2Vessel3,Taskforce2Vessel4"
        ]
        land = []
        air = [("plan_y-9fq", "Squadron1", "ASW")]
        tf2_subs = 1
        tf2_helo = 1
    elif num == 5:
        ships = [
            ("Taskforce2Vessel1", "plan_type_052d_p4", "Variant3", -210, 10, 90),
            ("Taskforce2Vessel2", "plan_type_054a_p5", "Variant3", -215, -10, 90),
        ]
        groups = ["Group1=FirstContact|East China Sea screen|Taskforce2Vessel1,Taskforce2Vessel2"]
        land = [
            ("pla_df-21d_tel", "Variant1", 26.1, 119.3, "DF-21D"),
            ("pla_cj-10_tel", "Variant1", 26.3, 119.1, "CJ-10"),
        ]
        air = [
            ("plaaf_h-6k_late", "Squadron1", "AntiShip"),
            ("plaaf_j-16", "Squadron1", "AirToAir"),
            ("plaaf_j-10c", "Squadron1", "AirToAir"),
        ]
        tf1_land = 2
    elif num == 6:
        ships = []
        groups = []
        land = [("pla_df-26b_tel", "Variant1", 28.2, 118.0, "DF-26B")]
        air = [("plaaf_h-6n", "Squadron1", "AntiShip")]
        tf2_subs = 1
        tf1_land = 1
    elif num == 7:
        ships = [
            ("Taskforce2Vessel1", "ru_cv_kuznetsov", "Variant1", -380, 0, 90),
            ("Taskforce2Vessel2", "rfn_ffg_22350_1-4", "Variant1", -370, 12, 90),
            ("Taskforce2Vessel3", "rfn_ffg_22350_1-4", "Variant2", -370, -12, 90),
            ("Taskforce2Vessel4", "wp_bpk_udaloy_98", "Variant1", -360, 6, 90),
        ]
        groups = [
            "Group1=Rear|Northern Fleet Kuznetsov group|Taskforce2Vessel1,Taskforce2Vessel2,Taskforce2Vessel3,Taskforce2Vessel4"
        ]
        land = []
        air = []
        tf2_subs = 2
        body.append(
            "[Taskforce2Vessel1]\nType=ru_cv_kuznetsov\nVariantReference=Variant1\n"
            "CustomAirGroup=True\nwp_su-33=Squadron1,8\nwp_mig-29kr=Squadron1,6\nwp_ka_27m=Squadron1,4\n"
            "UnlimitedFuel=False\nWeaponStatus=Free\nCrewSkill=Trained\nMorale=3\nNation=Soviet\n"
            "RelativePositionInNM=-380.00,0,0.00\nTelegraph=3\nHeading=90\nWaypoints=-200.00,0,0.00\nRadarsActive=False\n"
        )
        ships = ships[1:]
    elif num == 8:
        ships = [
            ("Taskforce2Vessel1", "wp_rkr_varyag_12", "Variant1", -320, 0, 90),
            ("Taskforce2Vessel2", "wp_bpk_udaloy3", "Variant1", -310, 10, 90),
            ("Taskforce2Vessel3", "rfn_cvt_20380_7-12", "Variant1", -300, -10, 90),
            ("Taskforce2Vessel4", "rfn_cvt_20385", "Variant1", -305, 4, 90),
        ]
        groups = ["Group1=SecondEchelon|Pacific Fleet sortie|Taskforce2Vessel1,Taskforce2Vessel2,Taskforce2Vessel3,Taskforce2Vessel4"]
        land = [("wp_bal", "Variant1", 42.8, 132.9, "Bal")]
        air = [("wp_su-30sm", "Squadron1", "AirToAir"), ("wp_su-35s", "Squadron1", "AirToAir")]
        tf2_subs = 1
        tf1_land = 1
    elif num == 9:
        ships = [
            ("Taskforce2Vessel1", "plan_cv_fujian_rsa", "Variant1", -480, 20, 90),
            ("Taskforce2Vessel2", "plan_cv_liaoning", "Variant1", -500, -20, 90),
            ("Taskforce2Vessel3", "plan_type_055_2026", "Variant3", -460, 8, 90),
            ("Taskforce2Vessel4", "plan_type_055_2026", "Variant2", -470, -8, 90),
            ("Taskforce2Vessel5", "plan_type_052d_p4", "Variant1", -420, 16, 90),
            ("Taskforce2Vessel6", "plan_type_052d_p3", "Variant1", -425, 0, 90),
            ("Taskforce2Vessel7", "plan_type_052d_p4", "Variant2", -430, -16, 90),
            ("Taskforce2Vessel8", "plan_type_054a_p5", "Variant1", -400, 10, 90),
            ("Taskforce2Vessel9", "plan_type_054a_p5", "Variant2", -405, -10, 90),
        ]
        groups = [
            "Group1=Rear|Fujian carrier group|Taskforce2Vessel1,Taskforce2Vessel3,Taskforce2Vessel5,Taskforce2Vessel8",
            "Group2=Rear|Liaoning stand-in carrier group|Taskforce2Vessel2,Taskforce2Vessel4,Taskforce2Vessel6,Taskforce2Vessel7",
            "Group3=Rear|Southern frigate screen|Taskforce2Vessel9",
        ]
        land = []
        air = [("plaaf_h-6k_late", "Squadron1", "AntiShip")]
        tf2_subs = 1
        tf1_land = 1
    else:
        ships = [
            ("Taskforce2Vessel1", "civ_ms_roro_a", "Variant6", -150, 8, 90),
            ("Taskforce2Vessel2", "civ_ms_roro_ferry", "Variant1", -155, -8, 90),
            ("Taskforce2Vessel3", "plan_type_055_2026", "Variant1", -180, 0, 90),
            ("Taskforce2Vessel4", "plan_type_052d_p4", "Variant1", -170, 14, 90),
            ("Taskforce2Vessel5", "plan_type_054a_p5", "Variant1", -165, -14, 90),
            ("Taskforce2Vessel6", "plan_type_056a", "Variant1", -140, 4, 90),
            ("Taskforce2Vessel7", "rfn_ffg_22350_1-4", "Variant1", -220, 20, 90),
        ]
        groups = [
            "Group1=FirstContact|Invasion echelon|Taskforce2Vessel1,Taskforce2Vessel2,Taskforce2Vessel6",
            "Group2=FirstContact|Strait escort screen|Taskforce2Vessel3,Taskforce2Vessel4,Taskforce2Vessel5",
            "Group3=SecondEchelon|Northern Fleet remnant|Taskforce2Vessel7",
        ]
        land = [
            ("pla_hq-9b_tel", "Variant1", 24.5, 118.1, "HQ-9B"),
            ("pla_yj-12_tel", "Variant1", 24.4, 118.0, "YJ-12B"),
            ("pla_df-21d_tel", "Variant1", 25.0, 112.4, "DF-21D"),
        ]
        air = [("plaaf_j-16", "Squadron1", "AntiShip"), ("plaaf_j-10c", "Squadron1", "AirToAir")]
        tf3_vessels = 2
        tf1_land = 1

    for section, unit, variant, east, north, heading in ships:
        nation = "China"
        if unit.startswith(("ru_", "wp_", "rfn_")):
            nation = "Soviet"
        if unit.startswith("civ_"):
            nation = "China"
        body.append(
            vessel_block(
                section,
                unit,
                variant,
                nation,
                f"{east:.2f},0,{north:.2f}",
                heading,
                f"{east + 80:.2f},0,{north:.2f}/SetSensors,SurfaceSearch_On",
            )
        )
        tf2_vessels += 1
        hostile_kills.append(section)

    if num == 7:
        tf2_vessels += 1
        hostile_kills.insert(0, "Taskforce2Vessel1")

    if tf2_subs:
        if num == 2:
            subs = [
                ("Taskforce2Submarine1", "plan_ssn_type_093a_rsa", "Variant1", -80, 10),
                ("Taskforce2Submarine2", "plan_ss_type_039b", "Variant1", -60, -8),
                ("Taskforce2Submarine3", "plan_ss_type_039b", "Variant2", -70, 4),
            ]
        elif num == 4:
            subs = [("Taskforce2Submarine1", "plan_ss_type_039b", "Variant1", -40, 6)]
        elif num == 6:
            subs = [("Taskforce2Submarine1", "plan_ssn_type_093b_rsa", "Variant1", -90, 8)]
        elif num == 7:
            subs = [
                ("Taskforce2Submarine1", "wp_ssgn_yasen", "Variant1", -100, 6),
                ("Taskforce2Submarine2", "wp_ss_improved_kilo", "Variant1", -70, -10),
            ]
        elif num == 8:
            subs = [("Taskforce2Submarine1", "wp_ssgn_yasen_m", "Variant1", -90, 8)]
        else:
            subs = [("Taskforce2Submarine1", "plan_ssn_type_093b_rsa", "Variant1", -110, 6)]
        tf2_subs = len(subs)
        for section, unit, variant, east, north in subs:
            nation = "Soviet" if unit.startswith("wp_") else "China"
            body.append(
                f"[{section}]\nType={unit}\nVariantReference={variant}\nUnlimitedFuel=False\n"
                f"WeaponStatus=Free\nCrewSkill=Trained\nMorale=3\nNation={nation}\n"
                f"RelativePositionInNM={east:.2f},shallow,{north:.2f}\nTelegraph=2\nHeading=90\n"
                f"Waypoints={east + 30:.2f},shallow,{north:.2f}|{east + 30:.2f},shallow,{north + 10:.2f}|"
                f"{east:.2f},shallow,{north + 10:.2f}|{east:.2f},shallow,{north:.2f}|Loop\n"
                f"RadarsActive=False\n"
            )
            hostile_kills.append(section)

    if tf2_helo:
        body.append(
            "[Taskforce2Helicopter1]\nType=plan_z-20f\nSquadronReference=Squadron1\n"
            "LoadoutVariant=ASW\nUnlimitedFuel=False\nCrewSkill=Trained\nMorale=3\nNation=China\n"
            "RelativePositionInNM=-90.00,200,8.00\nTelegraph=3\nHeading=90\n"
            "Waypoints=-70.00,200,8.00\n"
        )

    for i, (unit, squadron, loadout) in enumerate(air, start=1):
        nation = "Soviet" if unit.startswith("wp_") else "China"
        body.append(
            f"[Taskforce2Aircraft{i}]\nType={unit}\nSquadronReference={squadron}\n"
            f"LoadoutVariant={loadout}\nWeaponStatus=Free\nRadarsActive=True\nUnlimitedFuel=False\n"
            f"CrewSkill=Trained\nMorale=3\nNation={nation}\n"
            f"RelativePositionInNM=-420.00,28000,{10 * i:.2f}\nTelegraph=3\nHeading=90\n"
            f"Waypoints=-180.00,28000,{10 * i:.2f}\n"
        )
        tf2_air += 1

    land_index = 0
    for unit, variant, llat, llon, label in land:
        land_index += 1
        radar = "True" if "hq-" in unit or "yj-" in unit or unit == "wp_bal" else "False"
        body.append(
            f"[Taskforce2LandUnit{land_index}]\nType={unit}\nVariantReference={variant}\n"
            f"UnlimitedFuel=False\nWeaponStatus=Free\nRadarsActive={radar}\nCrewSkill=Trained\n"
            f"Morale=3\nGeoPosition={llat},{llon},grounded\nNation=China\nHeading=90\n"
            f"; {label}\n"
        )
        if unit == "china_small_airbase":
            body.append("CustomAirGroup=True\nFlightDeckAIDisabled=True\nplaaf_j-11b=Squadron1,4\nplaaf_j-10c=Squadron1,4\n")
    tf2_land = land_index

    if spec["airbase"] == "kadena":
        tf1_land = max(tf1_land, 1)
        body.append(
            "[Taskforce1LandUnit1]\nType=usa_airbase\nVariantReference=Variant1\n"
            "UnlimitedFuel=False\nCrewSkill=Trained\nMorale=3\nNation=US\n"
            "GeoPosition=26.355,127.768,grounded\nHeading=50\nCustomAirGroup=True\n"
            f"; TODO-PC: replace {F22_ID} after confirming the F-22 mod unit ID.\n"
            f"{F22_ID}=Squadron1,4\nraaf_f-35a=Squadron1,4\n"
        )
        if num == 5:
            body.append(
                "[Taskforce1LandUnit2]\nType=jp_12ssmht\nVariantReference=Variant1\n"
                "UnlimitedFuel=False\nWeaponStatus=Free\nRadarsActive=True\nCrewSkill=Trained\n"
                "Morale=3\nNation=Japan\nGeoPosition=26.20,127.70,grounded\nHeading=270\n"
            )
            tf1_land = 2
    elif spec["airbase"] == "guam":
        body.append(
            "[Taskforce1LandUnit1]\nType=usa_airbase\nVariantReference=Variant1\n"
            "UnlimitedFuel=False\nCrewSkill=Trained\nMorale=3\nNation=US\n"
            "GeoPosition=13.584,144.930,grounded\nHeading=70\nCustomAirGroup=True\n"
            f"{F22_ID}=Squadron1,4\nraaf_f-35a=Squadron1,4\n"
        )
        tf1_land = 1
    elif spec["airbase"] == "hualien":
        body.append(
            "[Taskforce1LandUnit1]\nType=usa_airbase\nVariantReference=Variant1\n"
            "UnlimitedFuel=False\nCrewSkill=Trained\nMorale=3\nNation=RoC\n"
            "GeoPosition=24.023,121.618,grounded\nHeading=40\nCustomAirGroup=True\n"
            "usaf_f-16a=Squadron2,4\n"
        )
        tf1_land = 1
    elif spec["airbase"] == "iwakuni":
        body.append(
            "[Taskforce1LandUnit1]\nType=usa_airbase\nVariantReference=Variant1\n"
            "UnlimitedFuel=False\nCrewSkill=Trained\nMorale=3\nNation=US\n"
            "GeoPosition=34.144,132.236,grounded\nHeading=20\nCustomAirGroup=True\n"
            "raaf_f-35a=Squadron1,4\nusmc_f-35b=Squadron1,4\n"
        )
        tf1_land = 1

    if tf3_vessels:
        body.append(
            "[Taskforce3Vessel1]\nType=usn_ddg_kidd\nVariantReference=Variant1\n"
            "UnlimitedFuel=False\nWeaponStatus=Free\nRadarsActive=False\nCrewSkill=Trained\n"
            "Morale=3\nNation=RoC\nRelativePositionInNM=8.00,0,12.00\nTelegraph=2\nHeading=270\n"
            "Waypoints=-10.00,0,12.00\n"
        )
        body.append(
            "[Taskforce3Vessel2]\nType=usn_ffg_oliver_hazard_perry_mlu\nVariantReference=Variant1\n"
            "UnlimitedFuel=False\nWeaponStatus=Free\nRadarsActive=False\nCrewSkill=Trained\n"
            "Morale=3\nNation=RoC\nRelativePositionInNM=8.00,0,-12.00\nTelegraph=2\nHeading=270\n"
            "Waypoints=-10.00,0,-12.00\n"
        )
    if neutral:
        body.append(
            "[NeutralVessel1]\nType=civ_ms_freighter_a\nVariantReference=Variant4\n"
            "UnlimitedFuel=False\nWeaponStatus=Hold\nRadarsActive=True\nCrewSkill=Trained\n"
            "Morale=3\nNation=US\nRelativePositionInNM=10.00,0,20.00\nTelegraph=3\nHeading=270\n"
            "Waypoints=-30.00,0,20.00\n"
        )

    kill_list = ",".join(hostile_kills) if hostile_kills else "Taskforce2Submarine1"
    min_kills = len(hostile_kills) if hostile_kills else 1
    player_loss_type = "Submarine" if spec["sub_only"] else "Vessel"
    body.append(
        "[Trigger1]\nName=Start\nCondition_Condition1_Type=Time\nCondition_Condition1_Time=5\n"
        "ConditionsCompleted=<Condition1>\nAction_Taskforce1_Message=Taskforce1StartMessage\n"
    )
    body.append(
        "[Trigger2]\nName=Required kills complete\n"
        f"Condition_Condition1_Type=UnitDestroyed\nCondition_Condition1_Units={kill_list}\n"
        f"Condition_Condition1_MinimumUnits={min_kills}\n"
        "Condition_Condition2_Type=HasNoUnitsOfType\nCondition_Condition2_Taskforce=Taskforce1\n"
        f"Condition_Condition2_UnitType={player_loss_type}\n"
        "ConditionsCompleted=<Condition1> AND NOT <Condition2>\n"
        "Action_Taskforce1_Message=Taskforce1PlayerVictoryMessage\n"
        "Action_EndMission=True\nAction_Victory=Taskforce1\nAction_ObjectivesCompleted=Main\n"
    )
    body.append(
        "[Trigger3]\nName=Player force destroyed\n"
        "Condition_Condition1_Type=HasNoUnitsOfType\nCondition_Condition1_Taskforce=Taskforce1\n"
        f"Condition_Condition1_UnitType={player_loss_type}\n"
        "ConditionsCompleted=<Condition1>\n"
        "Action_Taskforce1_Message=Taskforce1PlayerDefeatMessage\n"
        "Action_EndMission=True\nAction_Victory=Taskforce2\nAction_ObjectivesFailed=Main\n"
    )
    body.append("[Taskforce1_Objectives]\nMain=20,-20,Complete,Main\n")
    body.append(
        "[MapSymbols]\nNumberOfSymbols=2\nSymbol1=MapSymbol_OperatingArea\nSymbol2=MapSymbol_ContactArea\n"
        "[MapSymbol_OperatingArea]\nKind=Circle\nLabelKey=MapSymbol_OperatingAreaLabel\nColor=Blue\n"
        f"GeoPoint={lat},{lon}\nRadiusNm=220.0\nBorderColor=Blue\nBorderWidth=1.5\nFillOpacity=0.05\n"
        "BorderOpacity=0.65\nFillStyle=Fill\nVisibleIn=CampaignMap,BriefingMap\n"
        "[MapSymbol_ContactArea]\nKind=Oval\nLabelKey=MapSymbol_ContactAreaLabel\nColor=Red\n"
        f"GeoPoint={lat},{lon - 3}\nRadiusXNm=180.0\nRadiusZNm=120.0\nBearing=0\nBorderColor=Red\n"
        "BorderWidth=1.5\nFillOpacity=0.04\nBorderOpacity=0.7\nFillStyle=Fill\n"
        "VisibleIn=CampaignMap,BriefingMap\n"
        "[Zones]\nNumberOfZones=2\nZone1=Zone_Deployment\nZone2=Zone_SubmarineDeployment\n"
        "[Zone_Deployment]\nType=Deployment\nShape=Rectangle\nLabelKey=Zone_DeploymentLabel\n"
        f"Side=Blue\nColor=Blue\nGeoPoint={lat},{lon + 0.4}\nWidthNm=40\nHeightNm=40\n"
        "AllowedUnitTypes=Vessel,Submarine,Helicopter,Aircraft,Land\nVisibleIn=CampaignMap,BriefingMap\n"
        "[Zone_SubmarineDeployment]\nType=Deployment\nShape=Rectangle\nLabelKey=Zone_SubmarineDeploymentLabel\n"
        f"Side=Blue\nColor=Blue\nGeoPoint={lat + 0.1},{lon + 0.2}\nWidthNm=30\nHeightNm=30\n"
        "AllowedUnitTypes=Submarine\nVisibleIn=CampaignMap,BriefingMap\n"
    )

    counts = [
        f"NumberOfTaskforce1Vessels={tf1_vessels}",
        f"NumberOfTaskforce1Submarines={tf1_subs}",
        f"NumberOfTaskforce1Aircraft={tf1_air}",
        f"NumberOfTaskforce1LandUnits={tf1_land}",
        f"NumberOfTaskforce2Vessels={tf2_vessels}",
        f"NumberOfTaskforce2Submarines={tf2_subs}",
        f"NumberOfTaskforce2Aircraft={tf2_air}",
        f"NumberOfTaskforce2Helicopters={tf2_helo}",
        f"NumberOfTaskforce2LandUnits={tf2_land}",
        f"NumberOfTaskforce3Vessels={tf3_vessels}",
        f"NumberOfNeutralVessels={neutral}",
        f"NumberOfTriggers={triggers}",
    ]
    path.write_text("\n".join(lines + counts) + "\n" + "".join(body), encoding="utf-8")
    spec["_groups"] = groups
    spec["_kills"] = hostile_kills


def write_campaign_files() -> None:
    (ROOT / "_info.ini").write_text(
        "[Language_en]\n"
        "Name=Pacific Shield (2025 Taiwan Crisis)\n"
        "Description=A fictional 2025 U.S.-led coalition Task Force Mode campaign. Ten missions run from 10 November to 20 December 2025. Runtime behaviour still requires game testing.\n\n"
        "[Compatibility]\nApproximateVersion=0.9.0\n",
        encoding="utf-8",
    )
    campaign = [
        "[File]",
        "Base=campaigns/pacific-shield/campaign.ini",
        "",
        "[Campaign]",
        "Type=Linear",
        "Difficulty=4",
        "Length=10",
        "DisplayFormat=MapView",
        "CampaignMapUI=Standard",
        "",
        "[TaskForceMode]",
        "Enabled=True",
        "UnitAcquisitionRules=points",
        "DefaultUnitAcquisitionRule=points",
        "EnableMultipleTaskForces=False",
        "TaskForceRequireFlagship=False",
        "DefaultTaskForceName=Task Force Pacific Shield",
        "TaskForceNameOptions=Task Force Pacific Shield|CTF 71|Coalition Strike Group",
        "CommanderSettingsFile=commander_settings.ini",
        "RosterFile=player_task_force_roster.ini",
        "DynamicGenerationFormationMultiplier=1",
        "TaskForceDifficultyPresets=Easy|Moderate|Difficult",
        "DefaultTaskForceDifficultyPreset=Moderate",
        "ShipIncludesAirwing=True",
        "StartingPoints=500",
        "PointCap=500",
        "CompletionPointRewardMultiplier=1",
        "CSARPointModifier=10",
        "PurchaseLoadouts=True",
        "EnableStoresEditor=False",
        "BasicShipLoadoutVariants=Default",
        "MaxLoadoutYear=2025",
        "CrewSkillInitial=Trained",
        "CrewSkillThresholds=Trained:1|Seasoned:2|Veterans:5|Ultra:9",
        "UnitDecommissionPointReturnModifier=0.25",
        "UnitDismissPointReturnModifier=0.5",
        "DamageToAllowRepair=Light,Moderate",
        "DamageToDisallowRepair=Heavy",
        "RepairPointsCost=Light,0.1|Moderate,0.25",
        "",
        "[TaskForceModeDifficulty_Easy]",
        "Name=Easy",
        "StartingPoints=650",
        "PointCap=650",
        "ShipIncludesAirwing=True",
        "PurchaseLoadouts=False",
        "RepairCostModifier=0.75",
        "",
        "[TaskForceModeDifficulty_Moderate]",
        "Name=Moderate",
        "StartingPoints=500",
        "PointCap=500",
        "ShipIncludesAirwing=True",
        "PurchaseLoadouts=True",
        "RepairCostModifier=1",
        "",
        "[TaskForceModeDifficulty_Difficult]",
        "Name=Difficult",
        "StartingPoints=400",
        "PointCap=400",
        "ShipIncludesAirwing=False",
        "PurchaseLoadouts=True",
        "RepairCostModifier=1.25",
        "",
        "[Language_en]",
        "Name=Pacific Shield (2025 Taiwan Crisis - Task Force Mode)",
        "Description=A fictional 2025 Taiwan crisis campaign. Command a U.S.-led coalition against the PLA and a Russian Pacific plus Northern Fleet force.",
        "",
        "[Missions]",
        "NumberOfMissions=10",
        "",
    ]
    for spec in MISSION_SPECS:
        campaign.append(f"[Mission{spec['num']}]")
        campaign.append("Type=Mission")
        campaign.append(f"MissionFile=campaigns/pacific-shield/missions/{spec['file']}")
        campaign.append("TaskForceModeMissionGenerationType=Generated")
        campaign.append("IsUnlocked=True" if spec["num"] == 1 else "IsUnlocked=False")
        campaign.append("IsComplete=False")
        if spec["parents"]:
            campaign.append("RequiredResult=CostlyVictory")
            campaign.append(f"Parents={spec['parents']}")
        campaign.append("TaskForceModeDeploymentOptions=True")
        campaign.append("TaskForceModeDeploymentZoneRestrictions=False")
        if spec["sub_only"]:
            campaign += [
                "TaskForceModeIncludesTaskForce=False",
                "TaskForceModeIncludesAirwing=False",
                "TaskForceModeIncludesSubmarine=True",
                "MinVessels=0",
                "MaxVessels=0",
                "MinSubmarines=1",
                "MaxSubmarines=6",
            ]
        else:
            campaign += [
                "TaskForceModeIncludesTaskForce=True",
                "TaskForceModeIncludesAirwing=True",
                "TaskForceModeIncludesSubmarine=True",
            ]
            if spec["num"] >= 2:
                campaign += [
                    "TaskForceModeAirTaskingAvailable=True",
                    "TaskForceModeAirTaskingFlight1=CAP|CAP|Fighter|2|AirToAir/AirToAirLongRange/AirToAirIntercept",
                    "TaskForceModeAirTaskingFlight2=Recon|Recon|MPA/ASW/ESM/AEW|1|Recon/AEW/ASW/EW",
                ]
            if spec["airbase"]:
                campaign += [
                    "TaskForceModeAirbaseSection=Taskforce1LandUnit1",
                    "TaskForceModeAirbasePrepAvailable=True",
                    "TaskForceModeAirbasePrepReadySlots=2",
                    "TaskForceModeAirbasePrepInProgressSlots=2",
                ]
        campaign += [
            "TaskForceModeRearm=True",
            "TaskForceModeRepair=True",
            "TaskForceModeEnableTaskForceBuilder=True",
            f"TaskForceModeCompletionPoints={spec['reward']}",
            f"TaskForceModeCompletionCapPoints={spec['reward']}",
            f"Name_en={spec['num']}. {spec['short']}",
            f"MapShortName_en={spec['num']:02d}",
            f"Description_en={spec['mission']} ({spec['date_text']})",
            f"MissionIntro_en={spec['kills']}",
        ]
        if spec["optional"]:
            campaign.append("MissionSequenceName_en=SIDE MISSION")
            campaign.append("MissionSpecialNote_en=Optional mission. You may skip it and continue the main arc.")
        if spec["num"] == 10:
            campaign.append("TaskForceModeFinalMission=True")
        campaign.append("")
    (CAMPAIGN / "campaign.ini").write_text("\n".join(campaign), encoding="utf-8")

    (CAMPAIGN / "player_task_force_roster.ini").write_text(
        "; 2025 Pacific Shield roster. TODO-PC: confirm Builder prices after 0.8.2 auto-pricing.\n"
        "[AllowedVessels]\n"
        "usn_cvn_nimitz_2025=Variant3|800\n"
        "usn_cvn_ford=Variant1|850\n"
        "usn_cg_bunker_hill_vls_2024=Variant1,Variant2,Variant3|250\n"
        "usn_ddg_burke_f2a_091_sewip=Variant2|220\n"
        "usn_ddg_burke_f1_052_late=Variant1,Variant2,Variant3,Variant4|200\n"
        "usn_ddg_burke_f3_125=Variant1|230\n"
        "usn_lcs_freedom_suw_late=Variant1,Variant2,Variant3,Variant4,Variant5|140\n"
        "usn_lhd_wasp=Variant1,Variant2,Variant3,Variant4,Variant5|420\n"
        "usn_lha_tripoli=Variant1|430\n"
        "jmsdf_ddg_maya=Variant1,Variant2|230\n"
        "jmsdf_ddg_atago=Variant1,Variant2|220\n"
        "jmsdf_ffg_mogami=Variant1,Variant2,Variant3|150\n"
        "jmsdf_dd_asahi=Variant1,Variant2|180\n"
        "ran_ddg_hobart=Variant1,Variant2,Variant3|220\n"
        "ran_ffh_anzac=Variant4,Variant7,Variant10|140\n"
        "ran_lhd_canberra=Variant1|400\n"
        "; Taiwan proxies. Dates on base-game Kidd/OHP end before 2025; allow-listed.\n"
        "usn_ddg_kidd=Variant1,Variant2,Variant3,Variant4|180\n"
        "usn_ffg_oliver_hazard_perry_mlu=Variant1|130\n"
        "\n[AllowedSubmarines]\n"
        "usn_ssn_virginia_block3=Variant1,Variant2|270\n"
        "usn_ssn_virginia_block4=Variant1,Variant2|280\n"
        "rocn_ss_hai_shih=Variant1,Variant2|90\n"
        "\n[AllowedAircraft]\n"
        "usn_fa-18e_blk3=Squadron1,Squadron2|50\n"
        "usn_fa-18f_blk3=Squadron1,Squadron2|50\n"
        "usn_f-35c=Squadron2,Squadron7|55\n"
        "usmc_f-35b=Squadron1,Squadron2|50\n"
        "usn_ea-18g=Squadron1,Squadron2|48\n"
        "usn_e-2d=Squadron1,Squadron2|45\n"
        "usn_p-8a=Squadron1,Squadron2|45\n"
        f"; Workshop 3418252667: {F22_ID} is the 2017 Increment 3.2B airframe. usaf_f-22_s6 starts in 2026.\n"
        f"{F22_ID}=Squadron1|60\n"
        "raaf_f-35a=Squadron1,Squadron2|50\n"
        "usaf_f-16a=Squadron2|35\n"
        "\n[AllowedHelicopters]\n"
        "usn_mh-60r=Squadron1,Squadron2|25\n"
        "usmc_mv-22b=Squadron1|30\n",
        encoding="utf-8",
    )

    groups = ["; 2025 tactical groups. Bands: FirstContact 180-250, SecondEchelon 250-350, Rear 350-500.\n"]
    roster = ["; Fixed 2025 enemy units. Documentation and validator input.\n"]
    for spec in MISSION_SPECS:
        groups.append(f"[Mission{spec['num']}]")
        if spec["_groups"]:
            groups.extend(spec["_groups"])
        else:
            groups.append("; No hostile surface group")
        groups.append("")
        roster.append(f"[Mission{spec['num']}]")
        roster.append("See mission INI for exact variants.")
        roster.append("")
    (CAMPAIGN / "surface_tactical_groups.ini").write_text("\n".join(groups), encoding="utf-8")
    (CAMPAIGN / "enemy_theater_roster.ini").write_text("\n".join(roster), encoding="utf-8")


def main() -> None:
    raise SystemExit(
        "Frozen: campaigns/pacific-shield is now hand-edited. "
        "Do not re-run tools/generate_2025_campaign.py; it deletes and rewrites missions/."
    )
    MISSIONS.mkdir(parents=True, exist_ok=True)
    for old in MISSIONS.glob("*"):
        if old.is_file():
            old.unlink()
        elif old.is_dir():
            for child in old.glob("*"):
                child.unlink()
            old.rmdir()
    for spec in MISSION_SPECS:
        write_mission(spec)
    write_campaign_files()
    print(f"Wrote {len(MISSION_SPECS)} missions")


if __name__ == "__main__":
    main()
