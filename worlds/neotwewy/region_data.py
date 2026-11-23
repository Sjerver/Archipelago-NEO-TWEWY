from __future__ import annotations

from typing import Callable, TYPE_CHECKING

from Options import Toggle
from rule_builder.rules import Rule, HasGroup, Has, And
from worlds.neotwewy.item_data import NEOTwewyItemGroup
from worlds.neotwewy.rule_data import IMPRINT_RULES
from .location_data import NEOTwewyEventItem

if TYPE_CHECKING:
    from .world import NEOTwewyWorld

DAY_REGIONS: list[str] = [
    "W1D0",
    # W1D1
    "W1D1", "W1D1-Scramble", "W1D1-Hikarie",
    # W1D2
    "W1D2", "W1D2-Scramble", "W1D2-104", "W1D2-Dogenzaka", "W1D2-O-EAST", "W1D2-Boss",
    # W1D3
    "W1D3", "W1D3-Scramble I", "W1D3-104", "W1D3-Scramble II", "W1D3-Center", "W1D3-THH", "W1D3-Scramble 10:50",
    "W1D3-Clear",
    # W1D4
    "W1D4", "W1D4-THH", "W1D4-Center", "W1D4-Scramble", "W1D4-104", "W1D4-Dogenzaka", "W1D4-O-EAST", "W1D4-Hikarie",
    "W1D4-TOWER",
    # W1D5 Regions
    "W1D5", "W1D5-THH", "W1D5-Center I", "W1D5-Spain I", "W1D5-TOWER", "W1D5-Scramble",
    "W1D5-Hikarie", "W1D5-104", "W1D5-Dogenzaka", "W1D5-DonQuest", "W1D5-O-EAST", "W1D5-Center II",
    "W1D5-Spain II", "W1D5-Replay", "W1D5-Center 15:00", "W1D5-Center 11:00",
    "W1D5-TOWER 13:00", "W1D5-Spain 12:00", "W1D5-Boss", "W1D5-Fangirl", "W1D5-DistractAll",

    "W1D6",  # Currently just for goaling
    # Everything after this point is not fully implemented
    # "W1D7",
    # "W2D1",
    # "W2D2",
    # "W2D3",
    # "W2D4",
    # "W2D5",
    # "W2D6",
    # "W2D7",
    # "W3D1",
    # "W3D2",
    # "W3D3",
    # "W3D4",
    # "W3D5",
    # "W3D6",
    # "W3D7",
    # "W3D7'",
    # "W3D7''",
    # "W4D1",  # Another Day
]

EXPECTED_LEVEL_PER_DAy: dict[str, int] = {
    "W1D1": 2,
    "W1D2": 4,
    "W1D3": 7,
    "W1D4": 9,
    "W1D5": 14,
    "W1D6": 20,
    # "W1D7": 25,
    # "W2D1": 26,
    # "W2D2": 27,
    # "W2D3": 29,
    # "W2D4": 32,
    # "W2D5": 34,
    # "W2D6": 35,
    # "W2D7": 36,
    # "W3D1": 37,
    # "W3D2": 38,
    # "W3D3": 40,
    # "W3D4": 45,
    # "W3D5": 47,
    # "W3D6": 50,
    # "W3D7": 53,
    # "W4D1": 80,
}

