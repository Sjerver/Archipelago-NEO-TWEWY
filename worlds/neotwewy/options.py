from __future__ import annotations

from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle


class IncludeShops(Toggle):
    """
    Includes shop item as locations.
    This also includes the following progress requirements:
    - Wall Reaper on W1D3 guarding Center Street from Scramble Crossing requiring 1 Joli Bécot branded thread.
    """

    display_name = "Include Shops"


class Dive(Toggle):
    """
    Includes dive rank rewards as locations.
    """

    display_name = "Dive"


class NoiseDrops(Toggle):
    """
    Includes drops from noise as locations.
    This also includes the following progress requirements:
    - Wall Reaper on W1D2 guarding Dogenzaka from 104 requiring Midaregami.
    """

    display_name = "Noise Drops"


class MinimumDropRateForLogic(Range):
    """
    The minimum drop rate in % a drop needs to be able to reach after modifiers to be considered in logic.
    The following things affect drop rate:
    - Furthest day reached & expected level reduction bonus (+ level - 1)
    - Skill Plentiful Pins (up to x1.2 to level reduction bonus)
    - Skill Chain Extender (up to x20)
    - Killer Remix (x3)
    - Threads with drop rate increasing abilities while having access to
    an efficient source of style [Muscat Grape Crêpe or Air in Can]
    """

    display_name = "Minimum achievable Drop Rate required for Drop to be in Logic"
    range_start = 0
    range_end = 100
    default = 30


class DeprioritizeNonChainable(Toggle):
    """
    Deprioritize drops of noise that cannot be chained, so they do not contain progression items.
    This affects mostly bosses unless the "Bossy Noise" skill is randomized.
    """

    display_name = "Deprioritize Non-Chainable Drops"


class PreventOutOfLogicDrops(Toggle):
    """
    This prevent noise drops that are considered out of logic to occur.
    A common example would be: the EASY drop of a noise can occur even though EASY is not unlocked by failing the rng
    roll for the NORMAL drop but succeeding the one for the EASY drop.
    This option would prevent this from happening.
    """

    display_name = "Prevent out-of-logic Noise Drops"


class PigDrops(Toggle):
    """
    Includes drops from pigs as locations.
    This also includes the following logic requirements:
    - Pig Carols require pins of the corresponding affinity.
    """

    display_name = "Pig Drops"


class DLCOptions(Choice):
    """
    Decide how to handle the "Legendary Threads Set" and the "Reapers' Game Survival Set".
    This setting can add 7 seven locations.
    - vanilla: Keep them as they are normally.
    - disable: Sets will not be given out when starting a new game.
    - randomize: Randomize the sets as locations and include their items in the item pool.
    - randomize_without_content: Randomize the sets as locations and do not include their items in the item pool.
    """

    display_name = "DLC Options"

    option_vanilla = 0
    option_disable = 1
    option_randomize = 2
    option_randomize_without_content = 3

    default = option_vanilla


class Soundsurf(Toggle):
    """
    Choose whether to start with Soundsurf unlocked.
    """

    display_name = "Start with Soundsurf"


class SNS(Toggle):
    """
    Adds the unlocking of characters for the social network as locations and items.

    The following logic depends on them:
    - Follow-up quests require the SNS Node from the previous quest.
    Example: "Don You Forget About Me" on W1D5 requires  "SNS Node: Kohei Toyohashi".
    - The restaurant SPICY CURRY DON requires SNS Node: Yoko Norimoto
    """

    display_name = "Randomize Social Network Nodes"


class Skills(Toggle):
    """
    Adds the skills from the social network as items and their unlocks as locations.
    """

    display_name = "Randomize Social Network Skills"


