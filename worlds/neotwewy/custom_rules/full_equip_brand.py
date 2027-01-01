from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, override

from BaseClasses import CollectionState
from NetUtils import JSONMessagePart
from rule_builder.field_resolvers import resolve_field
from rule_builder.rules import Rule, TWorld
from worlds.neotwewy.item_data import ITEM_GROUPS, ITEM_DATA, ThreadSlot

if TYPE_CHECKING:
    from worlds.neotwewy.world import NEOTwewyWorld


@dataclass()
class AllSlotsBrand(Rule["NEOTwewyWorld"], game="NEO: The World Ends with You"):
    brand: str

    @override
    def _instantiate(self, world: TWorld) -> Rule.Resolved:
        brand = resolve_field(self.brand, world, str)
        return self.Resolved(brand, player=world.player, caching_enabled=True)

    @override
    def __str__(self) -> str:
        brand = f", brand={self.brand}"
        return f"{self.__class__.__name__}({brand})"

    class Resolved(Rule.Resolved):
        brand: str

        @override
        def _evaluate(self, state: CollectionState) -> bool:
            categorized: dict[ThreadSlot, list[str]] = self.categorize()

            head = any(item for item in categorized[ThreadSlot.Head] if state.has(item, self.player))
            tops = any(item for item in categorized[ThreadSlot.Tops] if state.has(item, self.player))
            bottoms = any(item for item in categorized[ThreadSlot.Bottoms] if state.has(item, self.player))
            shoes = any(item for item in categorized[ThreadSlot.Shoes] if state.has(item, self.player))
            accessory = any(item for item in categorized[ThreadSlot.Accessory] if state.has(item, self.player))
            return head and tops and bottoms and shoes and accessory

        def categorize(self) -> dict[ThreadSlot, list[str]]:
            categorized: dict[ThreadSlot, list[str]] = {}
            categorized[ThreadSlot.Head] = []
            categorized[ThreadSlot.Tops] = []
            categorized[ThreadSlot.Bottoms] = []
            categorized[ThreadSlot.Shoes] = []
            categorized[ThreadSlot.Accessory] = []
            # TODO: It is hard too figure out if we meet the condition
            for item in ITEM_GROUPS[self.brand + " Thread"]:
                slot = ITEM_DATA[item].thread_slot
                if slot == ThreadSlot.Head:
                    categorized[ThreadSlot.Head].append(item)
                if slot == ThreadSlot.Tops or slot == ThreadSlot.TopsAndBottoms:
                    categorized[ThreadSlot.Tops].append(item)
                if slot == ThreadSlot.Bottoms or slot == ThreadSlot.TopsAndBottoms:
                    categorized[ThreadSlot.Bottoms].append(item)
                if slot == ThreadSlot.Shoes:
                    categorized[ThreadSlot.Shoes].append(item)
                if slot == ThreadSlot.Accessory:
                    categorized[ThreadSlot.Accessory].append(item)
            return categorized

        @override
        def item_dependencies(self) -> dict[str, set[int]]:
            required_items = ITEM_GROUPS[self.brand + " Thread"]
            return {i: {id(self)} for i in required_items}

        @override
        def explain_json(self, state: CollectionState | None = None) -> list[JSONMessagePart]:
            messages: list[JSONMessagePart] = []
            categorized: dict[ThreadSlot, list[str]] = self.categorize()
            if state is None:
                messages = [
                    {"type": "text", "text": "Wear all slots  "},
                    {"type": "color", "color": "cyan", "text": self.brand},
                    {"type": "text", "text": " ("},
                ]
                for slot, items in categorized.items():
                    slot_str: str = ""
                    if slot == ThreadSlot.Head:
                        slot_str = "Headgear"
                    elif slot == ThreadSlot.Tops:
                        slot_str = "Tops"
                    elif slot == ThreadSlot.Bottoms:
                        slot_str = "Bottoms"
                    elif slot == ThreadSlot.Shoes:
                        slot_str = "Shoes"
                    elif slot == ThreadSlot.Accessory:
                        slot_str = "Accessory"
                    messages.append({"type": "text", "text": f"{slot_str} ("})
                    for i, item in enumerate(items):
                        if i > 0:
                            messages.append({"type": "text", "text": ", "})
                        messages.append({"type": "item_name", "flags": 0b001, "text": item, "player": self.player})
                    messages.append({"type": "text", "text": ")"})
                    messages.append({"type": "text", "text": ")"})
                return messages

            found_total = {}
            missing_total = {}

            for slot, items in categorized.items():
                slot_str: str = ""
                if slot == ThreadSlot.Head:
                    slot_str = "Headgear"
                elif slot == ThreadSlot.Tops:
                    slot_str = "Tops"
                elif slot == ThreadSlot.Bottoms:
                    slot_str = "Bottoms"
                elif slot == ThreadSlot.Shoes:
                    slot_str = "Shoes"
                elif slot == ThreadSlot.Accessory:
                    slot_str = "Accessory"
                # messages.append({"type": "item_name", "color": "salmon", "text": slot_str})
                # messages.append({"type": "text", "text": ": "})
                found = [item for item in items if state.has(item, self.player)]
                missing = [item for item in items if item not in found]
                found_total[slot_str] = found
                missing_total[slot_str] = missing

            total_color = "salmon"
            if all(len(item) > 0 for item in found_total.values()):
                total_color = "green"

            messages = [{"type": "color", "color": f"{total_color}", "text": "Wear all slots  "},
                        {"type": "color", "color": "cyan", "text": self.brand}, {"type": "text", "text": " ("},
                        ]

            if any(len(item) > 0 for item in found_total.values()):
                messages.append({"type": "text", "text": "Found: "})

                for slot, found in found_total.items():
                    if found:
                        messages.append({"type": "item_name", "color": "salmon", "text": slot})
                        messages.append({"type": "text", "text": "( "})
                        for i, item in enumerate(found):
                            if i > 0:
                                messages.append({"type": "text", "text": ", "})
                            messages.append({"type": "color", "color": "green", "text": item})
                        messages.append({"type": "text", "text": "),"})

            if any(len(item) > 0 for item in missing_total.values()):
                messages.append({"type": "text", "text": "Missing: "})
                for slot, missing in missing_total.items():
                    if missing:
                        messages.append({"type": "item_name", "color": "salmon", "text": slot})
                        messages.append({"type": "text", "text": "( "})

                        for i, item in enumerate(missing):
                            if i > 0:
                                messages.append({"type": "text", "text": ", "})
                            messages.append({"type": "color", "color": "salmon", "text": item})
                        messages.append({"type": "text", "text": "),"})

            messages.append({"type": "text", "text": ")"})
            return messages

        @override
        def explain_str(self, state: CollectionState | None = None) -> str:
            if state is None:
                return str(self)
            categorized: dict[ThreadSlot, list[str]] = self.categorize()

            found_total = {}
            missing_total = {}
            for slot, items in categorized.items():
                slot_str: str = ""
                if slot == ThreadSlot.Head:
                    slot_str = "Headgear"
                elif slot == ThreadSlot.Tops:
                    slot_str = "Tops"
                elif slot == ThreadSlot.Bottoms:
                    slot_str = "Bottoms"
                elif slot == ThreadSlot.Shoes:
                    slot_str = "Shoes"
                elif slot == ThreadSlot.Accessory:
                    slot_str = "Accessory"
                found = [item for item in items if state.has(item, self.player)]
                missing = [item for item in items if item not in found]
                found_total[slot_str] = found
                missing_total[slot_str] = missing

            found_strs = []
            any_found = any(len(item) > 0 for item in found_total.values())
            for slot, found in found_total.items():
                found_strs.append(f"{slot}: {', '.join(found)}" if found else "")
            found_str = "Found: , ".join(found_strs) if any_found else ""

            missing_strs = []
            any_missing = any(len(item) > 0 for item in missing_total.values())
            for slot, missing in missing_total.items():
                missing_strs.append(f"{slot}: {', '.join(missing)}" if missing else "")
            missing_str = "Missing: , ".join(missing_strs) if any_missing else ""

            infix = "; " if any_found and any_missing else ""
            prefix = "Wear all slots" if self(state) else "Cannot wear all slots"
            brand = f" {self.brand}"

            return f"{prefix} {brand} ({found_str}{infix}{missing_str}))"

        @override
        def __str__(self) -> str:
            return f"Can wear all slots {self.brand}"
