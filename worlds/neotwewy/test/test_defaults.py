from worlds.neotwewy.item_data import ITEM_DATA
from worlds.neotwewy.location_data import LOCATION_DATA, NEOTwewyLocationType, LOCATION_INCLUSION
from worlds.neotwewy.region_data import REGION_NAMES
from worlds.neotwewy.rule_data import LOCATION_RULES
from worlds.neotwewy.test.bases import NEOTwewyTestBase


class TestDefault(NEOTwewyTestBase):
    options = {
        "minamimoto_pin": False,
        "shops": False,
        "dive": False,
        "noise_drops": False,
        "min_drop_rate": 30,
        "pig_drops": False,
        "imprint_keywords": False,
    }

    def test_day_entrance_conditions(self) -> None:
        with self.subTest("Test reaching W1D2"):
            self.collect_by_name("Secret Report No. 1")
            self.assertTrue(self.can_reach_region("W1D2"))
        with self.subTest("Test reaching W1D3"):
            self.assertFalse(self.can_reach_region("W1D3"))
            self.collect_by_name("Secret Report No. 2")
            self.assertTrue(self.can_reach_region("W1D3"))

    def test_no_minamimoto_starting_pin(self):
        self.assertRaises(KeyError, self.world.get_location, "W1D1 - Minamimoto's Pin")

    def test_other_locations_not_in_world(self):
        with self.subTest("Test that no shop locations are in world"):
            for location_name, location_data in LOCATION_DATA.items():
                if location_data.lock:
                    try:
                        self.world.get_location(location_name)
                    except KeyError:
                        self.fail(f"Locked location {location_name} not in world")
                elif location_data.location_type == NEOTwewyLocationType.Shop:
                    self.assertRaises(KeyError, self.world.get_location, location_name)
                elif location_data.location_type == NEOTwewyLocationType.NoiseDrop:
                    self.assertRaises(KeyError, self.world.get_location, location_name)
                elif location_data.location_type == NEOTwewyLocationType.Pig:
                    self.assertRaises(KeyError, self.world.get_location, location_name)
                elif location_data.location_type == NEOTwewyLocationType.ImprintKeyword:
                    self.assertRaises(KeyError, self.world.get_location, location_name)

    def test_all_location_types_have_inclusion_criteria(self):
        with self.subTest("Test that every location type has a inclusion criteria"):
            for location_type in NEOTwewyLocationType:
                self.assertIn(location_type, LOCATION_INCLUSION)


class NameTests(NEOTwewyTestBase):
    def test_all_item_names_are_ascii(self) -> None:
        with self.subTest("Test that no item name contains a non ASCII character"):
            bad_names = list()

            for name in ITEM_DATA.keys():
                for c in name:
                    # This is taken directly from OoT. Represents the generally excepted characters.
                    if 0x20 <= ord(c) < 0x7e:
                        continue

                    bad_names.append(name)
                    break

            self.assertEqual(len(bad_names), 0,
                             f"NEOTWEWY has {len(bad_names)} items with non-ASCII characters.\n{bad_names}")

    def test_all_location_names_are_ascii(self) -> None:
        with self.subTest("Test that no item name contains a non ASCII character"):
            bad_names = list()

            for name in LOCATION_DATA.keys():
                for c in name:
                    # This is taken directly from OoT. Represents the generally excepted characters.
                    if 0x20 <= ord(c) < 0x7e:
                        continue

                    bad_names.append(name)
                    break

            self.assertEqual(len(bad_names), 0,
                             f"NEOTWEWY has {len(bad_names)} locations with non-ASCII characters.\n{bad_names}")

    def test_all_static_location_rules_names(self) -> None:
        with self.subTest("Test that all locations in static rules exist in location data"):
            for location in LOCATION_RULES.keys():
                self.assertTrue(LOCATION_DATA.__contains__(location))

    def test_all_regions_reachable(self):
        with self.subTest("Test that all regions reachable"):
            self.collect_all_but("Shockwave")
            self.collect_by_name("Shockwave")

            for region in REGION_NAMES:
                self.assertTrue(self.can_reach_region(region))
