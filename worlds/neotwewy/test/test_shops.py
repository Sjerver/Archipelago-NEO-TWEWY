from worlds.neotwewy.item_data import EXCHANGE_ITEMS, ITEM_DATA, NEOTwewyItemGroup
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
            vip_location_name = "[Shop] garagara Poncho (W1D4) (VIP 2)"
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

    def test_all_brand_wear(self):
        with self.subTest("Test location that requires to wear all slots of one brand"):
            loc = 'W1D7 - TOWER RECORDS/Spain Hill'

            self.assertFalse(self.can_reach_location(loc))

            # Reach W1D7
            self.collect_by_name("Secret Report No. 1")
            self.collect_by_name("Secret Report No. 2")
            self.collect_by_name("Secret Report No. 3")
            self.collect_by_name("Secret Report No. 4")
            self.collect_by_name("Secret Report No. 5")
            self.collect_by_name("Secret Report No. 6")
            self.assertFalse(self.can_reach_location(loc))
            self.collect_by_name("Shredded Jeans")
            self.assertFalse(self.can_reach_location(loc))

            # Collect garagara threads
            self.collect_by_name("Bohemian Sandals")
            self.collect_by_name("Oversized Beanie")
            self.collect_by_name("Bohemian T-Shirt")
            self.collect_by_name("Bohemian Pants")
            self.collect_by_name("Hippie Shoulder Bag")
            self.assertTrue(self.can_reach_region("W1D7-Spain"))
            self.assertTrue(self.can_reach_location(loc))


class TestShopRegions(NEOTwewyTestBase):
    options = {"shops": True, "imprint_keywords": True}

    def test_shop_regions(self):
        location_name = "[Shop] TOWER RECORDS SHIBUYA (CD) Track 14 (W1D5)"
        self.assertFalse(self.can_reach_location(location_name))
        # Reach W1D4 Tower records
        self.collect_by_name("Secret Report No. 1")
        self.collect_by_name("Secret Report No. 2")
        self.collect_by_name("Dazzling Denim Cap")
        self.collect_by_name("Secret Report No. 3")
        self.assertFalse(self.can_reach_location(location_name))

        # Reach W1D5
        self.collect_by_name("Secret Report No. 4")
        self.assertFalse(self.can_reach_region("W1D5-TOWER"))
        self.assertTrue(self.can_reach_location(location_name))


class TestExchange(NEOTwewyTestBase):
    options = {
        "shops": True,
    }

    def test_exchange_count(self):
        for item_name, total in EXCHANGE_ITEMS.items():
            with self.subTest(f"Test that enough of {item_name} as an exchange item are in locations"):
                count = 0
                alternative_items = {}
                if NEOTwewyItemGroup.RARE_METAL in ITEM_DATA[item_name].item_groups:
                    for item, data in ITEM_DATA.items():
                        if item.endswith(item_name):
                            alternative_items.update({item: data.count})

                for location_name, data in LOCATION_DATA.items():
                    if data.og_item == item_name:
                        count = count + 1
                    elif data.og_item in alternative_items:
                        count = count + alternative_items[data.og_item]
                self.assertTrue(count >= total)

    def test_exchanges(self):
        with self.subTest("Test that exchange location are accessible"):
            loc_name = "[Shop] MONOCROW Watch Your Step (W1D6) (Trade)"
            # And(HasCountValue("Rare Metal", 9), HasCountValue("Tektite", 4), HasCountValue("Axion", 1)

            self.assertFalse(self.can_reach_location(loc_name))
            self.collect_by_name("Secret Report No. 1")
            self.collect_by_name("Secret Report No. 2")
            self.collect_by_name("Secret Report No. 3")
            self.collect_by_name("Secret Report No. 4")
            self.collect_by_name("Secret Report No. 5")
            self.assertFalse(self.can_reach_location(loc_name))
            self.collect_by_name("Shredded Jeans")
            self.assertFalse(self.can_reach_location(loc_name))

            # inventory = self.multiworld.state.prog_items[self.player]
            # rare_metals = [ITEM_DATA[item].count * count for item,count in inventory.items() if "Rare Metal" in item]
            self.assertFalse(self.can_reach_location(loc_name))
            # W1D6: locked
            # 6 Axion
            # 4 Rare Metal
            # 5 Tektite
            rare_metal_1 = self.get_item_by_name("Rare Metal")
            rare_metal_3 = self.get_item_by_name("3x Rare Metal")
            self.collect(rare_metal_1)  # 5 / 9
            self.assertFalse(self.can_reach_location(loc_name))
            self.collect(rare_metal_3)  # 8 / 9
            self.assertFalse(self.can_reach_location(loc_name))
            self.collect(rare_metal_1)  # 9 / 9
            self.assertTrue(self.can_reach_location(loc_name))
