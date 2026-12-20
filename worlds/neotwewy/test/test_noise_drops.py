from worlds.neotwewy.location_data import LOCATION_DATA, NEOTwewyLocationType
from worlds.neotwewy.test.bases import NEOTwewyTestBase

# Current known lowest drop rate: [Noise] Bigbanfrog HARD Drop with 0.03
LOWEST_DROP_RATE_LOC: str = "[Noise] Bigbanfrog HARD Drop"


class Test0Drops(NEOTwewyTestBase):
    options = {
        "minamimoto_pin": False,
        "shops": True,
        "dive": True,
        "noise_drops": True,
        "min_drop_rate": 0,
        "pig_drops": False,
        "skills": True,
    }

    def test_noise_drops_exist(self):
        with self.subTest("Test that noise_drops locations are in world"):
            for location_name, location_data in LOCATION_DATA.items():
                if location_data.location_type == NEOTwewyLocationType.NoiseDrop:
                    try:
                        self.world.get_location(location_name)
                    except KeyError:
                        self.fail(f"Noise Drop location {location_name} not in world")

    def test_0_drops(self) -> None:
        self.assertFalse(self.can_reach_location(LOWEST_DROP_RATE_LOC))

        # Reaching W1D7
        self.collect_by_name("Secret Report No. 1")
        self.collect_by_name("Secret Report No. 2")
        self.collect_by_name("Secret Report No. 3")
        self.collect_by_name("Secret Report No. 4")
        self.collect_by_name("Secret Report No. 5")
        self.collect_by_name("Secret Report No. 6")

        with self.subTest("Test reaching W1D2-Dogenzaka without Midaregami"):
            self.assertFalse(self.can_reach_region("W1D2-Dogenzaka"))
            self.collect_by_name("Midaregami")
            self.assertTrue(self.can_reach_region("W1D2-Dogenzaka"))

        self.collect_by_name("Dazzling Denim Cap")

        self.assertFalse(self.can_reach_location(LOWEST_DROP_RATE_LOC))

        # Should unlock Hard Mode
        self.collect_by_name("5 FP")
        self.collect_by_name("5 FP")
        self.collect_by_name("HARD Difficulty")

        self.assertTrue(self.can_reach_location(LOWEST_DROP_RATE_LOC))

    def test_chainable_item_condition(self) -> None:
        location_name = "[Noise] Psyched Societist NORMAL Drop"
        self.assertFalse(self.can_reach_location(location_name))

        # Reaching W1D5
        self.collect_by_name("Secret Report No. 1")
        self.collect_by_name("Midaregami")
        self.collect_by_name("Secret Report No. 2")
        self.collect_by_name("Dazzling Denim Cap")
        self.collect_by_name("Secret Report No. 3")
        self.collect_by_name("Secret Report No. 4")

        self.assertFalse(self.can_reach_location(location_name))
        # Reaching W1D7
        self.collect_by_name("Secret Report No. 5")
        self.collect_by_name("Secret Report No. 6")
        self.assertTrue(self.can_reach_location(location_name))


class Test1000Drops(NEOTwewyTestBase):
    options = {
        "minamimoto_pin": False,
        "shops": True,
        "dive": True,
        "noise_drops": True,
        "min_drop_rate": 100,
        "pig_drops": False,
        "skills": True,
    }

    def test_lowest_drops(self) -> None:
        self.assertFalse(self.can_reach_location(LOWEST_DROP_RATE_LOC))

        # Reaching W1D7
        self.collect_by_name("Secret Report No. 1")
        self.collect_by_name("Secret Report No. 2")
        self.collect_by_name("Secret Report No. 3")
        self.collect_by_name("Secret Report No. 4")
        self.collect_by_name("Secret Report No. 5")
        self.collect_by_name("Secret Report No. 6")
        self.collect_by_name("Midaregami")
        self.collect_by_name("Dazzling Denim Cap")

        self.assertFalse(self.can_reach_location(LOWEST_DROP_RATE_LOC))

        # Should unlock Hard Mode
        self.collect_by_name("5 FP")
        self.collect_by_name("5 FP")
        self.collect_by_name("HARD Difficulty")
        # Since we can chain should be true
        self.assertTrue(self.can_reach_location(LOWEST_DROP_RATE_LOC))
        # self.assertFalse(self.can_reach_location(self.LOWEST_DROP_RATE_LOC))
        # #Increases drop rate by 1 -> Multiplier = 18
        # self.collect_by_name("Oversized Beanie")
        #
        # self.assertFalse(self.can_reach_location(self.LOWEST_DROP_RATE_LOC))
        # #Increases drop rate by 5
        # self.collect_by_name("Hippie Shoulder Bag")
        #
        # self.assertTrue(self.can_reach_location(self.LOWEST_DROP_RATE_LOC))


class Test1000DropsWithoutSkills(NEOTwewyTestBase):
    options = {
        "minamimoto_pin": False,
        "shops": False,
        "dive": True,
        "noise_drops": True,
        "min_drop_rate": 100,
        "pig_drops": False,
        "skills": False,
    }

    def test_lowest_drops(self) -> None:
        self.assertFalse(self.can_reach_location(LOWEST_DROP_RATE_LOC))

        # Reaching W1D7
        self.collect_by_name("Secret Report No. 1")
        self.collect_by_name("Secret Report No. 2")
        self.collect_by_name("Secret Report No. 3")
        self.collect_by_name("Secret Report No. 4")
        self.collect_by_name("Secret Report No. 5")
        self.collect_by_name("Secret Report No. 6")
        self.collect_by_name("Midaregami")

        self.assertFalse(self.can_reach_location(LOWEST_DROP_RATE_LOC))

        # Should unlock Hard Mode
        self.collect_by_name("5 FP")
        self.collect_by_name("5 FP")
        # Since we can chain should be true
        self.assertTrue(self.can_reach_location(LOWEST_DROP_RATE_LOC))
        # self.assertFalse(self.can_reach_location(LOWEST_DROP_RATE_LOC))
        # #Increases drop rate by 1
        # self.collect_by_name("Oversized Beanie")
        #
        # self.assertFalse(self.can_reach_location(LOWEST_DROP_RATE_LOC))
        # #Increases drop rate by 5
        # self.collect_by_name("Hippie Shoulder Bag")
        #
        # self.assertTrue(self.can_reach_location(LOWEST_DROP_RATE_LOC))
