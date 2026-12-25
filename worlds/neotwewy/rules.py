from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Location, Entrance
from rule_builder.rules import Has, Rule, True_
from .custom_rules.has_fp import HasFP
from .location_data import LOCATION_DATA, NEOTwewyLocationType, NEOTwewyEventItem
from .region_data import REGION_NAMES, REGION_ENTRANCES
from .rule_data import EVENT_RULES, LOCATION_RULES

if TYPE_CHECKING:
    from .world import NEOTwewyWorld


def set_all_rules(world: NEOTwewyWorld) -> None:
    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)


def set_all_entrance_rules(world: NEOTwewyWorld) -> None:
    entrance_collection: dict[Entrance, Rule] = {}

    for start, end, rule, condition in REGION_ENTRANCES:
        if condition(world) and rule is not None:
            entrance = world.get_entrance(f"{start} to {end}")
            if entrance in entrance_collection:
                entrance_collection[entrance] = entrance_collection[entrance] & rule
            else:
                entrance_collection[entrance] = rule

    for entrance, rule in entrance_collection.items():
        # print(f"{entrance}: {rule}")
        world.entrance_rules[entrance.name] = rule
        world.set_rule(entrance, rule)


def set_all_location_rules(world: NEOTwewyWorld) -> None:
    location_rule_collection: dict[Location, Rule] = {}

    def combine_location_rules(collection_new: dict[Location, Rule]) -> None:
        for location, rule in collection_new.items():
            if location in location_rule_collection:
                location_rule_collection[location] = location_rule_collection[location] & rule
            else:
                location_rule_collection[location] = rule

    combine_location_rules(set_skill_fp_rules(world))
    combine_location_rules(set_event_location_rules(world))

    # iterate world.get_locations() and check against rule dicts
    for world_location in world.get_locations():
        # if world_location.is_event:
        #     continue
        if world_location.name in LOCATION_RULES:
            rules = LOCATION_RULES[world_location.name]
            for neo_rule in rules:
                rule = neo_rule.rule
                if neo_rule.condition(world) and rule is not None:
                    combine_location_rules({world_location: rule})

    if getattr(world.multiworld, "generation_is_fake", False) and "fp_costs" not in world.slot_data_UT:
        # UT initial gen do nothing
        pass
    else:
        for location, rule in location_rule_collection.items():
            # print(f"{location}: {rule}")
            world.set_rule(location, rule)


def set_completion_condition(world: NEOTwewyWorld) -> None:
    world.set_completion_rule(Has(NEOTwewyEventItem.VICTORY.value))


def set_event_location_rules(world: NEOTwewyWorld) -> dict[Location, Rule]:
    location_rule_collection: dict[Location, Rule] = {}
    for event, rule in EVENT_RULES:
        loc = world.get_location(event)
        location_rule_collection[loc] = rule
    return location_rule_collection


def set_skill_fp_rules(world: NEOTwewyWorld) -> dict[Location, Rule]:
    location_rule_collection: dict[Location, Rule] = {}
    if getattr(world.multiworld, "generation_is_fake", False) and "fp_costs" not in world.slot_data_UT:
        # print("Early rule skill stop")
        return location_rule_collection
    items = world.multiworld.itempool
    our_items = [item for item in items if item.player == world.player]

    five = [5 for i in our_items if i.name == "5 FP"]
    four = [4 for i in our_items if i.name == "4 FP"]
    three = [3 for i in our_items if i.name == "3 FP"]
    two = [2 for i in our_items if i.name == "2 FP"]
    one = [1 for i in our_items if i.name == "FP"]

    available_fp = sum(five) + sum(four) + sum(three) + sum(two) + sum(one)
    total_cost = 0
    current_total_cost = 0

    skill_locations: list[Location] = []
    for location, location_data in LOCATION_DATA.items():
        if location_data.location_type == NEOTwewyLocationType.Skill:
            loc = world.get_location(location)
            skill_locations.append(loc)
            total_cost += location_data.fp_cost

    fp_limit = min(available_fp, total_cost)
    if world.options.fp_cost == world.options.fp_cost.option_cumulative:
        skill_locations = sorted(skill_locations, key=lambda x: REGION_NAMES.index(LOCATION_DATA[x.name].region))
    elif world.options.fp_cost == world.options.fp_cost.option_randomize:
        world.random.shuffle(skill_locations)

    fp_random = []
    current_fp_limit = min(available_fp, total_cost) - 1
    for _ in skill_locations:
        fp = world.random.randint(1, current_fp_limit)
        current_fp_limit = max(1, current_fp_limit - fp)
        if current_fp_limit == 1:
            current_fp_limit = min(available_fp, total_cost) - 1
        fp_random.append(fp)

    for index, location in enumerate(skill_locations):
        name = location.name
        data = LOCATION_DATA[name]

        fp_rule = True_()
        if world.options.fp_cost.value == world.options.fp_cost.option_cumulative:
            current_total_cost = min(current_total_cost + data.fp_cost, fp_limit)
            fp_rule = HasFP(current_total_cost)
            world.new_fp_costs[data.id] = current_total_cost
        elif world.options.fp_cost.value == world.options.fp_cost.option_randomize:
            # UT Logic for skill rules
            if getattr(world.multiworld, "generation_is_fake", False) and "fp_costs" in world.slot_data_UT:
                if location.is_event:
                    address = LOCATION_DATA[location.name].id
                else:
                    address = location.address
                fp_cost = world.slot_data_UT["fp_costs"][address]
            else:
                fp_cost = fp_random[index]
            fp_rule = HasFP(fp_cost)
            world.new_fp_costs[data.id] = fp_cost
        elif world.options.fp_cost.value == world.options.fp_cost.option_vanilla:
            fp_rule = HasFP(data.fp_cost)
        location_rule_collection[location] = fp_rule
    return location_rule_collection