DAY_REGION_ENTRANCES: list[tuple[str, str, Rule | None, Callable[[NEOTwewyWorld], bool | Toggle]]] = [
    ("W1D0", "W1D1", None, lambda world: True),
    # W1D1
    ("W1D1", "W1D1-Scramble", None, lambda world: True),
    ("W1D1-Scramble", "W1D1-Hikarie", None, lambda world: True),
    ("W1D1-Hikarie", "W1D2", HasGroup(NEOTwewyItemGroup.SECRET_REPORT.value, 1), lambda world: True),
    # W1D2
    ("W1D2", "W1D2-Scramble", None, lambda world: True),
    ("W1D2-Scramble", "W1D2-104", None, lambda world: True),
    ("W1D2-104", "W1D2-Dogenzaka", Has("Midaregami"), lambda world: world.options.noise_drops),
    ("W1D2-Dogenzaka", "W1D2-O-EAST", None, lambda world: True),
    ("W1D2-O-EAST", "W1D2-Boss", None, lambda world: True),
    ("W1D2-Boss", "W1D3", HasGroup(NEOTwewyItemGroup.SECRET_REPORT.value, 2), lambda world: True),
    # W1D3
    ("W1D3", "W1D3-Scramble I", None, lambda world: True),
    ("W1D3-Scramble I", "W1D3-104", None, lambda world: True),
    ("W1D3-104", "W1D3-Scramble II", None, lambda world: True),
    ("W1D3-Scramble II", "W1D3-Center", HasGroup(NEOTwewyItemGroup.JOLI_BECOT_THREADS.value, 1),
     lambda world: world.options.shops),
    ("W1D3-Center", "W1D3-THH", None, lambda world: True),
    ("W1D3-THH", "W1D3-Scramble 10:50", None, lambda world: True),
    ("W1D3-Scramble 10:50", "W1D3-Clear", None, lambda world: True),
    ("W1D3-Clear", "W1D4", HasGroup(NEOTwewyItemGroup.SECRET_REPORT.value, 3), lambda world: True),
    # W1D4
    ("W1D4", "W1D4-THH", None, lambda world: True),
    ("W1D4-THH", "W1D4-Center", None, lambda world: True),
    ("W1D4-Center", "W1D4-Scramble", None, lambda world: True),
    ("W1D4-Scramble", "W1D4-104", None, lambda world: True),
    ("W1D4-Scramble", "W1D4-Hikarie", None, lambda world: True),
    ("W1D4-Scramble", "W1D4-TOWER", None, lambda world: True),
    ("W1D4-104", "W1D4-Dogenzaka", None, lambda world: True),
    ("W1D4-104", "W1D4-O-EAST", None, lambda world: True),
    ("W1D4-TOWER", "W1D5", HasGroup(NEOTwewyItemGroup.SECRET_REPORT.value, 4), lambda world: True),
    # W1D5
    ("W1D5", "W1D5-THH", None, lambda world: True),
    ("W1D5-THH", "W1D5-Center I", None, lambda world: True),
    ("W1D5-Center I", "W1D5-Spain I", IMPRINT_RULES["Imprint Ryoji Good"],
     lambda world: world.options.imprint_keywords),
    ("W1D5-Spain I", "W1D5-TOWER", None, lambda world: True),
    ("W1D5-TOWER", "W1D5-Scramble", IMPRINT_RULES["Shut Guy Up"], lambda world: world.options.imprint_keywords),
    ("W1D5-Scramble", "W1D5-Fangirl", IMPRINT_RULES["Fangirl in Crisis"], lambda world: world.options.imprint_keywords),
    ("W1D5-Scramble", "W1D5-Hikarie", None, lambda world: True),
    ("W1D5-Scramble", "W1D5-104", None, lambda world: True),
    ("W1D5-104", "W1D5-Dogenzaka", None, lambda world: True),
    ("W1D5-Dogenzaka", "W1D5-DonQuest", Has(NEOTwewyEventItem.DON_QUEST_W1D4.value), lambda world: True),
    ("W1D5-104", "W1D5-O-EAST", None, lambda world: True),
    ("W1D5-Scramble", "W1D5-Center II", None, lambda world: True),
    ("W1D5-Center II", "W1D5-Spain II", None, lambda world: True),
    ("W1D5-Spain II", "W1D5-Replay", None, lambda world: True),
    ("W1D5-Replay", "W1D5-Center 15:00", None, lambda world: True),
    ("W1D5-Center 15:00", "W1D5-Center 11:00", None, lambda world: True),
    ("W1D5-Replay", "W1D5-TOWER 13:00", None, lambda world: True),
    ("W1D5-Replay", "W1D5-Spain 12:00", None, lambda world: True),
    ("W1D5-Replay", "W1D5-Boss", IMPRINT_RULES["Imprint Ryoji Bad"], lambda world: world.options.imprint_keywords),
    ("W1D5-Replay", "W1D5-DistractAll", And(IMPRINT_RULES["Imprint Buddy Rapids"], IMPRINT_RULES["13:00 Staff"]),
     lambda world: world.options.imprint_keywords),
    ("W1D5-Boss", "W1D6", HasGroup(NEOTwewyItemGroup.SECRET_REPORT.value, 5), lambda world: True),
]
# ---Generated Data Start


NOISE_REGIONS: list[str] = [
    "[Noise] Swing Shark", "[Noise] Fuya", "[Noise] Psyched Societist", "[Noise] Jelly Madchester",
    "[Noise] Mosh Grizzly", "[Noise] Decadraven", "[Noise] Drum 'n' Stinger (Boss)", "[Noise] Deep Rivers Societist",
    "[Noise] Go-go Beringei", "[Noise] Emo Puffer (Boss)", "[Noise] Garage Wolf", "[Noise] Dixiefrog",
    "[Noise] Break Stinger", ]

VIP_REGIONS: list[str] = [
    "Brand ConyxCony", "Brand Shepherd House", "Brand Tigre PUNKS", "Brand HOG FANG", "Brand garagara", "Brand RyuGu",
    "Brand Gatto Nero", "Brand Joli becot", "Brand NATURAL PUPPY", "Brand Top o' Topo", ]

# ---Generated Data End

