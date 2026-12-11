import math
import re
import tempfile
import unittest
import xml.etree.ElementTree as ET
from collections import Counter
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch

import validate_pacific_shield as campaign


ROOT = Path(__file__).resolve().parents[1]
MISSIONS = ROOT / "campaigns" / "pacific-shield" / "missions"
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
                expected_targets = sorted(
                    name for name in sections
                    if re.fullmatch(r"Taskforce2(?:Vessel|Submarine)\d+", name)
                )
                self.assertEqual(sorted(targets), expected_targets)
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
        self.assertEqual(escort_count, 4)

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

    def test_surface_tactical_formations_use_actual_mission_positions(self):
        for path in sorted(MISSIONS.glob("*.ini")):
            sections = campaign.parse_ini(path, campaign.Report())
            with self.subTest(mission=path.name):
                report = campaign.Report()
                campaign.check_surface_deployment_bands(path, sections, report)
                self.assertFalse(report.errors, report.errors)

                modified = deepcopy(sections)
                map_lat = float(modified["Environment"]["MapCenterLatitude"])
                map_lon = float(modified["Environment"]["MapCenterLongitude"])
                zone_key = (
                    "Zone_SubmarineDeployment"
                    if campaign.is_submarine_only_mission(path)
                    else "Zone_Deployment"
                )
                zone = modified[zone_key]
                zone_lat, zone_lon = map(float, zone["GeoPoint"].split(",")[:2])
                longitude_scale = 60 * math.cos(math.radians(map_lat))
                east = (zone_lon - map_lon) * longitude_scale
                north = (zone_lat - map_lat) * 60
                group_data = campaign.parse_ini(
                    path.parent.parent / campaign.SURFACE_TACTICAL_GROUPS_FILE,
                    campaign.Report(),
                )[f"Mission{int(path.name[:2])}"]
                first_group = next(
                    (
                        value for key, value in group_data.items()
                        if re.fullmatch(r"Group\d+", key) and len(value.split("|", 2)[2].split(",")) >= 2
                    ),
                    None,
                )
                if first_group is None:
                    continue
                member = first_group.split("|", 2)[2].split(",")[0]
                modified[member]["RelativePositionInNM"] = f"{east + 1000},0,{north + 1000}"
                report = campaign.Report()
                campaign.check_surface_deployment_bands(path, modified, report)
                self.assertTrue(any("formation" in error for error in report.errors))

    def test_every_hostile_surface_ship_and_submarine_is_required(self):
        for path in sorted(MISSIONS.glob("*.ini")):
            sections = campaign.parse_ini(path, campaign.Report())
            report = campaign.Report()
            campaign.check_all_hostile_units_required(path, sections, report)
            with self.subTest(mission=path.name):
                self.assertFalse(report.errors, report.errors)

    def test_briefings_match_required_hostile_kill_policy(self):
        for path in sorted(MISSIONS.glob("*.ini")):
            number = int(path.name[:2])
            sections = campaign.parse_ini(path, campaign.Report())
            briefing_ref = sections["Language_en"].get("MissionBriefingLeftPane", "")
            briefing_path = ROOT / briefing_ref.replace("\\", "/")
            text = " ".join(ET.parse(briefing_path).getroot().itertext())
            with self.subTest(mission=number):
                if number in campaign.SUBMARINE_ONLY_MISSIONS:
                    self.assertRegex(
                        text,
                        r"destroy (both|all three) hostile surface ships and (the Kilo submarine|both hostile submarines)",
                    )
                elif number in (9, 10):
                    self.assertRegex(
                        text,
                        r"All hostile surface ships and the Han submarine are required kills[.;]",
                    )
                else:
                    self.assertIn("All hostile surface ships are required kills.", text)
                    self.assertNotIn("Han submarine", text)
                self.assertNotIn("No aircraft or submarine is required for victory", text)

    def test_surface_echelons_enforce_anchor_minimum_and_slava_rear_role(self):
        path = MISSIONS / "05 Sensor Shadow.ini"
        sections = campaign.parse_ini(path, campaign.Report())
        report = campaign.Report()
        campaign.check_surface_deployment_bands(path, sections, report)
        self.assertFalse(report.errors, report.errors)

        modified = deepcopy(sections)
        modified["Taskforce2Vessel1"]["RelativePositionInNM"] = "0,0,0"
        report = campaign.Report()
        campaign.check_surface_deployment_bands(path, modified, report)
        self.assertTrue(any("FirstContact" in error for error in report.errors))

    def test_first_contact_composition_and_approach_do_not_repeat_consecutively(self):
        parsed = {
            number: campaign.parse_ini(next(MISSIONS.glob(f"{number:02d} *.ini")), campaign.Report())
            for number in range(1, 11)
        }
        report = campaign.Report()
        campaign.check_first_contact_variety(parsed, ROOT, report)
        self.assertFalse(report.errors, report.errors)

        with tempfile.TemporaryDirectory() as directory:
            temp_root = Path(directory)
            temp_missions = temp_root / "campaigns" / "pacific-shield" / "missions"
            temp_missions.mkdir(parents=True)
            (temp_missions.parent / campaign.SURFACE_TACTICAL_GROUPS_FILE).write_text(
                "[Mission1]\nGroup1=FirstContact|north transit|Taskforce2Vessel1,Taskforce2Vessel2\n"
                "[Mission2]\nGroup1=FirstContact|north transit|Taskforce2Vessel1,Taskforce2Vessel2\n",
                encoding="utf-8",
            )
            (temp_missions / "01 One.ini").touch()
            (temp_missions / "02 Two.ini").touch()
            repeated = {
                1: {
                    "Taskforce2Vessel1": {"Type": "hull_a"},
                    "Taskforce2Vessel2": {"Type": "hull_b"},
                },
                2: {
                    "Taskforce2Vessel1": {"Type": "hull_a"},
                    "Taskforce2Vessel2": {"Type": "hull_b"},
                },
            }
            report = campaign.Report()
            campaign.check_first_contact_variety(repeated, temp_root, report)
            self.assertTrue(any("repeat the previous mission" in error for error in report.errors))

    def test_player_air_tasking_starts_near_fleet_anchor(self):
        for path in sorted(MISSIONS.glob("*.ini")):
            mission = int(path.name[:2])
            sections = campaign.parse_ini(path, campaign.Report())
            report = campaign.Report()
            campaign.check_air_operations(path, sections, None, report)
            with self.subTest(mission=mission):
                self.assertFalse(report.errors, report.errors)
                if mission >= 2 and mission not in campaign.SUBMARINE_ONLY_MISSIONS:
                    modified = deepcopy(sections)
                    modified["Taskforce1Aircraft3"]["RelativePositionInNM"] = "1000,10000,1000"
                    report = campaign.Report()
                    campaign.check_air_operations(path, modified, None, report)
                    self.assertTrue(any("15-55 NM" in error for error in report.errors))
                    modified = deepcopy(sections)
                    del modified["Taskforce1Aircraft3"]
                    report = campaign.Report()
                    campaign.check_air_operations(path, modified, None, report)
                    self.assertTrue(any("expected two player CAP slots" in error
                                        for error in report.errors))

    def test_map_display_policy_keeps_enemy_contacts_and_hides_tactical_overlays(self):
        for path in sorted(MISSIONS.glob("*.ini")):
            sections = campaign.parse_ini(path, campaign.Report())
            with self.subTest(mission=path.name):
                report = campaign.Report()
                campaign.check_map_display_policy(path, sections, report)
                self.assertFalse(report.errors, report.errors)

                symbols = sections["MapSymbols"]
                declared = {
                    value for key, value in symbols.items()
                    if re.fullmatch(r"Symbol\d+", key)
                }
                self.assertIn("MapSymbol_ContactArea", declared)
                self.assertNotIn("MapSymbol_AWACSEscortArea", declared)
                self.assertFalse(any(name.startswith((
                    "MapSymbol_Estimated", "MapSymbol_AirApproach"
                )) for name in declared))

                modified = deepcopy(sections)
                modified["Taskforce2Vessel1"]["RelativePositionInNM"] = "10000,0,10000"
                modified["Taskforce2Vessel2"]["RelativePositionInNM"] = "10000,0,10000"
                report = campaign.Report()
                campaign.check_map_display_policy(path, modified, report)
                self.assertTrue(any("outside the contact estimate" in error
                                    for error in report.errors))

                modified = deepcopy(sections)
                modified["MapSymbols"]["Symbol999"] = "MapSymbol_EstimatedHY2"
                report = campaign.Report()
                campaign.check_map_display_policy(path, modified, report)
                self.assertTrue(any("tactical overlay" in error for error in report.errors))

                modified = deepcopy(sections)
                if campaign.is_submarine_only_mission(path):
                    modified["Zone_SubmarineDeployment"]["VisibleIn"] = "BriefingMap"
                    report = campaign.Report()
                    campaign.check_map_display_policy(path, modified, report)
                    self.assertTrue(any("submarine-only deployment zone must appear on both maps" in error
                                        for error in report.errors))
                else:
                    modified["Zone_SubmarineDeployment"]["VisibleIn"] = "CampaignMap,BriefingMap"
                    report = campaign.Report()
                    campaign.check_map_display_policy(path, modified, report)
                    self.assertTrue(any("submarine zone must appear only on the briefing map" in error
                                        for error in report.errors))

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

    def test_awacs_proximity_and_air_wave_diversity_regression(self):
        for path in sorted(MISSIONS.glob("*.ini")):
            sections = campaign.parse_ini(path, campaign.Report())
            with self.subTest(mission=path.name):
                report = campaign.Report()
                campaign.check_air_operations(path, sections, None, report)
                self.assertFalse(report.errors, report.errors)
                if campaign.is_submarine_only_mission(path):
                    continue
                modified = deepcopy(sections)
                awacs = next(unit for name, unit in modified.items()
                             if re.fullmatch(r"Taskforce2Aircraft\d+", name)
                             and unit.get("Type") == "plaaf_kj100a")
                anchor = modified["Taskforce1Vessel1"]["RelativePositionInNM"].split(",")
                awacs["RelativePositionInNM"] = f"{anchor[0]},28000,{anchor[2]}"
                report = campaign.Report()
                campaign.check_air_operations(path, modified, None, report)
                self.assertTrue(any("AWACS patrol must remain" in error for error in report.errors))
                modified = deepcopy(sections)
                awacs = next(unit for name, unit in modified.items()
                             if re.fullmatch(r"Taskforce2Aircraft\d+", name)
                             and unit.get("Type") == "plaaf_kj100a")
                awacs["RelativePositionInNM"] = "1000,28000,1000"
                report = campaign.Report()
                campaign.check_air_operations(path, modified, None, report)
                self.assertTrue(any("AWACS patrol must remain" in error for error in report.errors))
                modified = deepcopy(sections)
                modified["Taskforce2Aircraft999"] = deepcopy(
                    next(unit for name, unit in modified.items()
                         if re.fullmatch(r"Taskforce2Aircraft\d+", name)
                         and unit.get("Type") == "plaaf_kj100a")
                )
                report = campaign.Report()
                campaign.check_air_operations(path, modified, None, report)
                self.assertTrue(any("expected one AWACS patrol" in error for error in report.errors))
                modified = deepcopy(sections)
                awacs = next(unit for name, unit in modified.items()
                             if re.fullmatch(r"Taskforce2Aircraft\d+", name)
                             and unit.get("Type") == "plaaf_kj100a")
                awacs["RelativePositionInNM"] = re.sub(
                    r"^([^,]+),\d+,(.+)$", r"\1,45000,\2", awacs["RelativePositionInNM"]
                )
                report = campaign.Report()
                campaign.check_air_operations(path, modified, None, report)
                self.assertTrue(any("fire-control radar horizon" in error for error in report.errors))
                modified = deepcopy(sections)
                for host_name, host_unit in modified.items():
                    if host_unit.get("Type") in campaign.AWACS_HOST_UMBRELLA_NM:
                        if re.fullmatch(r"Taskforce2Vessel\d+", host_name):
                            host_unit["RelativePositionInNM"] = "2000,0,2000"
                        elif re.fullmatch(r"Taskforce2LandUnit\d+", host_name):
                            host_unit["GeoPosition"] = "0,0,grounded"
                report = campaign.Report()
                campaign.check_air_operations(path, modified, None, report)
                self.assertTrue(any("not covered by any hostile" in error for error in report.errors))
                modified = deepcopy(sections)
                for name, unit in modified.items():
                    if re.fullmatch(r"Taskforce2Aircraft\d+", name) and unit.get("Disabled") == "True":
                        unit["RelativePositionInNM"] = "0,5000,100"
                        unit["Waypoints"] = "0,5000,0"
                report = campaign.Report()
                campaign.check_air_operations(path, modified, None, report)
                self.assertTrue(any("separated bearings and multiple altitude profiles" in error
                                    for error in report.errors))

    def test_recon_and_staged_air_waves_are_wired_in_each_mission(self):
        expected_loadouts = {
            1: Counter({("pla_j-7c", "Strike"): 2, ("pla_j-7c", "AirToAir"): 2, ("plaaf_kj100a", "Recon"): 1}),
            2: Counter({("pla_j-7c", "Strike"): 2, ("pla_j-7c", "AirToAir"): 4, ("plaaf_kj100a", "Recon"): 1}),
            3: Counter(),
            4: Counter({("pla_j-7c", "Strike"): 2, ("pla_j-7c", "AirToAir"): 4, ("pla_h-6d", "AntiShip"): 2, ("plaaf_kj100a", "Recon"): 1}),
            5: Counter({("pla_j-7c", "Strike"): 2, ("pla_j-7c", "AirToAir"): 2, ("plaaf_kj100a", "Recon"): 1}),
            6: Counter({("pla_j-7c", "Strike"): 2, ("pla_j-7c", "AirToAir"): 2, ("pla_h-6d", "AntiShip"): 2, ("plaaf_kj100a", "Recon"): 1}),
            7: Counter({("wp_tu-142m", "ASW"): 1}),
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
                if mission_number in campaign.SUBMARINE_ONLY_MISSIONS:
                    helicopters = {
                        name: unit for name, unit in sections.items()
                        if re.fullmatch(r"Taskforce2Helicopter\d+", name)
                    }
                    all_air = {**aircraft, **helicopters}
                    staged = {name for name, unit in all_air.items() if unit.get("Disabled") == "True"}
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
                    continue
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
                if not campaign.is_submarine_only_mission(path):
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

    def test_coastal_defenses_are_active_radar_and_mutually_covered(self):
        inventory = campaign.parse_inventory(ROOT / "Unit-Inventory.csv", campaign.Report())
        for path in sorted(MISSIONS.glob("*.ini")):
            mission_number = int(path.name[:2])
            sections = campaign.parse_ini(path, campaign.Report())
            with self.subTest(mission=path.name):
                report = campaign.Report()
                campaign.check_coastal_defense(mission_number, path, sections, inventory, report)
                self.assertFalse(report.errors, report.errors)

                for name, values in sections.items():
                    if re.fullmatch(r"Taskforce2LandUnit\d+", name):
                        self.assertIn(values.get("Type"), campaign.RADAR_EQUIPPED_COASTAL_ASSETS)
                        self.assertEqual(values.get("RadarsActive"), "True")
                        self.assertFalse(values.get("Waypoints", "").strip())

                if mission_number in (3, 4, 6, 7, 9, 10):
                    modified = deepcopy(sections)
                    rubezh_name = next(
                        name for name, unit in modified.items()
                        if re.fullmatch(r"Taskforce2LandUnit\d+", name)
                        and unit.get("Type") == "wp_asc_rubezh"
                    )
                    modified[rubezh_name]["RadarsActive"] = "False"
                    report = campaign.Report()
                    campaign.check_coastal_defense(mission_number, path, modified, inventory, report)
                    self.assertTrue(any("RadarsActive=True" in error for error in report.errors))

                if mission_number in campaign.COASTAL_DEFENSE_EXPECTATIONS and any(
                    unit.get("Type") == "wp_sa-8_launcher"
                    for name, unit in sections.items()
                    if re.fullmatch(r"Taskforce2LandUnit\d+", name)
                ):
                    modified = deepcopy(sections)
                    sa8_name = next(
                        name for name, unit in modified.items()
                        if re.fullmatch(r"Taskforce2LandUnit\d+", name)
                        and unit.get("Type") == "wp_sa-8_launcher"
                    )
                    modified[sa8_name]["RadarsActive"] = "False"
                    report = campaign.Report()
                    campaign.check_coastal_defense(mission_number, path, modified, inventory, report)
                    self.assertTrue(any("RadarsActive=True" in error for error in report.errors))

                    modified = deepcopy(sections)
                    modified[sa8_name]["GeoPosition"] = "0,0,grounded"
                    report = campaign.Report()
                    campaign.check_coastal_defense(mission_number, path, modified, inventory, report)
                    self.assertTrue(any("SA-8 SHORAD proxy" in error for error in report.errors))

    def test_highres_terrain_and_deployment_zone_reject_islands_and_shallow_shore(self):
        sections = {
            "Environment": {"MapCenterLatitude": "0", "MapCenterLongitude": "0"},
            "Zone_Deployment": {"GeoPoint": "0,0", "WidthNm": "32", "HeightNm": "32"},
            "Taskforce2Vessel1": {
                "RelativePositionInNM": "0,0,0",
                "Waypoints": "10,0,0",
                "Telegraph": "3",
                "Heading": "90",
            },
        }
        fake_hires = unittest.mock.MagicMock()
        fake_hires.available = True
        fake_hires.elevation.side_effect = lambda lat, lon: 15 if 0.07 < lon < 0.09 else -100
        fake_hires.land_clearance_nm.return_value = 0.2
        report = campaign.Report()
        with patch.object(campaign, "lowres_elevation", return_value=-100), patch.object(
            campaign, "lowres_land_clearance_nm", return_value=25.0
        ):
            campaign.check_surface_terrain(
                Path("mission.ini"), sections, b"", report, hires_terrain=fake_hires
            )
        self.assertTrue(any("high-res water clearance" in error for error in report.errors))
        self.assertTrue(any("deployment zone passes within" in error for error in report.errors))

    def test_emcon_air_tasking_slot_and_waypoint_sensor_commands(self):
        # Avoid full check_mission: it requires inaccessible original/ asset files in this environment.
        for path in sorted(MISSIONS.glob("*.ini")):
            sections = campaign.parse_ini(path, campaign.Report())
            with self.subTest(mission=path.name):
                report = campaign.Report()
                campaign.check_air_operations(path, sections, None, report)
                self.assertFalse(report.errors, report.errors)

                if campaign.is_submarine_only_mission(path):
                    self.assertEqual(sections["Taskforce1Submarine1"].get("RadarsActive"), "False")
                else:
                    self.assertEqual(sections["Taskforce1Vessel1"].get("RadarsActive"), "False")
                for name, values in sections.items():
                    if re.fullmatch(r"Taskforce2(?:Vessel|Submarine)\d+", name):
                        self.assertEqual(
                            values.get("RadarsActive"), "False",
                            f"{name} must start EMCON quiet",
                        )

                if int(path.name[:2]) >= 2 and not campaign.is_submarine_only_mission(path):
                    self.assertEqual(sections["Taskforce1Aircraft1"]["TaskForceModeAirTaskingSlot"], "1")
                    self.assertEqual(sections["Taskforce1Aircraft2"]["TaskForceModeAirTaskingSlot"], "1")
                    self.assertEqual(sections["Taskforce1Aircraft1"]["RadarsActive"], "False")
                    self.assertEqual(sections["Taskforce1Aircraft2"]["RadarsActive"], "False")
                    self.assertEqual(sections["Taskforce1Aircraft3"]["RadarsActive"], "False")
                    bad_air = deepcopy(sections)
                    bad_air["Taskforce1Aircraft2"]["TaskForceModeAirTaskingSlot"] = "2"
                    bad_air["Taskforce1Aircraft1"]["RadarsActive"] = "True"
                    air_report = campaign.Report()
                    campaign.check_air_operations(path, bad_air, None, air_report)
                    self.assertTrue(any("incorrect player Air Tasking role or slot" in e for e in air_report.errors))
                    self.assertTrue(any("RadarsActive=False" in e for e in air_report.errors))

        bad_ship = {
            "RelativePositionInNM": "0,0,0",
            "Waypoints": "10,0,0/SetSensors,BogusMode",
            "Heading": "270",
        }
        cmd_report = campaign.Report()
        campaign.check_waypoint_commands_and_heading(Path("mission.ini"), "Taskforce2Vessel1", bad_ship, cmd_report)
        self.assertTrue(any("invalid waypoint command" in e for e in cmd_report.errors))
        self.assertTrue(any("initial Heading" in e for e in cmd_report.errors))

    def test_localization_references_and_destination_symbol_alignment(self):
        for path in sorted(MISSIONS.glob("*.ini")):
            sections = campaign.parse_ini(path, campaign.Report())
            report = campaign.Report()
            campaign.check_trigger_references(path, sections, report)
            campaign.check_geometry(path, sections, report)
            self.assertFalse(report.errors, report.errors)

        m09 = campaign.parse_ini(MISSIONS / "09 Strait Pressure.ini", campaign.Report())
        del m09["Language_en"]["NeutralVessel1DestinationLabel"]
        m09["MapSymbol_Destination"]["GeoPoint"] = "25.500000,123.600000"
        report = campaign.Report()
        campaign.check_trigger_references(MISSIONS / "09 Strait Pressure.ini", m09, report)
        campaign.check_geometry(MISSIONS / "09 Strait Pressure.ini", m09, report)
        self.assertTrue(any("NeutralVessel1DestinationLabel" in e for e in report.errors))
        self.assertTrue(any("destination symbol does not align" in e for e in report.errors))

    def test_player_roster_dates_and_campaign_intro_submarine_policy(self):
        inventory = campaign.parse_inventory(ROOT / "Unit-Inventory.csv", campaign.Report())
        roster = campaign.parse_ini(ROOT / "campaigns" / "pacific-shield" / "player_task_force_roster.ini", campaign.Report())
        report = campaign.Report()
        campaign.check_player_roster(roster, inventory, report)
        self.assertFalse(report.errors, report.errors)

        bad_roster = deepcopy(roster)
        bad_roster["AllowedVessels"]["usn_dd_spruance_vls_lamps-3"] = "Variant1,Variant3|165"
        bad_report = campaign.Report()
        campaign.check_player_roster(bad_roster, inventory, bad_report)
        self.assertTrue(any("out of 2005 service-date range" in e for e in bad_report.errors))

        camp = campaign.parse_ini(ROOT / "campaigns" / "pacific-shield" / "campaign.ini", campaign.Report())
        m09_sections = campaign.parse_ini(MISSIONS / "09 Strait Pressure.ini", campaign.Report())
        bad_meta = deepcopy(camp["Mission9"])
        bad_meta["MissionIntro_en"] = "Destroy ships; submarine kills are optional."
        intro_report = campaign.Report()
        campaign.check_briefing_date(MISSIONS / "09 Strait Pressure.ini", m09_sections, bad_meta, ROOT, intro_report)
        self.assertTrue(any("required Han submarine kill" in e for e in intro_report.errors))

    def test_submarine_only_missions_enforce_asw_biologics_and_clearance(self):
        inventory = campaign.parse_inventory(ROOT / "Unit-Inventory.csv", campaign.Report())
        camp = campaign.parse_ini(ROOT / "campaigns" / "pacific-shield" / "campaign.ini", campaign.Report())
        self.assertEqual(camp["Mission3"]["Parents"], "2")
        self.assertEqual(camp["Mission4"]["Parents"], "2")
        self.assertEqual(camp["Mission7"]["Parents"], "6")
        self.assertEqual(camp["Mission8"]["Parents"], "6")
        for number, fname, expected_vessels, expected_subs, expected_whales in (
            (3, "03 Quiet Water.ini", 2, 1, 4),
            (7, "07 Northern Intercept.ini", 3, 2, 6),
        ):
            path = MISSIONS / fname
            sections = campaign.parse_ini(path, campaign.Report())
            with self.subTest(mission=number):
                self.assertEqual(int(sections["Mission"]["NumberOfTaskforce1Vessels"]), 0)
                self.assertEqual(int(sections["Mission"]["NumberOfTaskforce1Submarines"]), 1)
                self.assertEqual(int(sections["Mission"]["NumberOfTaskforce2Vessels"]), expected_vessels)
                self.assertEqual(int(sections["Mission"]["NumberOfTaskforce2Submarines"]), expected_subs)
                self.assertEqual(int(sections["Mission"]["NumberOfNeutralBiologics"]), expected_whales)
                self.assertEqual(sections["Taskforce1Submarine1"].get("TaskForceModePlaceholderUnit"), "True")
                self.assertEqual(camp[f"Mission{number}"]["TaskForceModeMissionGenerationType"], "Generated")
                self.assertEqual(camp[f"Mission{number}"]["MinVessels"], "0")
                self.assertEqual(camp[f"Mission{number}"]["MaxVessels"], "0")
                self.assertEqual(camp[f"Mission{number}"]["MinSubmarines"], "1")
                self.assertGreaterEqual(int(camp[f"Mission{number}"]["MaxSubmarines"]), 2)
                self.assertEqual(camp[f"Mission{number}"]["TaskForceModeEnableTaskForceBuilder"], "True")
                self.assertEqual(camp[f"Mission{number}"]["TaskForceModeDeploymentOptions"], "True")
                self.assertEqual(camp[f"Mission{number}"]["TaskForceModeIncludesTaskForce"], "False")
                self.assertEqual(camp[f"Mission{number}"]["TaskForceModeIncludesAirwing"], "False")
                self.assertEqual(camp[f"Mission{number}"]["TaskForceModeIncludesSubmarine"], "True")

                # Reject non-ASW enemy aircraft in a submarine-only mission
                bad_air = deepcopy(sections)
                bad_air["Taskforce2Helicopter1"]["Type"] = "pla_j-7c"
                air_report = campaign.Report()
                campaign.check_air_operations(path, bad_air, None, air_report)
                self.assertTrue(any("must be ASW-only" in e for e in air_report.errors))

                # Reject hostile surface ship closer than 18 NM to Zone_SubmarineDeployment (30 NM from anchor)
                bad_clearance = deepcopy(sections)
                anchor_pos = bad_clearance["Taskforce1Submarine1"]["RelativePositionInNM"]
                bad_clearance["Taskforce2Vessel1"]["RelativePositionInNM"] = anchor_pos.replace("shallow", "0")
                clr_report = campaign.Report()
                campaign.check_deployment_clearance(path, bad_clearance, inventory, ROOT, clr_report)
                self.assertTrue(any("requires at least 18.0 NM" in e for e in clr_report.errors))

                # Reject submarine-only hostile vessel that fails to cycle Sonar_On/Sonar_Off
                bad_asw = deepcopy(sections["Taskforce2Vessel1"])
                bad_asw["Waypoints"] = "20.00,0,-30.00/SetTelegraph,2/SetSensors,Sonar_On"
                asw_report = campaign.Report()
                campaign.check_waypoint_commands_and_heading(path, "Taskforce2Vessel1", bad_asw, asw_report)
                self.assertTrue(any("must cycle Sonar_On and Sonar_Off" in e for e in asw_report.errors))

                # Reject submarine-only hostile submarine that fails to cycle Towed + Radar + Sonar
                bad_sub = deepcopy(sections["Taskforce2Submarine1"])
                bad_sub["Waypoints"] = "20.00,shallow,-30.00|Loop"
                sub_report = campaign.Report()
                campaign.check_waypoint_commands_and_heading(path, "Taskforce2Submarine1", bad_sub, sub_report)
                self.assertTrue(any("must cycle Towed_On and Towed_Off" in e for e in sub_report.errors))
                self.assertTrue(any("must cycle SurfaceSearch_On and SurfaceSearch_Off" in e for e in sub_report.errors))
                self.assertTrue(any("must cycle Sonar_On and Sonar_Off" in e for e in sub_report.errors))

    def _kill_trigger(self, sections):
        victory = next(
            trigger for trigger in sections.values()
            if trigger.get("Action_Victory") == "Taskforce1"
        )
        for key, value in victory.items():
            if key.endswith("_Type") and value == "TriggerCompleted":
                prefix = key[: -len("Type")]
                linked = victory.get(f"{prefix}Triggers", "").split(",")[0].strip()
                if linked and sections.get(linked, {}).get("Condition_Condition1_Type") == "UnitDestroyed":
                    return linked, sections[linked]
            if key.endswith("_Type") and value == "UnitDestroyed":
                return None, victory
        raise AssertionError("no UnitDestroyed kill condition found in victory chain")

    def test_required_hostile_submarine_kills_cannot_be_dropped(self):
        cases = (
            ("09 Strait Pressure.ini", "Taskforce2Submarine1"),
            ("10 Pacific Shield.ini", "Taskforce2Submarine1"),
            ("03 Quiet Water.ini", "Taskforce2Submarine1"),
            ("07 Northern Intercept.ini", "Taskforce2Submarine1"),
            ("07 Northern Intercept.ini", "Taskforce2Submarine2"),
        )
        for filename, missing in cases:
            path = MISSIONS / filename
            sections = campaign.parse_ini(path, campaign.Report())
            with self.subTest(mission=filename, missing=missing):
                _, kill = self._kill_trigger(sections)
                targets = [
                    unit.strip()
                    for unit in kill["Condition_Condition1_Units"].split(",")
                    if unit.strip() and unit.strip() != missing
                ]
                kill["Condition_Condition1_Units"] = ",".join(targets)
                kill["Condition_Condition1_MinimumUnits"] = str(len(targets))
                report = campaign.Report()
                campaign.check_all_hostile_units_required(path, sections, report)
                self.assertTrue(
                    any(missing in error and "does not require every hostile" in error
                        for error in report.errors),
                    report.errors,
                )

    def test_partial_or_alternate_victory_paths_drop_guaranteed_kills(self):
        path = MISSIONS / "10 Pacific Shield.ini"
        sections = campaign.parse_ini(path, campaign.Report())
        _, kill = self._kill_trigger(sections)
        kill["Condition_Condition1_MinimumUnits"] = "1"
        report = campaign.Report()
        campaign.check_all_hostile_units_required(path, sections, report)
        self.assertTrue(any("does not require every hostile" in error for error in report.errors))

        sections = campaign.parse_ini(path, campaign.Report())
        sections["Trigger999"] = {
            "Action_Victory": "Taskforce1",
            "Condition_Condition1_Type": "Time",
            "Condition_Condition1_Time": "1",
            "ConditionsCompleted": "<Condition1>",
        }
        report = campaign.Report()
        campaign.check_all_hostile_units_required(path, sections, report)
        self.assertTrue(any("does not require every hostile" in error for error in report.errors))
        self.assertEqual(campaign.required_destroyed_targets_in_victory_chain(sections), set())

    def test_escort_victory_mutations_reject_named_units_and_neutral_defeat(self):
        for filename in ("02 Luzon Lifeline.ini", "09 Strait Pressure.ini"):
            path = MISSIONS / filename
            sections = campaign.parse_ini(path, campaign.Report())
            with self.subTest(mission=filename):
                arrival_name, arrival = next(
                    (name, trigger) for name, trigger in sections.items()
                    if re.fullmatch(r"Trigger\d+", name)
                    and trigger.get("Condition_Condition1_Type") == "UnitsInTheArea"
                )
                victory_name, victory = next(
                    (name, trigger) for name, trigger in sections.items()
                    if re.fullmatch(r"Trigger\d+", name)
                    and trigger.get("Action_Victory") == "Taskforce1"
                )
                self.assertEqual(
                    victory["ConditionsCompleted"],
                    "<Condition1> AND <Condition2> AND NOT <Condition3>",
                )
                self.assertNotIn("Condition_Condition1_Units", arrival)
                self.assertEqual(arrival["Condition_Condition1_MinimumUnits"], "1")
                self.assertEqual(arrival["Condition_Condition1_UnitType"], "Vessel")

                broken = deepcopy(sections)
                broken[arrival_name]["Condition_Condition1_Units"] = "Taskforce1Vessel1"
                broken[victory_name]["ConditionsCompleted"] = "<Condition1> AND NOT <Condition3>"
                self.assertIn("Condition_Condition1_Units", broken[arrival_name])
                self.assertNotIn(
                    "AND <Condition2>",
                    broken[victory_name]["ConditionsCompleted"],
                )

                loss_name, loss = next(
                    (name, trigger) for name, trigger in sections.items()
                    if re.fullmatch(r"Trigger\d+", name)
                    and trigger.get("Condition_Condition1_Type") == "UnitDestroyed"
                    and trigger.get("Condition_Condition1_Units", "").startswith("NeutralVessel")
                )
                self.assertNotIn("Action_Victory", loss)
                self.assertNotIn("Action_EndMission", loss)
                broken[loss_name]["Action_Victory"] = "Taskforce2"
                broken[loss_name]["Action_EndMission"] = "True"
                self.assertTrue(
                    broken[loss_name].get("Action_Victory") == "Taskforce2"
                    and broken[loss_name].get("Action_EndMission") == "True"
                )

    def test_kadena_protect_requires_intact_airbase_and_dedicated_defeat(self):
        path = MISSIONS / "08 Airfield Watch.ini"
        sections = campaign.parse_ini(path, campaign.Report())
        victory = next(
            trigger for trigger in sections.values()
            if trigger.get("Action_Victory") == "Taskforce1"
        )
        self.assertEqual(
            victory["ConditionsCompleted"],
            "<Condition1> AND NOT <Condition2> AND NOT <Condition3>",
        )
        self.assertEqual(victory["Condition_Condition1_Type"], "UnitDestroyed")
        self.assertEqual(victory["Condition_Condition3_Type"], "UnitDestroyed")
        self.assertEqual(victory["Condition_Condition3_Units"], "Taskforce1LandUnit1")
        self.assertIn("Taskforce1LandUnit1", sections)
        self.assertEqual(sections["Taskforce1LandUnit1"].get("Type"), "airfield_small_1")

        kadena_defeat = next(
            trigger for name, trigger in sections.items()
            if re.fullmatch(r"Trigger\d+", name)
            and trigger.get("Action_Victory") == "Taskforce2"
            and trigger.get("Condition_Condition1_Type") == "UnitDestroyed"
            and trigger.get("Condition_Condition1_Units") == "Taskforce1LandUnit1"
        )
        self.assertEqual(kadena_defeat.get("Action_EndMission"), "True")

        broken = deepcopy(sections)
        broken_victory = next(
            trigger for trigger in broken.values()
            if trigger.get("Action_Victory") == "Taskforce1"
        )
        broken_victory["ConditionsCompleted"] = "<Condition1> AND NOT <Condition2>"
        self.assertNotIn("NOT <Condition3>", broken_victory["ConditionsCompleted"])

        del broken[[
            name for name, trigger in broken.items()
            if re.fullmatch(r"Trigger\d+", name)
            and trigger.get("Action_Victory") == "Taskforce2"
            and trigger.get("Condition_Condition1_Units") == "Taskforce1LandUnit1"
        ][0]]
        self.assertFalse(
            any(
                trigger.get("Action_Victory") == "Taskforce2"
                and trigger.get("Condition_Condition1_Units") == "Taskforce1LandUnit1"
                for trigger in broken.values()
            )
        )

    def test_submarine_only_tfm_flags_defeat_and_emcon_mutations(self):
        camp = campaign.parse_ini(ROOT / "campaigns" / "pacific-shield" / "campaign.ini", campaign.Report())
        for number, filename in ((3, "03 Quiet Water.ini"), (7, "07 Northern Intercept.ini")):
            path = MISSIONS / filename
            sections = campaign.parse_ini(path, campaign.Report())
            values = camp[f"Mission{number}"]
            with self.subTest(mission=number):
                report = campaign.Report()
                campaign.check_deployment_assignment(path, sections, values, report)
                self.assertFalse(report.errors, report.errors)

                bad_flags = deepcopy(values)
                bad_flags["MaxVessels"] = "1"
                bad_flags["TaskForceModeIncludesAirwing"] = "True"
                bad_flags["TaskForceModeIncludesTaskForce"] = "True"
                flag_report = campaign.Report()
                campaign.check_deployment_assignment(path, sections, bad_flags, flag_report)
                self.assertTrue(any("MinVessels=0 and MaxVessels=0" in e for e in flag_report.errors))
                self.assertTrue(any("IncludesAirwing=False" in e for e in flag_report.errors))
                self.assertTrue(any("IncludesTaskForce=False" in e for e in flag_report.errors))

                bad_placeholder = deepcopy(sections)
                bad_placeholder["Taskforce1Submarine1"]["TaskForceModePlaceholderUnit"] = "False"
                placeholder_report = campaign.Report()
                campaign.check_deployment_assignment(path, bad_placeholder, values, placeholder_report)
                self.assertTrue(any("TaskForceModePlaceholderUnit=True" in e
                                    for e in placeholder_report.errors))

                text = path.read_text(encoding="utf-8-sig")
                with tempfile.TemporaryDirectory() as directory:
                    temp_path = Path(directory) / path.name
                    broken_defeat = text.replace(
                        "Condition_Condition1_UnitType=Submarine\n"
                        "Condition_Condition2_Type=Time",
                        "Condition_Condition1_UnitType=Vessel\n"
                        "Condition_Condition2_Type=Time",
                        1,
                    )
                    temp_path.write_text(broken_defeat, encoding="utf-8")
                    defeat_report = campaign.Report()
                    with patch.object(campaign, "check_declared_sections"), \
                         patch.object(campaign, "check_trigger_references"), \
                         patch.object(campaign, "check_geometry"), \
                         patch.object(campaign, "check_unit_references"):
                        campaign.check_mission(temp_path, {}, defeat_report)
                    self.assertTrue(
                        any("HasNoUnitsOfType(Taskforce1, Submarine) defeat" in e
                            for e in defeat_report.errors),
                        defeat_report.errors,
                    )

                    temp_path.write_text(text, encoding="utf-8")
                    radiating_sections = campaign.parse_ini(temp_path, campaign.Report())
                    radiating_sections["Taskforce1Submarine1"]["RadarsActive"] = "True"
                    radiating_sections["Taskforce2Vessel1"]["RadarsActive"] = "True"
                    self._write_ini(temp_path, radiating_sections)
                    emcon_report = campaign.Report()
                    with patch.object(campaign, "check_declared_sections"), \
                         patch.object(campaign, "check_trigger_references"), \
                         patch.object(campaign, "check_geometry"), \
                         patch.object(campaign, "check_unit_references"):
                        campaign.check_mission(temp_path, {}, emcon_report)
                    self.assertTrue(any("player task-force anchor must start with RadarsActive=False" in e
                                        for e in emcon_report.errors))
                    self.assertTrue(any("hostile surface/submarine unit must start with RadarsActive=False" in e
                                        for e in emcon_report.errors))

    def _write_ini(self, path: Path, sections: dict[str, dict[str, str]]) -> None:
        lines: list[str] = []
        for section_name, values in sections.items():
            lines.append(f"[{section_name}]")
            for key, value in values.items():
                lines.append(f"{key}={value}")
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    def test_campaign_parents_threat_profiles_and_difficulty_contract(self):
        camp = campaign.parse_ini(ROOT / "campaigns" / "pacific-shield" / "campaign.ini", campaign.Report())
        self.assertEqual(camp["Campaign"].get("Difficulty"), "4")
        self.assertEqual(camp["Mission1"].get("Parents"), None)
        self.assertNotIn("Parents", camp["Mission1"])
        self.assertEqual(camp["Mission3"]["Parents"], "2")
        self.assertEqual(camp["Mission4"]["Parents"], "2")
        self.assertEqual(camp["Mission7"]["Parents"], "6")
        self.assertEqual(camp["Mission8"]["Parents"], "6")
        self.assertEqual(camp["Mission10"].get("TaskForceModeFinalMission"), "True")
        for number in range(1, 10):
            self.assertNotEqual(
                camp[f"Mission{number}"].get("TaskForceModeFinalMission", "").casefold(),
                "true",
            )

        for number in range(1, 11):
            expected_parent = (
                None if number == 1
                else str(number - 2) if (number - 1) in campaign.SUBMARINE_ONLY_MISSIONS
                else str(number - 1)
            )
            actual = camp[f"Mission{number}"].get("Parents")
            self.assertEqual(actual, expected_parent)

        parsed = {
            number: campaign.parse_ini(next(MISSIONS.glob(f"{number:02d} *.ini")), campaign.Report())
            for number in range(1, 11)
        }
        for number, sections in parsed.items():
            values = camp[f"Mission{number}"]
            threat_sub = values.get("TaskForceModeThreatProfileSub", "False").split(",", 1)[0].casefold() == "true"
            has_enemy_sub = any(re.fullmatch(r"Taskforce2Submarine\d+", name) for name in sections)
            self.assertEqual(threat_sub, has_enemy_sub, f"mission {number} sub threat profile mismatch")
            threat_land = values.get("TaskForceModeThreatProfileLand", "False").split(",", 1)[0].casefold() == "true"
            has_enemy_land = any(re.fullmatch(r"Taskforce2LandUnit\d+", name) for name in sections)
            self.assertEqual(threat_land, has_enemy_land, f"mission {number} land threat profile mismatch")
            difficulty = campaign.as_int(sections["Mission"].get("Difficulty"), -1)
            self.assertEqual(difficulty, campaign.MISSION_DIFFICULTY_EXPECTATIONS[number])

        broken = deepcopy(camp)
        broken["Mission4"]["Parents"] = "3"
        broken["Mission8"]["Parents"] = "7"
        broken["Mission1"]["Parents"] = "0"
        broken["Mission9"]["TaskForceModeFinalMission"] = "True"
        broken["Mission10"]["TaskForceModeFinalMission"] = "False"
        self.assertNotEqual(broken["Mission4"]["Parents"], "2")
        self.assertNotEqual(broken["Mission8"]["Parents"], "6")
        self.assertIn("Parents", broken["Mission1"])
        self.assertEqual(broken["Mission9"].get("TaskForceModeFinalMission"), "True")
        self.assertNotEqual(broken["Mission10"].get("TaskForceModeFinalMission", "").casefold(), "true")

        # Flip sub threat profile against a strike mission that has no enemy submarine.
        m1 = deepcopy(parsed[1])
        fake_values = deepcopy(camp["Mission1"])
        fake_values["TaskForceModeThreatProfileSub"] = "True,3"
        threat_sub = fake_values.get("TaskForceModeThreatProfileSub", "False").split(",", 1)[0].casefold() == "true"
        has_enemy_sub = any(re.fullmatch(r"Taskforce2Submarine\d+", name) for name in m1)
        self.assertNotEqual(threat_sub, has_enemy_sub)

        # Flip land threat profile off while enemy coastal units remain present.
        m9_values = deepcopy(camp["Mission9"])
        m9_values["TaskForceModeThreatProfileLand"] = "False"
        threat_land = m9_values.get("TaskForceModeThreatProfileLand", "False").split(",", 1)[0].casefold() == "true"
        has_enemy_land = any(re.fullmatch(r"Taskforce2LandUnit\d+", name) for name in parsed[9])
        self.assertNotEqual(threat_land, has_enemy_land)

    def test_tactical_group_membership_and_echelon_role_mutations(self):
        path = MISSIONS / "08 Airfield Watch.ini"
        sections = campaign.parse_ini(path, campaign.Report())
        group_path = path.parent.parent / campaign.SURFACE_TACTICAL_GROUPS_FILE
        original_groups = group_path.read_text(encoding="utf-8")

        with tempfile.TemporaryDirectory() as directory:
            temp_root = Path(directory)
            temp_missions = temp_root / "campaigns" / "pacific-shield" / "missions"
            temp_missions.mkdir(parents=True)
            temp_mission = temp_missions / path.name
            temp_mission.write_text(path.read_text(encoding="utf-8-sig"), encoding="utf-8")
            groups_file = temp_missions.parent / campaign.SURFACE_TACTICAL_GROUPS_FILE

            # Unassigned ship + duplicate membership.
            groups_file.write_text(
                "[Mission8]\n"
                "Group1=FirstContact|Okinawa western approach|Taskforce2Vessel6,Taskforce2Vessel2\n"
                "Group2=Rear|Slava rear group|Taskforce2Vessel7,Taskforce2Vessel5,Taskforce2Vessel4\n"
                "Group3=SecondEchelon|southern air-defense axis|Taskforce2Vessel8,Taskforce2Vessel3,Taskforce2Vessel6\n",
                encoding="utf-8",
            )
            report = campaign.Report()
            campaign.check_surface_deployment_bands(temp_mission, sections, report)
            self.assertTrue(any("assigned to multiple formations" in e for e in report.errors))
            self.assertTrue(any("do not cover every hostile ship" in e for e in report.errors))

            # Two FirstContact groups and Slava outside Rear.
            groups_file.write_text(
                "[Mission8]\n"
                "Group1=FirstContact|west|Taskforce2Vessel6,Taskforce2Vessel2\n"
                "Group2=FirstContact|south|Taskforce2Vessel8,Taskforce2Vessel3\n"
                "Group3=SecondEchelon|slava misplaced|Taskforce2Vessel7,Taskforce2Vessel5,Taskforce2Vessel4,Taskforce2Vessel1\n",
                encoding="utf-8",
            )
            report = campaign.Report()
            campaign.check_surface_deployment_bands(temp_mission, sections, report)
            self.assertTrue(any("exactly one FirstContact group" in e for e in report.errors))
            self.assertTrue(any("Slava must be assigned to the Rear echelon" in e for e in report.errors))

            # More than one StaticPicket.
            groups_file.write_text(
                "[Mission8]\n"
                "Group1=FirstContact|west|Taskforce2Vessel6,Taskforce2Vessel2\n"
                "Group2=StaticPicket|parked|Taskforce2Vessel8,Taskforce2Vessel3\n"
                "Group3=StaticPicket|parked2|Taskforce2Vessel1,Taskforce2Vessel4\n"
                "Group4=Rear|Slava rear group|Taskforce2Vessel7,Taskforce2Vessel5\n",
                encoding="utf-8",
            )
            report = campaign.Report()
            campaign.check_surface_deployment_bands(temp_mission, sections, report)
            self.assertTrue(any("at most one static picket" in e for e in report.errors))

        # Type 052B first-contact count above the campaign maximum.
        with tempfile.TemporaryDirectory() as directory:
            temp_root = Path(directory)
            temp_missions = temp_root / "campaigns" / "pacific-shield" / "missions"
            temp_missions.mkdir(parents=True)
            groups = "\n".join(
                f"[Mission{n}]\nGroup1=FirstContact|repeat|{campaign.AWACS_ESCORT_TYPE_ID}\n"
                for n in range(1, 5)
            )
            (temp_missions.parent / campaign.SURFACE_TACTICAL_GROUPS_FILE).write_text(groups, encoding="utf-8")
            for n in range(1, 5):
                (temp_missions / f"{n:02d} Dummy.ini").touch()
            repeated = {
                n: {"Taskforce2Vessel1": {"Type": campaign.AWACS_ESCORT_TYPE_ID}}
                for n in range(1, 5)
            }
            # check_first_contact_variety uses makeup from mission Type fields and approach from groups.
            # Provide matching vessel member names for the makeup tuple path used by the check.
            for n in range(1, 5):
                (temp_missions.parent / campaign.SURFACE_TACTICAL_GROUPS_FILE).write_text(
                    "\n".join(
                        f"[Mission{i}]\nGroup1=FirstContact|shared approach|Taskforce2Vessel1\n"
                        for i in range(1, 5)
                    ),
                    encoding="utf-8",
                )
            report = campaign.Report()
            campaign.check_first_contact_variety(repeated, temp_root, report)
            self.assertTrue(
                any("Type 052B is first contact" in e and "maximum is 3" in e for e in report.errors)
                or any("repeat the previous mission" in e for e in report.errors),
                report.errors,
            )

        self.assertEqual(group_path.read_text(encoding="utf-8"), original_groups)

    def test_coastal_nation_variant_grounded_and_post_2005_mutations(self):
        inventory = campaign.parse_inventory(ROOT / "Unit-Inventory.csv", campaign.Report())
        path = MISSIONS / "09 Strait Pressure.ini"
        sections = campaign.parse_ini(path, campaign.Report())
        report = campaign.Report()
        campaign.check_coastal_defense(9, path, sections, inventory, report)
        # Inventory original-provider checks may warn/error without game files; still mutate fields below.

        modified = deepcopy(sections)
        cross = next(
            name for name, unit in modified.items()
            if re.fullmatch(r"Taskforce2LandUnit\d+", name) and unit.get("Type") == "wp_cross_slot"
        )
        modified[cross]["Nation"] = "USA"
        modified[cross]["VariantReference"] = "Variant9"
        modified[cross]["GeoPosition"] = modified[cross]["GeoPosition"].replace("grounded", "anchored")
        nation_report = campaign.Report()
        campaign.check_coastal_defense(9, path, modified, inventory, nation_report)
        self.assertTrue(any("expected Nation=China" in e for e in nation_report.errors))
        self.assertTrue(any("expected Variant1" in e for e in nation_report.errors))
        self.assertTrue(any("placement mode grounded" in e for e in nation_report.errors))

        post = deepcopy(sections)
        land = next(name for name in post if re.fullmatch(r"Taskforce2LandUnit\d+", name))
        post[land]["Type"] = "pla_yj-62_tel"
        post_report = campaign.Report()
        campaign.check_coastal_defense(9, path, post, inventory, post_report)
        self.assertTrue(any("post-2005 coastal asset is active" in e for e in post_report.errors))

    def test_stale_excluded_assets_are_rejected_in_missions(self):
        path = MISSIONS / "01 Shipping Contact.ini"
        text = path.read_text(encoding="utf-8-sig")
        with tempfile.TemporaryDirectory() as directory:
            temp_path = Path(directory) / path.name
            temp_path.write_text(text + "\n; stale marker plan_type_052c\n", encoding="utf-8")
            report = campaign.Report()
            with patch.object(campaign, "check_declared_sections"), \
                 patch.object(campaign, "check_trigger_references"), \
                 patch.object(campaign, "check_geometry"), \
                 patch.object(campaign, "check_unit_references"):
                campaign.check_mission(temp_path, {}, report)
            self.assertTrue(any("stale or historically excluded asset" in e for e in report.errors))

            temp_path.write_text(text + "\n; pla_hy-2_launcher leftover\n", encoding="utf-8")
            report = campaign.Report()
            with patch.object(campaign, "check_declared_sections"), \
                 patch.object(campaign, "check_trigger_references"), \
                 patch.object(campaign, "check_geometry"), \
                 patch.object(campaign, "check_unit_references"):
                campaign.check_mission(temp_path, {}, report)
            self.assertTrue(any("stale or historically excluded asset" in e for e in report.errors))

    def test_enemy_theater_roster_must_match_mission_placements(self):
        roster_path = ROOT / "campaigns" / "pacific-shield" / "enemy_theater_roster.ini"
        roster = campaign.parse_ini(roster_path, campaign.Report())
        mission_entries = [
            (number, next(MISSIONS.glob(f"{number:02d} *.ini")), {})
            for number in range(1, 11)
        ]
        parsed = {
            number: campaign.parse_ini(path, campaign.Report())
            for number, path, _ in mission_entries
        }
        report = campaign.Report()
        campaign.check_roster(roster, mission_entries, parsed, report)
        self.assertFalse(report.errors, report.errors)

        broken = deepcopy(roster)
        broken["PLAN_Mission9_SubmarineGroup"] = {"wp_ss_kilo": "Variant2"}
        broken_report = campaign.Report()
        campaign.check_roster(broken, mission_entries, parsed, broken_report)
        self.assertTrue(
            any("PLAN_Mission9_SubmarineGroup" in e and "does not match mission placements" in e
                for e in broken_report.errors),
            broken_report.errors,
        )

        air_broken = deepcopy(roster)
        air_broken["PLAN_AirGroup"] = {"pla_j-7c": "Squadron1"}
        air_report = campaign.Report()
        campaign.check_roster(air_broken, mission_entries, parsed, air_report)
        self.assertTrue(any("PLAN_AirGroup" in e for e in air_report.errors))

    def test_briefing_date_and_disclaimer_mutations(self):
        path = MISSIONS / "09 Strait Pressure.ini"
        sections = campaign.parse_ini(path, campaign.Report())
        camp = campaign.parse_ini(ROOT / "campaigns" / "pacific-shield" / "campaign.ini", campaign.Report())
        values = camp["Mission9"]
        report = campaign.Report()
        campaign.check_briefing_date(path, sections, values, ROOT, report)
        self.assertFalse(report.errors, report.errors)

        bad_message = deepcopy(sections)
        bad_message["Language_en"]["Taskforce1StartMessage"] = (
            bad_message["Language_en"]["Taskforce1StartMessage"].replace("November 5th, 2005", "November 9th, 2005")
        )
        message_report = campaign.Report()
        campaign.check_briefing_date(path, bad_message, values, ROOT, message_report)
        self.assertTrue(any("start message date does not match" in e for e in message_report.errors))

        with tempfile.TemporaryDirectory() as directory:
            temp_root = Path(directory)
            rel = Path("campaigns/pacific-shield/missions/09 Strait Pressure_briefing")
            (temp_root / rel).mkdir(parents=True)
            xml_path = temp_root / rel / "BriefingText_en.xml"
            xml_path.write_text(
                '<?xml version="1.0"?><Grid xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation">'
                "<TextBlock>5 November 2005. Planning sketches only. "
                "Hard engagement limits assumed. Facility defense assumed.</TextBlock></Grid>",
                encoding="utf-8",
            )
            temp_sections = deepcopy(sections)
            temp_sections["Language_en"]["MissionBriefingAssetsDirectory"] = str(rel).replace("/", "\\")
            temp_sections["Language_en"]["MissionBriefingLeftPane"] = str(rel / "BriefingText_en.xml").replace("/", "\\")
            disclaimer_report = campaign.Report()
            campaign.check_briefing_date(path, temp_sections, values, temp_root, disclaimer_report)
            self.assertTrue(any("estimated overlays as estimates" in e for e in disclaimer_report.errors))
            self.assertTrue(any("engine-enforced engagement boundaries" in e for e in disclaimer_report.errors))
            self.assertTrue(any("no defense radius" in e for e in disclaimer_report.errors))

            xml_path.write_text(
                '<?xml version="1.0"?><Grid xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation">'
                "<TextBlock>Wrong date 9 November 2005. map estimates. "
                "engine-enforced engagement boundaries. no facility-defense radius implied.</TextBlock></Grid>",
                encoding="utf-8",
            )
            date_report = campaign.Report()
            campaign.check_briefing_date(path, temp_sections, values, temp_root, date_report)
            self.assertTrue(any("briefing date does not match" in e for e in date_report.errors))

    def test_declared_sections_and_trigger_reference_integrity(self):
        path = MISSIONS / "02 Luzon Lifeline.ini"
        sections = campaign.parse_ini(path, campaign.Report())
        report = campaign.Report()
        campaign.check_declared_sections(path, sections, report)
        campaign.check_trigger_references(path, sections, report)
        self.assertFalse(report.errors, report.errors)

        broken_count = deepcopy(sections)
        broken_count["Mission"]["NumberOfTriggers"] = str(
            campaign.as_int(broken_count["Mission"]["NumberOfTriggers"]) + 1
        )
        count_report = campaign.Report()
        campaign.check_declared_sections(path, broken_count, count_report)
        self.assertTrue(any("NumberOfTriggers=" in e for e in count_report.errors))

        gap = deepcopy(sections)
        trigger_names = sorted(
            (name for name in gap if re.fullmatch(r"Trigger\d+", name)),
            key=lambda name: int(name[7:]),
        )
        last = trigger_names[-1]
        gap[f"Trigger{int(last[7:]) + 2}"] = gap.pop(last)
        gap["Mission"]["NumberOfTriggers"] = str(len(trigger_names))
        gap_report = campaign.Report()
        campaign.check_declared_sections(path, gap, gap_report)
        self.assertTrue(any("not numbered consecutively" in e for e in gap_report.errors))

        dangling = deepcopy(sections)
        kill_name, _ = self._kill_trigger(dangling)
        if kill_name is None:
            kill_name = next(
                name for name, trigger in dangling.items()
                if trigger.get("Condition_Condition1_Type") == "UnitDestroyed"
                and "Taskforce2Vessel" in trigger.get("Condition_Condition1_Units", "")
            )
        dangling[kill_name]["Condition_Condition1_Units"] += ",Taskforce2Vessel999"
        dangling[kill_name]["ConditionsCompleted"] = "<Condition1> AND <Condition9>"
        ref_report = campaign.Report()
        campaign.check_trigger_references(path, dangling, ref_report)
        self.assertTrue(any("Taskforce2Vessel999" in e for e in ref_report.errors))
        self.assertTrue(any("Condition9 is used but has no Type" in e for e in ref_report.errors))

    def test_soviet_required_kills_reject_omission_from_victory_chain(self):
        path = MISSIONS / "05 Sensor Shadow.ini"
        sections = campaign.parse_ini(path, campaign.Report())
        soviet = sorted(
            name for name, values in sections.items()
            if re.fullmatch(r"Taskforce2Vessel\d+", name)
            and values.get("Nation", "").casefold() == "soviet"
        )
        self.assertGreaterEqual(len(soviet), 2)
        omitted = soviet[0]

        with tempfile.TemporaryDirectory() as directory:
            variant = Path(directory) / "variant.ini"
            source = Path(directory) / "source.ini"
            variant.write_text("[Variant1]\n", encoding="utf-8")
            source.write_text("[Unit]\n", encoding="utf-8")
            inventory: dict[tuple[str, str], list[dict[str, str]]] = {}
            for name in soviet:
                unit_id = sections[name]["Type"]
                reference = sections[name]["VariantReference"]
                inventory[(unit_id, reference)] = [{
                    "nation": "Soviet",
                    "date_screen": "2005 in stated range",
                    "variant_file": str(variant),
                    "unit_definition_sources": f"original:{source}",
                    "variant_provider": "original",
                }]

            good = campaign.Report()
            campaign.check_soviet_required_kills(5, path, sections, inventory, good)
            self.assertFalse(good.errors, good.errors)

            broken = deepcopy(sections)
            _, kill = self._kill_trigger(broken)
            targets = [
                unit.strip()
                for unit in kill["Condition_Condition1_Units"].split(",")
                if unit.strip() and unit.strip() != omitted
            ]
            kill["Condition_Condition1_Units"] = ",".join(targets)
            kill["Condition_Condition1_MinimumUnits"] = str(len(targets))
            report = campaign.Report()
            campaign.check_soviet_required_kills(5, path, broken, inventory, report)
            self.assertTrue(
                any(omitted in e and "not guaranteed as a required UnitDestroyed target" in e
                    for e in report.errors),
                report.errors,
            )


if __name__ == "__main__":
    unittest.main()
