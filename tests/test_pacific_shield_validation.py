import math
import re
import tempfile
import unittest
from collections import Counter
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch

import validate_pacific_shield as campaign


ROOT = Path(__file__).resolve().parents[1]
MISSIONS = ROOT / "campaigns" / "pacific-shield" / "missions"
ESCORT_KJ_BASELINE = {
    1: (
        ("217,0,203", "30", "218,0,203|217,0,204|216,0,203|217,0,202|218,0,203|Loop"),
        ("205.11,28000,205.33", "120", "225.89,28000,193.33|229.89,28000,200.26|209.11,28000,212.26|205.11,28000,205.33|Loop"),
    ),
    2: (
        ("104,0,199", "15", "105,0,199|104,0,200|103,0,199|104,0,198|105,0,199|Loop"),
        ("91.00,28000,198.51", "105", "114.18,28000,192.30|116.25,28000,200.02|93.07,28000,206.24|91.00,28000,198.51|Loop"),
    ),
    3: (
        ("233,0,118", "45", "234,0,118|233,0,119|232,0,118|233,0,117|234,0,118|Loop"),
        ("221.42,28000,123.40", "135", "238.40,28000,106.42|244.05,28000,112.08|227.08,28000,129.05|221.42,28000,123.40|Loop"),
    ),
    4: (
        ("256,0,92", "50", "257,0,92|256,0,93|255,0,92|256,0,91|257,0,92|Loop"),
        ("245.53,28000,99.10", "140", "260.95,28000,80.71|267.08,28000,85.86|251.65,28000,104.24|245.53,28000,99.10|Loop"),
    ),
    5: (
        ("-63,0,228", "330", "-62,0,228|-63,0,229|-64,0,228|-63,0,227|-62,0,228|Loop"),
        ("-70.89,28000,218.33", "60", "-50.11,28000,230.33|-54.11,28000,237.26|-74.89,28000,225.26|-70.89,28000,218.33|Loop"),
    ),
    6: (
        ("-216,0,33", "290", "-215,0,33|-216,0,34|-217,0,33|-216,0,32|-215,0,33|Loop"),
        ("-216.35,28000,20.09", "20", "-208.14,28000,42.64|-215.66,28000,45.38|-223.87,28000,22.83|-216.35,28000,20.09|Loop"),
    ),
    7: (
        ("77,0,-250", "185", "78,0,-250|77,0,-249|76,0,-250|77,0,-251|78,0,-250|Loop"),
        ("88.91,28000,-246.86", "275", "65.00,28000,-244.77|64.30,28000,-252.74|88.21,28000,-254.83|88.91,28000,-246.86|Loop"),
    ),
    8: (
        ("-22,0,244", "345", "-21,0,244|-22,0,245|-23,0,244|-22,0,243|-21,0,244|Loop"),
        ("-32.08,28000,237.30", "75", "-8.90,28000,243.51|-10.97,28000,251.24|-34.15,28000,245.02|-32.08,28000,237.30|Loop"),
    ),
    9: (
        ("-103,0,-138", "240", "-102,0,-138|-103,0,-137|-104,0,-138|-103,0,-139|-102,0,-138|Loop"),
        ("-93.33,28000,-145.89", "330", "-105.33,28000,-125.11|-112.26,28000,-129.11|-100.26,28000,-149.89|-93.33,28000,-145.89|Loop"),
    ),
    10: (
        ("118,0,191", "20", "119,0,191|118,0,192|117,0,191|118,0,190|119,0,191|Loop"),
        ("105.09,28000,191.35", "110", "127.64,28000,183.14|130.38,28000,190.66|107.83,28000,198.87|105.09,28000,191.35|Loop"),
    ),
}


