from worlds.neotwewy.location_data import LOCATION_DATA, NEOTwewyLocationType
from worlds.neotwewy.test.bases import NEOTwewyTestBase


class TestDefault(NEOTwewyTestBase):
    options = {"shops": True}

    def test_shops_in_logic(self):
        with self.subTest("Test that shop locations are in world"):
            for location_name, location_data in LOCATION_DATA.items():
                if location_data.location_type == NEOTwewyLocationType.Shop:
                    try:
                        self.world.get_location(location_name)
                    except KeyError:
                        self.fail(f"Shop location {location_name} not in world")

    def reach_w1_d3_2(self):
        with self.subTest("Test reaching W1D3-Center requiring Joli Becot Thread"):
            w1d3_2 = self.world.get_region("W1D3-Center")
            self.assertFalse(w1d3_2.can_reach(self.multiworld.state))
            self.collect_by_name("Secret Report No. 1")
            self.collect_by_name("Secret Report No. 2")
            self.assertFalse(w1d3_2.can_reach(self.multiworld.state))
            # Pin with correct brand should not work
            self.collect_by_name("Angelic Kick")
            self.assertFalse(self.can_reach_region("W1D3-Center"))
            # Thread with correct brand should work
            self.collect_by_name("Shredded Jeans")
            self.assertTrue(w1d3_2.can_reach(self.multiworld.state))

    def test_VIP(self):
        with self.subTest("Test that VIP location in shop reachable"):
            vip_location_name = "[Shop] W1D4 - garagara Poncho (VIP 2)"
            vip_location = self.world.get_location(vip_location_name)

            w1d4 = self.world.get_region("W1D4-TOWER")
            self.assertFalse(w1d4.can_reach(self.multiworld.state))
            self.collect_by_name("Secret Report No. 1")
            self.collect_by_name("Secret Report No. 2")
            self.collect_by_name("Secret Report No. 3")

            self.assertFalse(w1d4.can_reach(self.multiworld.state))
            self.collect_by_name("Shredded Jeans")
            self.assertTrue(w1d4.can_reach(self.multiworld.state))

            self.assertFalse(vip_location.can_reach(self.multiworld.state))
            self.assertFalse(self.world.get_location("[VIP] garagara Level 2").can_reach(self.multiworld.state))

            self.collect_by_name("Progressive VIP garagara")
            self.assertTrue(vip_location.can_reach(self.multiworld.state))
            self.assertTrue(self.world.get_location("[VIP] garagara Level 2").can_reach(self.multiworld.state))
