from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Region
from .region_data import REGION_NAMES, REGION_ENTRANCES

if TYPE_CHECKING:
    from .world import NEOTwewyWorld


def create_and_connect_regions(world: NEOTwewyWorld) -> None:
    create_all_regions(world)
    connect_regions(world)


def create_all_regions(world: NEOTwewyWorld) -> None:
    regions = [Region(name, world.player, world.multiworld) for name in REGION_NAMES]
    world.multiworld.regions += regions


def connect_regions(world: NEOTwewyWorld) -> None:
    entrance_names = set()
    for start, end, rule, condition in REGION_ENTRANCES:
        if f"{start} to {end}" not in entrance_names:
            entrance_names.add(f"{start} to {end}")
            world.get_region(start).connect(world.get_region(end), f"{start} to {end}")
