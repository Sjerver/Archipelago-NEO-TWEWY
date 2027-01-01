from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, NamedTuple, override

from BaseClasses import CollectionState
from NetUtils import JSONMessagePart
from rule_builder.field_resolvers import resolve_field
from rule_builder.rules import Rule, TWorld
from worlds.neotwewy.item_data import ITEM_GROUPS, ITEM_DATA
from worlds.neotwewy.location_data import PROGRESSIVE_ELEMENTS

if TYPE_CHECKING:
    from worlds.neotwewy.world import NEOTwewyWorld


class EquipStatus(NamedTuple):
    has: bool
    is_uber: bool
    uber_unlocked: bool

    def __bool__(self):
        return ((self.is_uber and self.uber_unlocked) or not self.is_uber) and self.has

    def get_status(self) -> str:
        if self.has:
            if self.is_uber and self.uber_unlocked:
                return "Found"
            elif self.is_uber:
                return "Uber"
            else:
                return "Found"
        return "Missing"


@dataclass()
class CanEquipElementalPin(Rule["NEOTwewyWorld"], game="NEO: The World Ends with You"):
    element: str

    @override
    def _instantiate(self, world: TWorld) -> Rule.Resolved:
        element = resolve_field(self.element, world, str)
        return self.Resolved(element, player=world.player, caching_enabled=True)

    @override
    def __str__(self) -> str:
        element = f", element={self.element}"
        return f"{self.__class__.__name__}({element})"

    class Resolved(Rule.Resolved):
        element: str

        @override
        def _evaluate(self, state: CollectionState) -> bool:
            equippable_pins = [item for item, status in self.determine_pin_equip_status(state).items() if status]
            return len(equippable_pins) > 0

        def determine_pin_equip_status(self, state: CollectionState) -> dict[str, EquipStatus]:
            pin_status: dict[str, EquipStatus] = {}
            uber_unlocked = False
            if state.prog_items[self.player]["Uber Pin Unlock"] > 0:
                uber_unlocked = True
            for item in ITEM_GROUPS[self.element]:
                is_uber = False
                can_equip = False
                if state.prog_items[self.player][item] > 0:
                    can_equip = True
                if ITEM_DATA[item].uber_pin:
                    is_uber = True

                pin_status[item] = EquipStatus(can_equip, is_uber, uber_unlocked)
            return pin_status

        @override
        def item_dependencies(self) -> dict[str, set[int]]:
            required_items = ["Uber Pin Unlock"]
            for e in PROGRESSIVE_ELEMENTS:
                required_items.extend(ITEM_GROUPS[e])
            return {i: {id(self)} for i in required_items}

        @override
        def explain_json(self, state: CollectionState | None = None) -> list[JSONMessagePart]:
            messages: list[JSONMessagePart] = []
            if state is None:
                equippable_pins: list[str] = [item for item in ITEM_GROUPS[self.element]]
                messages = [
                    {"type": "text", "text": "Can equip pin of element "},
                    {"type": "color", "color": "cyan", "text": self.element},
                    {"type": "text", "text": " ("},
                ]
                for i, item in enumerate(equippable_pins):
                    if i > 0:
                        messages.append({"type": "text", "text": ", "})
                    messages.append({"type": "item_name", "flags": 0b001, "text": item, "player": self.player})
                messages.append({"type": "text", "text": ")"})
                return messages
            pin_status: dict[str, EquipStatus] = self.determine_pin_equip_status(state)

            # for item, status in pin_status.items():
            #     print(f"{item}: has {status.has} | is_uber {status.is_uber} | unlock {status.uber_unlocked} => {status.get_status()}")

            uber = "Uber Pin Unlock"
            uber_required = [item for item, status in pin_status.items() if status.get_status() == "Uber"]
            found = [item for item, status in pin_status.items() if status.get_status() == "Found"]
            missing = [item for item, status in pin_status.items() if status.get_status() == "Missing"]
            messages = [
                {"type": "text", "text": "Can " if found else "Cannot "},
                {"type": "text", "text": "equip pin of element "},
                {"type": "color", "color": "cyan", "text": self.element},
                {"type": "text", "text": " ("},
            ]

            if uber_required:
                messages.append({"type": "text", "text": "Require "})
                messages.append({"type": "item_name", "color": "salmon", "text": uber})
                messages.append({"type": "text", "text": "to equip: "})
                for i, item in enumerate(uber_required):
                    if i > 0:
                        messages.append({"type": "text", "text": ", "})
                    messages.append({"type": "color", "color": "green", "text": item})
                    messages.append({"type": "text", "text": " "})
                if missing:
                    messages.append({"type": "text", "text": "; "})

            if found:
                messages.append({"type": "text", "text": "Found: "})
                for i, item in enumerate(found):
                    if i > 0:
                        messages.append({"type": "text", "text": ", "})
                    messages.append({"type": "color", "color": "green", "text": item})
                if missing:
                    messages.append({"type": "text", "text": "; "})

            if missing:
                messages.append({"type": "text", "text": "Missing: "})
                for i, item in enumerate(missing):
                    if i > 0:
                        messages.append({"type": "text", "text": ", "})
                    messages.append({"type": "color", "color": "salmon", "text": item})
            messages.append({"type": "text", "text": ")"})
            return messages

        @override
        def explain_str(self, state: CollectionState | None = None) -> str:
            if state is None:
                return str(self)
            pin_status: dict[str, EquipStatus] = self.determine_pin_equip_status(state)

            uber = "Uber Pin Unlock"
            uber_required = [item for item, status in pin_status.items() if status.get_status() == "Uber"]
            found = [item for item, status in pin_status.items() if status.get_status() == "Found"]
            missing = [item for item, status in pin_status.items() if status.get_status() == "Missing"]

            prefix = "Can" if self(state) else "Cannot"
            element = f"equip pin of element {self.element}"
            uber_str = f"Require {uber} to equip: {', '.join(uber_required)}" if uber_required else ""
            found_str = f"Found: {', '.join(found)}" if found else ""
            missing_str = f"Missing: {', '.join(missing)}" if missing else ""
            infix = "; " if found and missing else ""
            return f"{prefix} {element} ({uber_str}{infix}{found_str}{infix}{missing_str})"

        @override
        def __str__(self) -> str:
            return f"Can equip pin of element {self.element}"
