from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Location, LocationProgressType
from . import items
from .location_data import LOCATION_DATA, LOCATION_INCLUSION, NEOTwewyLocationType, EVENTS

if TYPE_CHECKING:
    from .world import NEOTwewyWorld

LOCATION_NAME_TO_ID = {location_name: location_data.id for location_name, location_data in LOCATION_DATA.items()}


class NEOTwewyLocation(Location):
    game = "NEO: The World Ends with You"


def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}


def create_all_locations(world: NEOTwewyWorld) -> None:
    create_regular_locations(world)
    create_events(world)


def create_regular_locations(world: NEOTwewyWorld) -> None:
    for location, location_data in LOCATION_DATA.items():

        lock = location_data.lock | (location_data.location_type == location_data.location_type.Dive)

        if not LOCATION_INCLUSION[location_data.location_type](world) and not lock:
            continue
        if lock and not LOCATION_INCLUSION[location_data.location_type](world):
            # items.create_item_in_locked_location(world, location_data.og_item, location)
            world_region = world.get_region(location_data.region)
            world_region.add_event(location, location_data.og_item, location_type=NEOTwewyLocation,
                                   item_type=items.NEOTwewyItem)
            continue

        # Add the location
        world.get_region(location_data.region).add_locations(
            get_location_names_with_ids([location]), NEOTwewyLocation
        )

        # Exclude non chainable noise
        if (
                world.options.deprioritize_non_chain
                and location_data.location_type == NEOTwewyLocationType.NoiseDrop
                and (not location_data.chainable or location_data.blue_noise)  # TODO: Bossy noise check
        ) or (
                location_data.location_type == NEOTwewyLocationType.ScrambleSlam and world.options.scramble_points * location_data.fp_cost > 25_000):
            world.get_location(location).progress_type = LocationProgressType.EXCLUDED


def create_events(world: NEOTwewyWorld) -> None:
    for region, location, item in EVENTS:
        world_region = world.get_region(region)
        world_region.add_event(location, item, location_type=NEOTwewyLocation, item_type=items.NEOTwewyItem)
