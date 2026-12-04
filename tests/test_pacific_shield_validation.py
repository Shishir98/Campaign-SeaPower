import math
import re
import unittest
from collections import Counter
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch

import validate_pacific_shield as campaign


ROOT = Path(__file__).resolve().parents[1]
MISSIONS = ROOT / "campaigns" / "pacific-shield" / "missions"


class CampaignValidationTests(unittest.TestCase):
    def test_distance_is_measured_to_rectangle_edge(self):
        unsafe = campaign.minimum_distance_to_deployment_zone_nm(0, 0, 20, 20, 0, 108 / 60)
        safe = campaign.minimum_distance_to_deployment_zone_nm(0, 0, 20, 20, 0, 112 / 60)
        self.assertLess(unsafe, 100)
        self.assertGreater(safe, 100)

    def test_required_kills_follow_positive_trigger_completion(self):
        sections = {
            "Trigger1": {
                "Action_Victory": "Taskforce1",
                "Condition_Condition1_Type": "TriggerCompleted",
                "Condition_Condition1_Triggers": "Trigger2",
                "ConditionsCompleted": "<Condition1>",
            },
            "Trigger2": {
                "Condition_Condition1_Type": "UnitDestroyed",
                "Condition_Condition1_Units": "Taskforce2Vessel1,Taskforce2Vessel2",
                "Condition_Condition1_MinimumUnits": "2",
                "ConditionsCompleted": "<Condition1>",
            },
        }
        expected = {"Taskforce2Vessel1", "Taskforce2Vessel2"}
        self.assertEqual(campaign.required_destroyed_targets_in_victory_chain(sections), expected)
        sections["Trigger1"]["ConditionsCompleted"] = "NOT <Condition1>"
        self.assertEqual(campaign.required_destroyed_targets_in_victory_chain(sections), set())
        sections["Trigger1"]["ConditionsCompleted"] = "<Condition1>"
        sections["Trigger2"]["Condition_Condition1_MinimumUnits"] = "1"
        self.assertEqual(campaign.required_destroyed_targets_in_victory_chain(sections), set())

    def test_required_kills_must_apply_to_every_victory_path(self):
        sections = {
            "Trigger1": {
                "Action_Victory": "Taskforce1",
                "Condition_Condition1_Type": "UnitDestroyed",
                "Condition_Condition1_Units": "Taskforce2Vessel1",
                "Condition_Condition1_MinimumUnits": "1",
                "ConditionsCompleted": "<Condition1>",
            },
            "Trigger2": {
                "Action_Victory": "Taskforce1",
                "Condition_Condition1_Type": "Time",
                "ConditionsCompleted": "<Condition1>",
            },
        }
        self.assertEqual(campaign.required_destroyed_targets_in_victory_chain(sections), set())

    def test_escort_victories_require_player_arrival_and_all_ships(self):
        escort_count = 0
        for path in sorted(MISSIONS.glob("*.ini")):
            report = campaign.Report()
            sections = campaign.parse_ini(path, report)
            arrivals = [
                (name, trigger) for name, trigger in sections.items()
                if re.fullmatch(r"Trigger\d+", name)
                and trigger.get("Condition_Condition1_Type") == "UnitsInTheArea"
            ]
            if not arrivals:
                continue
            escort_count += 1
            with self.subTest(mission=path.name):
                self.assertEqual(len(arrivals), 1)
                arrival_name, arrival = arrivals[0]
                victory = next(trigger for trigger in sections.values()
                               if trigger.get("Action_Victory") == "Taskforce1")
                self.assertEqual(victory["ConditionsCompleted"],
                                 "<Condition1> AND <Condition2> AND NOT <Condition3>")
                self.assertEqual(victory["Condition_Condition1_Type"], "TriggerCompleted")
                self.assertEqual(victory["Condition_Condition2_Type"], "TriggerCompleted")
                self.assertEqual(victory["Condition_Condition2_Triggers"], arrival_name)
                self.assertEqual(arrival["Condition_Condition1_Taskforce"], "Taskforce1")
                self.assertEqual(arrival["Condition_Condition1_UnitType"], "Vessel")
                self.assertEqual(arrival["Condition_Condition1_MinimumUnits"], "1")
                self.assertNotIn("Condition_Condition1_Units", arrival)
                self.assertEqual(arrival["ConditionsCompleted"], "<Condition1>")
                loss_trigger = next(
                    trigger for name, trigger in sections.items()
                    if re.fullmatch(r"Trigger\d+", name)
                    and trigger.get("Condition_Condition1_Type") == "UnitDestroyed"
                    and trigger.get("Condition_Condition1_Units", "").startswith("NeutralVessel")
                )
                self.assertNotIn("Action_Victory", loss_trigger)
                self.assertNotIn("Action_EndMission", loss_trigger)
                kill_trigger = sections[victory["Condition_Condition1_Triggers"]]
                targets = kill_trigger["Condition_Condition1_Units"].split(",")
                self.assertEqual(int(kill_trigger["Condition_Condition1_MinimumUnits"]), len(targets))
                self.assertIn("Trigger2", arrival.get("Action_ReactivateTriggers", "").split(","))
                self.assertIn("Trigger2", kill_trigger.get("Action_ReactivateTriggers", "").split(","))
                destination = campaign.nm_positions(arrival["Condition_Condition1_PositionNM"])[0]
                waypoints = campaign.nm_positions(sections["Taskforce1Vessel1"]["Waypoints"])
                self.assertLessEqual(
                    math.dist(waypoints[-1], destination),
                    float(arrival["Condition_Condition1_AreaRadiusNM"]),
                )
                self.assertFalse(report.errors)
        self.assertEqual(escort_count, 6)

    def test_submarine_band_is_distinct_from_surface_clearance(self):
        sections = {
            "Environment": {"MapCenterLatitude": "0", "MapCenterLongitude": "0"},
            "Zone_Deployment": {"GeoPoint": "0,0", "WidthNm": "20", "HeightNm": "20"},
            "Taskforce2Submarine1": {"RelativePositionInNM": "60,shallow,0"},
            "Taskforce2Vessel1": {"RelativePositionInNM": "111,0,0"},
        }
        report = campaign.Report()
        campaign.check_deployment_clearance(Path("mission.ini"), sections, {}, ROOT, report)
        self.assertFalse(report.errors)
        sections["Taskforce2Submarine1"]["RelativePositionInNM"] = "111,shallow,0"
        sections["Taskforce2Vessel1"]["RelativePositionInNM"] = "60,0,0"
        report = campaign.Report()
        campaign.check_deployment_clearance(Path("mission.ini"), sections, {}, ROOT, report)
        self.assertTrue(any("submarine" in error for error in report.errors))
        self.assertTrue(any("Taskforce2Vessel1" in error for error in report.errors))

    def test_submarine_route_checks_intermediate_water(self):
        sections = {
            "Environment": {"MapCenterLatitude": "0", "MapCenterLongitude": "0"},
            "Taskforce2Submarine1": {
                "RelativePositionInNM": "0,shallow,0",
                "Waypoints": "60,shallow,0",
            },
        }
        report = campaign.Report()
        with patch.object(campaign, "lowres_elevation",
                          side_effect=lambda terrain, lat, lon: 5 if 0.45 < lon < 0.55 else -30):
            campaign.check_surface_terrain(Path("mission.ini"), sections, b"", report)
        self.assertTrue(any("submarine route" in error for error in report.errors))

    def test_late_missions_retain_defensive_ecm(self):
        assets = [
            {"SensorSystem19": {"Type": "ECM", "SystemName": "Start_ECM"}},
            {"Start_ECM": {"Kind": "ECM", "Type": "Defensive"}},
        ]
        sections = {"Taskforce2Vessel1": {"Type": "wp_em_sovremenny", "Nation": "Soviet"}}
        report = campaign.Report()
        with patch.object(campaign, "read_asset_sections", side_effect=assets):
            campaign.check_late_defensive_ecm(9, Path("mission.ini"), sections, ROOT, report)
        self.assertFalse(report.errors)
        sections["Taskforce2Vessel1"]["Disabled"] = "True"
        report = campaign.Report()
        campaign.check_late_defensive_ecm(9, Path("mission.ini"), sections, ROOT, report)
        self.assertTrue(any("no active Soviet ECM" in error for error in report.errors))

    def test_awacs_standoff_and_air_wave_diversity_regression(self):
        for path in sorted(MISSIONS.glob("*.ini")):
            sections = campaign.parse_ini(path, campaign.Report())
            with self.subTest(mission=path.name):
                report = campaign.Report()
                campaign.check_air_operations(path, sections, None, report)
                self.assertFalse(report.errors, report.errors)
                modified = deepcopy(sections)
                awacs = next(unit for name, unit in modified.items()
                             if re.fullmatch(r"Taskforce2Aircraft\d+", name)
                             and unit.get("Type") == "plaaf_kj100a")
                anchor = modified["Taskforce1Vessel1"]["RelativePositionInNM"].split(",")
                awacs["RelativePositionInNM"] = f"{anchor[0]},28000,{anchor[2]}"
                report = campaign.Report()
                campaign.check_air_operations(path, modified, None, report)
                self.assertTrue(any("AWACS patrol violates" in error for error in report.errors))
                modified = deepcopy(sections)
                for name, unit in modified.items():
                    if re.fullmatch(r"Taskforce2Aircraft\d+", name) and unit.get("Disabled") == "True":
                        unit["RelativePositionInNM"] = "0,5000,100"
                        unit["Waypoints"] = "0,5000,0"
                report = campaign.Report()
                campaign.check_air_operations(path, modified, None, report)
                self.assertTrue(any("three separated bearings and altitudes" in error for error in report.errors))

    def test_recon_and_staged_air_waves_are_wired_in_each_mission(self):
        expected_loadouts = {
            1: Counter({("pla_j-7c", "Strike"): 2, ("pla_j-7c", "AirToAir"): 2, ("plaaf_kj100a", "Recon"): 1}),
            2: Counter({("pla_j-7c", "Strike"): 2, ("pla_j-7c", "AirToAir"): 4, ("plaaf_kj100a", "Recon"): 1}),
            3: Counter({("pla_j-7c", "Strike"): 2, ("pla_j-7c", "AirToAir"): 2, ("pla_h-6d", "AntiShip"): 2, ("plaaf_kj100a", "Recon"): 1}),
            4: Counter({("pla_j-7c", "Strike"): 2, ("pla_j-7c", "AirToAir"): 4, ("pla_h-6d", "AntiShip"): 2, ("plaaf_kj100a", "Recon"): 1}),
            5: Counter({("pla_j-7c", "Strike"): 2, ("pla_j-7c", "AirToAir"): 2, ("plaaf_kj100a", "Recon"): 1}),
            6: Counter({("pla_j-7c", "Strike"): 2, ("pla_j-7c", "AirToAir"): 2, ("pla_h-6d", "AntiShip"): 2, ("plaaf_kj100a", "Recon"): 1}),
            7: Counter({("pla_j-7c", "Strike"): 2, ("pla_j-7c", "AirToAir"): 4, ("pla_h-6d", "AntiShip"): 2, ("plaaf_kj100a", "Recon"): 1}),
            8: Counter({("pla_j-7c", "Strike"): 2, ("pla_j-7c", "AirToAir"): 2, ("pla_h-6d", "AntiShip"): 2, ("plaaf_j-10a", "AirToAir"): 2, ("plaaf_kj100a", "Recon"): 1}),
            9: Counter({("pla_j-7c", "Strike"): 2, ("pla_j-7c", "AirToAir"): 4, ("pla_h-6d", "AntiShip"): 2, ("plaaf_j-10a", "AirToAir"): 2, ("plaaf_kj100a", "Recon"): 1}),
            10: Counter({("pla_j-7c", "Strike"): 2, ("pla_j-7c", "AirToAir"): 6, ("pla_h-6d", "AntiShip"): 4, ("plaaf_j-10a", "AirToAirIntercept"): 2, ("plaaf_j-10a", "Strike"): 2, ("plaaf_kj100a", "Recon"): 1}),
        }
        for path in sorted(MISSIONS.glob("*.ini")):
            sections = campaign.parse_ini(path, campaign.Report())
            mission_number = int(path.name[:2])
            aircraft = {
                name: unit for name, unit in sections.items()
                if re.fullmatch(r"Taskforce2Aircraft\d+", name)
            }
            with self.subTest(mission=path.name):
                actual_loadouts = Counter(
                    (unit.get("Type"), unit.get("LoadoutVariant"))
                    for unit in aircraft.values()
                )
                self.assertEqual(actual_loadouts, expected_loadouts[mission_number])
                self.assertEqual(
                    int(sections["Mission"]["NumberOfTaskforce2Aircraft"]),
                    sum(expected_loadouts[mission_number].values()),
                )
                recon = [unit for unit in aircraft.values() if unit.get("Type") == "plaaf_kj100a"]
                self.assertEqual(len(recon), 1)
                self.assertEqual(recon[0].get("RadarsActive"), "True")
                staged = {name for name, unit in aircraft.items() if unit.get("Disabled") == "True"}
                activated = [
                    unit.strip()
                    for name, trigger in sections.items()
                    if re.fullmatch(r"Trigger\d+", name)
                    and trigger.get("Condition_Condition1_Type") == "Time"
                    and trigger.get("Action_SetEnabledStatus") == "True"
                    for unit in trigger.get("Action_Units", "").split(",")
                ]
                self.assertEqual(set(activated), staged)
                self.assertEqual(len(activated), len(staged))
                self.assertGreaterEqual(len(staged), 4)

    def test_deployment_geometry_and_disabled_restrictions(self):
        sections = {
            "Environment": {"MapCenterLatitude": "0", "MapCenterLongitude": "0"},
            "Zones": {"Zone1": "Zone_Deployment"},
            "Zone_Deployment": {
                "Type": "Deployment", "Shape": "Rectangle", "GeoPoint": "0,0",
                "WidthNm": "32", "HeightNm": "32", "AllowedUnitTypes": "Vessel",
            },
            "Taskforce1Vessel1": {"RelativePositionInNM": "0,0,0"},
        }
        values = {
            "TaskForceModeDeploymentZoneRestrictions": "False",
        }
        report = campaign.Report()
        campaign.check_deployment_assignment(Path("mission.ini"), sections, values, report)
        self.assertFalse(report.errors)
        sections["Zone_Deployment"]["WidthNm"] = "16"
        report = campaign.Report()
        campaign.check_deployment_assignment(Path("mission.ini"), sections, values, report)
        self.assertTrue(any("at least 32 NM" in error for error in report.errors))
        sections["Zone_Deployment"]["WidthNm"] = "32"
        sections["Taskforce1Vessel1"]["RelativePositionInNM"] = "20,0,0"
        values["TaskForceModeDeploymentZoneRestrictions"] = "True"
        campaign.check_deployment_assignment(Path("mission.ini"), sections, values, report)
        self.assertTrue(any("outside its deployment zone" in error for error in report.errors))
        self.assertTrue(any("restrictions must remain disabled" in error for error in report.errors))

    def test_all_campaign_missions_disable_deployment_restrictions(self):
        path = ROOT / "campaigns" / "pacific-shield" / "campaign.ini"
        report = campaign.Report()
        sections = campaign.parse_ini(path, report)
        for index in range(1, 11):
            with self.subTest(mission=index):
                values = sections[f"Mission{index}"]
                self.assertEqual(values.get("TaskForceModeDeploymentZoneRestrictions"), "False")
        self.assertFalse(report.errors)


if __name__ == "__main__":
    unittest.main()