class CampaignValidationTests(unittest.TestCase):
    def test_inventory_ignores_rows_outside_load_order(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "inventory.csv"
            path.write_text(
                "unit_id,reference,variant_provider,load_order_status\n"
                "ship,Variant1,original,base_game\n"
                "ship,Variant1,enabled_pack,enabled\n"
                "ship,Variant1,inactive_pack,installed_not_in_load_order\n"
                "ship,Variant1,missing_status,\n",
                encoding="utf-8",
            )
            report = campaign.Report()
            inventory = campaign.parse_inventory(path, report)

        self.assertEqual(
            [row["variant_provider"] for row in inventory[("ship", "Variant1")]],
            ["original", "enabled_pack"],
        )
        self.assertTrue(any("installed_not_in_load_order" in warning for warning in report.warnings))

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
        sections["Taskforce2Vessel1"]["RelativePositionInNM"] = "40,0,0"
        report = campaign.Report()
        campaign.check_deployment_clearance(Path("mission.ini"), sections, {}, ROOT, report)
        self.assertTrue(any("submarine" in error for error in report.errors))
        self.assertTrue(any("surface ship" in error for error in report.errors))

    def test_surface_deployment_bands_use_actual_mission_positions(self):
        for path in sorted(MISSIONS.glob("*.ini")):
            sections = campaign.parse_ini(path, campaign.Report())
            with self.subTest(mission=path.name):
                report = campaign.Report()
                campaign.check_surface_deployment_bands(path, sections, report)
                self.assertFalse(report.errors, report.errors)

                modified = deepcopy(sections)
                map_lat = float(modified["Environment"]["MapCenterLatitude"])
                map_lon = float(modified["Environment"]["MapCenterLongitude"])
                zone = modified["Zone_Deployment"]
                zone_lat, zone_lon = map(float, zone["GeoPoint"].split(",")[:2])
                longitude_scale = 60 * math.cos(math.radians(map_lat))
                east = (zone_lon - map_lon) * longitude_scale
                north = (zone_lat - map_lat) * 60
                forward = campaign.SURFACE_DEPLOYMENT_GROUPS[int(path.name[:2])]["forward"][0]
                modified[forward]["RelativePositionInNM"] = f"{east},0,{north}"
                report = campaign.Report()
                campaign.check_surface_deployment_bands(path, modified, report)
                self.assertTrue(any("forward group clearance" in error for error in report.errors))

    def test_awacs_and_type_052b_escort_positions_and_routes_are_preserved(self):
        for path in sorted(MISSIONS.glob("*.ini")):
            mission = int(path.name[:2])
            sections = campaign.parse_ini(path, campaign.Report())
            escort = next(
                values for name, values in sections.items()
                if re.fullmatch(r"Taskforce2Vessel\d+", name)
                and values.get("Type") == campaign.AWACS_ESCORT_TYPE_ID
            )
            awacs = next(
                values for name, values in sections.items()
                if re.fullmatch(r"Taskforce2Aircraft\d+", name)
                and values.get("Type") == "plaaf_kj100a"
            )
            with self.subTest(mission=mission):
                self.assertEqual(
                    tuple(escort.get(key, "") for key in
                          ("RelativePositionInNM", "Heading", "Waypoints")),
                    ESCORT_KJ_BASELINE[mission][0],
                )
                self.assertEqual(
                    tuple(awacs.get(key, "") for key in
                          ("RelativePositionInNM", "Heading", "Waypoints")),
                    ESCORT_KJ_BASELINE[mission][1],
                )

    def test_contact_ellipse_covers_combat_ships_and_separate_escort(self):
        for path in sorted(MISSIONS.glob("*.ini")):
            sections = campaign.parse_ini(path, campaign.Report())
            with self.subTest(mission=path.name):
                report = campaign.Report()
                campaign.check_estimated_map_symbols(path, sections, report)
                self.assertFalse(report.errors, report.errors)
                modified = deepcopy(sections)
                modified["MapSymbol_AWACSEscortArea"]["GeoPoint"] = "0,0"
                report = campaign.Report()
                campaign.check_estimated_map_symbols(path, modified, report)
                self.assertTrue(any("separate escort estimate" in error for error in report.errors))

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

    def test_surface_route_requires_safe_start_and_intermediate_depth(self):
        sections = {
            "Environment": {"MapCenterLatitude": "0", "MapCenterLongitude": "0"},
            "Taskforce2Vessel1": {
                "RelativePositionInNM": "0,0,0",
                "Waypoints": "1,0,0",
                "Telegraph": "2",
            },
        }
        report = campaign.Report()
        with patch.object(
            campaign,
            "lowres_elevation",
            side_effect=lambda terrain, lat, lon: 0 if 0.003 < lon < 0.014 else -100,
        ):
            campaign.check_surface_terrain(Path("mission.ini"), sections, b"", report)
        self.assertTrue(any("route leg" in error and "water clearance" in error
                            for error in report.errors))

    def test_hostile_surface_ship_must_have_a_route_and_positive_telegraph(self):
        sections = {
            "Environment": {"MapCenterLatitude": "0", "MapCenterLongitude": "0"},
            "Taskforce2Vessel1": {
                "RelativePositionInNM": "0,0,0",
                "Waypoints": "",
                "Telegraph": "0",
            },
        }
        report = campaign.Report()
        with patch.object(campaign, "lowres_elevation", return_value=-100):
            campaign.check_surface_terrain(Path("mission.ini"), sections, b"", report)
        self.assertTrue(any("hostile ship must have a movement route" in error
                            for error in report.errors))
        self.assertTrue(any("hostile ship must have a positive Telegraph" in error
                            for error in report.errors))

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

    def test_submarine_deployment_zone_is_map_wide_and_separate(self):
        for path in sorted(MISSIONS.glob("*.ini")):
            sections = campaign.parse_ini(path, campaign.Report())
            with self.subTest(mission=path.name):
                report = campaign.Report()
                campaign.check_submarine_deployment_zone(path, sections, report)
                self.assertFalse(report.errors, report.errors)
                self.assertEqual(sections["Zone_Deployment"]["AllowedUnitTypes"], "Vessel")
                self.assertEqual(
                    sections["Zone_SubmarineDeployment"]["AllowedUnitTypes"], "Submarine"
                )

    def test_submarine_deployment_zone_rejects_small_or_shared_zone(self):
        sections = {
            "Environment": {"MapCenterLatitude": "0", "MapCenterLongitude": "0"},
            "Zones": {"Zone1": "Zone_Deployment", "Zone2": "Zone_SubmarineDeployment"},
            "Zone_Deployment": {"AllowedUnitTypes": "Vessel"},
            "Zone_SubmarineDeployment": {
                "Type": "Deployment", "Shape": "Rectangle", "GeoPoint": "0,0",
                "WidthNm": "1000", "HeightNm": "1000", "AllowedUnitTypes": "Submarine",
            },
        }
        report = campaign.Report()
        campaign.check_submarine_deployment_zone(Path("mission.ini"), sections, report)
        self.assertFalse(report.errors)

        sections["Zone_SubmarineDeployment"]["WidthNm"] = "32"
        sections["Zone_SubmarineDeployment"]["AllowedUnitTypes"] = "Vessel,Submarine"
        report = campaign.Report()
        campaign.check_submarine_deployment_zone(Path("mission.ini"), sections, report)
        self.assertTrue(any("at least 1000 NM" in error for error in report.errors))
        self.assertTrue(any("must allow submarines only" in error for error in report.errors))


if __name__ == "__main__":
    unittest.main()
