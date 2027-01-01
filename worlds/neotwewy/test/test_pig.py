from worlds.neotwewy.test.bases import NEOTwewyTestBase


class TestPigs(NEOTwewyTestBase):
    options = {
        "minamimoto_pin": False,
        "shops": True,
        "dive": False,
        "noise_drops": False,
        "min_drop_rate": 0,
        "pig_drops": True,
    }

    def test_elemental_pig(self) -> None:
        self.assertFalse(self.can_reach_location("[Pig] W1D3 - Pig Carol (104 Building)"))

        # Reaching W1D3
        self.collect_by_name("Secret Report No. 1")
        self.collect_by_name("Secret Report No. 2")

        self.assertFalse(self.can_reach_location("[Pig] W1D3 - Pig Carol (104 Building)"))

        self.collect_by_name("Firestorm")
        self.assertTrue(self.can_reach_location("[Pig] W1D3 - Pig Carol (104 Building)"))


class TestUberPinPig(NEOTwewyTestBase):
    options = {
        "pig_drops": True,
        "skills": True
    }

    def test_elemental_uber_pin_pig(self) -> None:
        pig = "[Pig] W1D7 - Pig Carol (Spain Hill)"
        self.assertFalse(self.can_reach_location(pig))

        # Reaching W1D3
        self.collect_by_name("Secret Report No. 1")
        self.collect_by_name("Secret Report No. 2")
        self.collect_by_name("Secret Report No. 3")
        self.collect_by_name("Secret Report No. 4")
        self.collect_by_name("Secret Report No. 5")
        self.collect_by_name("Secret Report No. 6")

        self.assertFalse(self.can_reach_location(pig))

        self.collect_by_name("Top o' Topo")
        self.assertFalse(self.can_reach_location(pig))

        self.collect_by_name("Uber Pin Unlock")
        self.assertTrue(self.can_reach_location(pig))