class FPCost(Choice):
    """
    Per design of this AP world, purchasing a skill in the social network no longer reduces FP, and FP is only required
    to unlock the option to "purchase" a skill.
    You choose to leave the FP costs of nodes as is, make them add up cumulatively in order of avaialability or randomize
    the cost for each node.
    No skill will ever cost more than the total amount of FP available.
    """

    display_name = "FP Cost"

    option_vanilla = 0
    option_cumulative = 1
    option_randomize = 2

    default = option_vanilla


class ImprintKeywords(Toggle):
    """
    Adds keywords needed for imprinting as items and their unlocks as locations.
    """

    display_name = "Randomize imprinting keywords"


class ScrambleSlam(Toggle):
    """
    Randomizes the point rewards for Scramble Slams.
    """

    display_name = "Randomize Scramble Slam rewards"


class ScramblePoints(Range):
    """
    Percentage of the original point requirement needed to obtain Scramble Slam rewards.
    Required points are always rounded to the nearest 100.

    Default value is 15 for 15% which results in the following ranges:
    W1D6: 60,000 -> 9,000 points required for all rewards

    As high values are impossible to achieve, locations above 25,000 points will never contain an important item.
    """

    display_name = "Scramble Slam Points Reduction"
    range_start = 1
    range_end = 40
    default = 15


class PlayerCharacters(Toggle):
    """
    Randomizes player characters.
    Minamimoto leaving the party is treated as an additional location, but he will not be able to leave the party.

    Logic assumes the following:
    - A day is in logic once you have as many characters as you usually would -1
    - A Scramble Slam day is in logic once you have as many characters as you usually would
    - Bosses and what comes after them are in logic once you have at leat 2 characters
    """
    display_name = "Randomize Player Characters"


class CutsceneSkipSpeed(Range):
    """
    The speed multiplier applied to cutscenes and overworld dialog.
    10x is the default value the game applies normally.
    """

    display_name = "Cutscene Skip Speed"
    range_start = 10
    range_end = 100
    default = 10


class ShopHint(Toggle):
    """
    Send out a hint when viewing a shop item for the first time.
    """

    display_name = "Shop Hints"


class SkillHint(Toggle):
    """
    Send out a hint when viewing a social nodes skill for the first time.
    """

    display_name = "Skill Location Hints"


class SecretReportHints(Toggle):
    """
    Sends out a hint for a secret report once per day when beating a day without the
    required amount of secret reports to progress.
    """

    display_name = "Secret Report Hints"


@dataclass
class NEOTwewyOptions(PerGameCommonOptions):
    shops: IncludeShops
    dive: Dive
    noise_drops: NoiseDrops
    min_drop_rate: MinimumDropRateForLogic
    deprioritize_non_chain: DeprioritizeNonChainable
    prevent_out_of_logic: PreventOutOfLogicDrops
    pig_drops: PigDrops
    dlc_options: DLCOptions
    soundsurf: Soundsurf
    sns: SNS
    cutscene_skip_speed: CutsceneSkipSpeed
    skills: Skills
    fp_cost: FPCost
    shop_hints: ShopHint
    skill_hints: SkillHint
    secret_report_hints: SecretReportHints
    imprint_keywords: ImprintKeywords
    scramble_slam: ScrambleSlam
    scramble_points: ScramblePoints
    player_characters: PlayerCharacters


option_groups = [
    OptionGroup(
        "General Gameplay Options",
        [IncludeShops, Dive, PigDrops, DLCOptions, ImprintKeywords, PlayerCharacters]
    ),
    OptionGroup(
        "Noise Options", [NoiseDrops, MinimumDropRateForLogic, DeprioritizeNonChainable, PreventOutOfLogicDrops]
    ),
    OptionGroup(
        "Social Network / Skill Options", [SNS, Skills, FPCost]
    ),
    OptionGroup(
        "Scramble Slam Options", [ScrambleSlam, ScramblePoints]
    ),
    OptionGroup(
        "Hint Options", [ShopHint, SkillHint, SecretReportHints]
    ),
    OptionGroup("Quality of Life", [Soundsurf, CutsceneSkipSpeed]
                ),
]