NOISE_ENTRANCES: list[tuple[str, str, Rule | None, Callable[[NEOTwewyWorld], bool | Toggle]]] = [
    # W1D1
    ("W1D1-Scramble", "[Noise] Dixiefrog", None, lambda world: True),
    ("W1D1-Scramble", "[Noise] Decadraven", None, lambda world: True),
    ("W1D1-Scramble", "[Noise] Mosh Grizzly", None, lambda world: True),
    ("W1D1-Scramble", "[Noise] Drum 'n' Stinger (Boss)", None, lambda world: True),
    # W1D2
    ("W1D2-Scramble", "[Noise] Dixiefrog", None, lambda world: True),
    ("W1D2-Scramble", "[Noise] Decadraven", None, lambda world: True),
    ("W1D2-Scramble", "[Noise] Mosh Grizzly", None, lambda world: True),
    ("W1D2-104", "[Noise] Jelly Madchester", None, lambda world: True),
    ("W1D2-Boss", "[Noise] Go-go Beringei", None, lambda world: True),
    # W1D3
    ("W1D3-Scramble I", "[Noise] Dixiefrog", None, lambda world: True),
    ("W1D3-Scramble I", "[Noise] Decadraven", None, lambda world: True),
    ("W1D3-Scramble I", "[Noise] Mosh Grizzly", None, lambda world: True),
    ("W1D3-Scramble I", "[Noise] Jelly Madchester", None, lambda world: True),
    ("W1D3-Scramble I", "[Noise] Garage Wolf", None, lambda world: True),
    ("W1D3-Scramble 10:50", "[Noise] Deep Rivers Societist", None, lambda world: True),
    # W1D4
    ("W1D4-THH", "[Noise] Dixiefrog", None, lambda world: True),
    ("W1D4-THH", "[Noise] Decadraven", None, lambda world: True),
    ("W1D4-THH", "[Noise] Mosh Grizzly", None, lambda world: True),
    ("W1D4-THH", "[Noise] Jelly Madchester", None, lambda world: True),
    ("W1D4-THH", "[Noise] Garage Wolf", None, lambda world: True),
    ("W1D4-Center", "[Noise] Swing Shark", None, lambda world: True),
    ("W1D4-TOWER", "[Noise] Emo Puffer (Boss)", None, lambda world: True),
    # W1D5
    ("W1D5-THH", "[Noise] Dixiefrog", None, lambda world: True),
    ("W1D5-THH", "[Noise] Decadraven", None, lambda world: True),
    ("W1D5-THH", "[Noise] Mosh Grizzly", None, lambda world: True),
    ("W1D5-THH", "[Noise] Jelly Madchester", None, lambda world: True),
    ("W1D5-THH", "[Noise] Garage Wolf", None, lambda world: True),
    ("W1D5-Center I", "[Noise] Swing Shark", None, lambda world: True),
    ("W1D5-Spain I", "[Noise] Break Stinger", None, lambda world: True),
    ("W1D5-Spain 12:00", "[Noise] Psyched Societist", None, lambda world: True),
    ("W1D5-Boss", "[Noise] Psyched Societist", None, lambda world: True),
    ("W1D5-Boss", "[Noise] Fuya", None, lambda world: True),

]

VIP_ENTRANCES: list[tuple[str, str, Rule | None, Callable[[NEOTwewyWorld], bool | Toggle]]] = [
    # W1D3
    ("W1D3-104", "Brand Joli becot", None, lambda world: True),
    ("W1D3-104", "Brand Gatto Nero", None, lambda world: True),
    ("W1D3-104", "Brand Top o' Topo", None, lambda world: True),
    ("W1D3-Center", "Brand Shepherd House", None, lambda world: True),
    ("W1D3-Center", "Brand HOG FANG", None, lambda world: True),
    # W1D4
    ("W1D4-Center", "Brand Shepherd House", None, lambda world: True),
    ("W1D4-Center", "Brand HOG FANG", None, lambda world: True),
    ("W1D4-104", "Brand Joli becot", None, lambda world: True),
    ("W1D4-104", "Brand Gatto Nero", None, lambda world: True),
    ("W1D4-104", "Brand Top o' Topo", None, lambda world: True),
    ("W1D4-Hikarie", "Brand RyuGu", None, lambda world: True),
    ("W1D4-O-EAST", "Brand Tigre PUNKS", None, lambda world: True),
    ("W1D4-O-EAST", "Brand ConyxCony", None, lambda world: True),
    ("W1D4-TOWER", "Brand garagara", None, lambda world: True),
    # W1D5
    ("W1D5-Center I", "Brand Shepherd House", None, lambda world: True),
    ("W1D5-Center I", "Brand HOG FANG", None, lambda world: True),
    ("W1D5-Spain I", "Brand Joli becot", None, lambda world: True),
    ("W1D5-Spain I", "Brand NATURAL PUPPY", None, lambda world: True),
    ("W1D5-TOWER", "Brand garagara", None, lambda world: True),
    ("W1D5-104", "Brand Gatto Nero", None, lambda world: True),
    ("W1D5-104", "Brand Top o' Topo", None, lambda world: True),
    ("W1D5-Hikarie", "Brand RyuGu", None, lambda world: True),
    ("W1D5-O-EAST", "Brand Tigre PUNKS", None, lambda world: True),
    ("W1D5-O-EAST", "Brand ConyxCony", None, lambda world: True),
]

# Combinations
REGION_NAMES: list[str] = DAY_REGIONS + NOISE_REGIONS + VIP_REGIONS
REGION_ENTRANCES: list[tuple[str, str, Rule | None, Callable[
    [NEOTwewyWorld], bool | Toggle]]] = DAY_REGION_ENTRANCES + NOISE_ENTRANCES + VIP_ENTRANCES
