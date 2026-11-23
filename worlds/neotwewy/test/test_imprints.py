from worlds.neotwewy.test.bases import NEOTwewyTestBase

TEST_LOCATION = "W1D5 - Distract all Societists"


class TestKeywords(NEOTwewyTestBase):
    options = {
        "imprint_keywords": True,
    }

    def test_keywords(self) -> None:
        self.assertFalse(self.can_reach_location(TEST_LOCATION))

        # Reaching W1D4
        self.collect_by_name("Secret Report No. 1")
        self.collect_by_name("Secret Report No. 2")
        self.collect_by_name("Secret Report No. 3")
        self.collect_by_name("Secret Report No. 4")
        self.collect_by_name("Secret Report No. 5")
        self.assertFalse(self.can_reach_location(TEST_LOCATION))

        with self.subTest("Test reaching W1D5-Spain I"):
            self.collect_by_name("[Peace of mind]")
            self.collect_by_name("[Best friend]")
            self.assertFalse(self.can_reach_region("W1D5-Spain I"))
            self.collect_by_name("[Protect]")
            self.assertTrue(self.can_reach_region("W1D5-Spain I"))
            self.assertFalse(self.can_reach_location(TEST_LOCATION))

        with self.subTest("Test reaching W1D5-Scramble"):
            self.collect_by_name("[Buy]")
            self.assertFalse(self.can_reach_region("W1D5-Scramble"))
            self.collect_by_name("[TOWER RECORDS]")
            self.assertTrue(self.can_reach_region("W1D5-Scramble"))
            self.assertFalse(self.can_reach_location(TEST_LOCATION))

        with self.subTest("Test reaching W1D5-DistractAll"):
            self.collect_by_name("[Important]")
            self.collect_by_name("[Time]")
            self.collect_by_name("[Go up]")
            self.assertFalse(self.can_reach_region("W1D5-DistractAll"))
            self.collect_by_name("[Tell fortune]")
            self.assertTrue(self.can_reach_region("W1D5-DistractAll"))
            self.assertTrue(self.can_reach_location(TEST_LOCATION))
