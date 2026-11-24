from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.rules import And, Has, HasAll, Rule, Or
from .custom_rule import HasCountValue

if TYPE_CHECKING:
    pass

SKILL_EVENT_RULES: list[tuple[str, Rule]] = [
    # ("Hard Unlocked", HasFP(5) & Has("SNS Node: Sho Minamimoto")),
    # ("Easy Unlocked", HasFP(1) & Has("SNS Node: Tosai 'Fret' Furesawa")),
]

# ---Generated Rules Start


EXCHANGE_RULES: dict[int, Rule] = {
    4: And(HasCountValue("Rare Metal", 3), HasCountValue("Tektite", 2)),
    5: And(Has("Force Rounds", 1), HasCountValue("Rare Metal", 4)),
    15: HasCountValue("Rare Metal", 6),
}

IMPRINT_RULES: dict[str, Rule] = {
    "Imprint Ryoji Good": Or(HasAll("[Peace of mind]", "[Protect]"), HasAll("[Best friend]", "[Meet]")),
    "Imprint Ryoji Bad": Or(HasAll("[Soul]", "[Cry]"), HasAll("[Rival]", "[Meet]")),
    "Shut Guy Up": Or(HasAll("[TOWER RECORDS]", "[Buy]"), HasAll("[Internet]", "[Buy]")),
    "13:00 Staff": Or(HasAll("[Important]", "[Attitude]"), HasAll("[Important]", "[Time]"),
                      HasAll("[Appropriate]", "[Time]"), HasAll("[Bad]", "[Time]")),
    "Imprint Buddy Rapids": Or(HasAll("[Shibuya River]", "[Go up]"), HasAll("[TOWER RECORDS]", "[Tell fortune]")),
    "Fangirl in Crisis": Or(HasAll("[Favorite]", "[Cherish]"), HasAll("[Favorite]", "[Abandon]"),
                            HasAll("[World]", "[Cherish]"), HasAll("[World]", "[Abandon]"),
                            HasAll("[New characters]", "[Cherish]"), HasAll("[New characters]", "[Abandon]")),
}

# --- Generated Rules End
