import tempfile
import unittest
from pathlib import Path

import validate_pacific_shield as campaign


ROOT = Path(__file__).resolve().parents[1]
MISSIONS = ROOT / "campaigns" / "pacific-shield" / "missions"


class CampaignValidationTests(unittest.TestCase):
    def test_inventory_year_window(self):
        self.assertEqual(campaign.in_year("2025"), "in_range")
        self.assertEqual(campaign.in_year("2020|2027"), "in_range")
        self.assertEqual(campaign.in_year("1981|1999"), "outside")
        self.assertEqual(campaign.in_year(""), "unknown")

    def test_unlock_graph(self):
        report = campaign.Report()
        parsed = campaign.parse_ini(ROOT / "campaigns" / "pacific-shield" / "campaign.ini", report)
        campaign.check_campaign(parsed, report)
        self.assertFalse(report.errors, report.errors)
        self.assertEqual(parsed["Mission4"]["Parents"], "3")
        self.assertEqual(parsed["Mission7"]["Parents"], "5,6")
        self.assertEqual(parsed["Mission8"]["Parents"], "7")
        self.assertEqual(parsed["Mission10"]["Parents"], "9")
        self.assertEqual(parsed["Mission4"]["ExpiresAfterMissionComplete"], "7")
        self.assertEqual(parsed["Mission8"]["ExpiresAfterMissionComplete"], "9")

    def test_taiwan_proxies_are_allow_listed(self):
        inventory = campaign.parse_inventory(ROOT / "Unit-Inventory.csv", campaign.Report())
        report = campaign.Report()
        campaign.check_unit("usn_ddg_kidd", "Variant1", "test", inventory, report)
        self.assertFalse(report.errors, report.errors)

    def test_locked_f22_is_in_inventory(self):
        inventory = campaign.parse_inventory(ROOT / "Unit-Inventory.csv", campaign.Report())
        report = campaign.Report()
        campaign.check_unit("usaf_f-22_s5", "Squadron1", "test", inventory, report)
        self.assertFalse(report.errors, report.errors)
        workshop = campaign.workshop_root()
        if workshop is not None and (workshop / "3418252667").is_dir():
            self.assertEqual(campaign.discover_f22_id(workshop), "usaf_f-22_s5")

    def test_missing_game_install_skips_cleanly(self):
        self.assertFalse(campaign.game_install_present(ROOT) and not (ROOT.parent / "original").exists())
        report = campaign.Report()
        if not campaign.game_install_present(ROOT):
            report.warn("game install not found; terrain, AircraftSupported file reads, and unit .ini inspection are skipped")
            self.assertTrue(report.warnings)

    def test_campaign_missions_exist_and_match_dates(self):
        inventory = campaign.parse_inventory(ROOT / "Unit-Inventory.csv", campaign.Report())
        for number in range(1, 11):
            path = next(MISSIONS.glob(f"{number:02d} *.ini"))
            report = campaign.Report()
            campaign.check_mission(number, path, inventory, report)
            with self.subTest(mission=path.name):
                self.assertFalse(report.errors, report.errors)

    def test_hostile_groups_cover_surface_ships(self):
        for number in range(1, 11):
            path = next(MISSIONS.glob(f"{number:02d} *.ini"))
            sections = campaign.parse_ini(path, campaign.Report())
            report = campaign.Report()
            campaign.check_groups(number, path, sections, ROOT, report)
            with self.subTest(mission=path.name):
                self.assertFalse(report.errors, report.errors)

    def test_required_workshop_folders_are_enforced(self):
        report = campaign.Report()
        missing_root = ROOT / "does-not-exist-workshop"
        campaign.check_required_mods(report, missing_root)
        self.assertTrue(any("3418252667" in error for error in report.errors), report.errors)

    def test_named_objectives_and_relations(self):
        for number in (1, 3, 5, 6, 10):
            path = next(MISSIONS.glob(f"{number:02d} *.ini"))
            sections = campaign.parse_ini(path, campaign.Report())
            with self.subTest(mission=path.name):
                for objective_id in campaign.NAMED_OBJECTIVES[number]:
                    self.assertIn(objective_id, sections.get("Taskforce1_Objectives", {}))
                self.assertEqual(sections.get("Relations", {}).get("Taskforce1,Taskforce2"), "Hostile")
        taiwan = campaign.parse_ini(next(MISSIONS.glob("03 *.ini")), campaign.Report())
        self.assertEqual(taiwan["Relations"]["Taskforce1,Taskforce3"], "Friendly")
        self.assertEqual(taiwan["Relations"]["Taskforce2,Taskforce3"], "Hostile")

    def test_validator_main_reports_missing_f22_when_workshop_is_present(self):
        workshop = campaign.workshop_root()
        if workshop is None:
            self.skipTest("Workshop folder not present")
        result = campaign.main([])
        if not (workshop / "3418252667").is_dir():
            self.assertEqual(result, 1)
        else:
            self.assertEqual(result, 0)

    def test_parse_ini_ignores_comments(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.ini"
            path.write_text("[A]\n; comment\nKey=Value\n", encoding="utf-8")
            report = campaign.Report()
            parsed = campaign.parse_ini(path, report)
            self.assertEqual(parsed["A"]["Key"], "Value")
            self.assertFalse(report.errors)


if __name__ == "__main__":
    unittest.main()
