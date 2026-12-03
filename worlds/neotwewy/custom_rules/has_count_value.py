from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING
from typing import override

from BaseClasses import CollectionState
from NetUtils import JSONMessagePart
from rule_builder.field_resolvers import resolve_field
from rule_builder.rules import Rule
from worlds.neotwewy.item_data import ITEM_DATA, ITEM_GROUPS, NEOTwewyItemGroup

if TYPE_CHECKING:
    from worlds.neotwewy.world import NEOTwewyWorld


@dataclass()
class HasCountValue(Rule["NEOTwewyWorld"], game="NEO: The World Ends with You"):
    item_name: str
    """Item name"""
    count: int = 1
    """Count required of this item name fpor this rule to return true"""

    @override
    def _instantiate(self, world: NEOTwewyWorld) -> Rule.Resolved:
        item_name = resolve_field(self.item_name, world, str)
        count = resolve_field(self.count, world, int)
        return self.Resolved(item_name, count, player=world.player, caching_enabled=True)

    @override
    def __str__(self) -> str:
        item_name = f", item_name={self.item_name}"
        count = f", count={self.count}"
        return f"{self.__class__.__name__}({item_name}{count})"

    class Resolved(Rule.Resolved):
        item_name: str
        count: int = 1

        @override
        def _evaluate(self, state: CollectionState) -> bool:
            inventory = state.prog_items[self.player]

            required_items = []
            required_items.extend(
                item for item, item_data in ITEM_DATA.items() if item_data.count > 0
            )
            required_items.extend(ITEM_GROUPS[NEOTwewyItemGroup.RARE_METAL.value])

            required_items = [item for item in required_items if self.item_name in item]

            item_counts = {item: item_data.count for item, item_data in ITEM_DATA.items() if item in required_items}

            total_count = 0
            for item, count in item_counts.items():
                total_count += inventory[item] * count

            return total_count >= self.count

        @override
        def item_dependencies(self) -> dict[str, set[int]]:
            # this function is only required if you have caching enabled
            required_items = []
            required_items.extend(
                item for item, item_data in ITEM_DATA.items() if item_data.count > 0
            )
            required_items.extend(ITEM_GROUPS[NEOTwewyItemGroup.RARE_METAL.value])
            return {i: {id(self)} for i in required_items}

        @override
        def explain_json(self, state: CollectionState | None = None) -> list[JSONMessagePart]:
            verb = "Missing " if state and not self(state) else "Has "
            messages: list[JSONMessagePart] = [{"type": "text", "text": verb}]

            if self.count > 1:
                messages.append({"type": "color", "color": "cyan", "text": str(self.count)})
                messages.append({"type": "text", "text": "x "})
            if state:
                color = "green" if self(state) else "salmon"
                messages.append({"type": "color", "color": color, "text": f"{self.item_name}"})
            else:
                messages.append(
                    {"type": "item_name", "flags": 0b001, "text": f"{self.item_name}", "player": self.player})
            return messages

        @override
        def explain_str(self, state: CollectionState | None = None) -> str:
            if state is None:
                return str(self)
            prefix = "Has" if self(state) else "Missing"
            count = f"{self.count}x " if self.count > 1 else ""
            return f"{prefix} {count} {self.item_name}"

        @override
        def __str__(self) -> str:
            count = f"{self.count}x " if self.count > 1 else ""
            return f"Has {count} {self.item_name}"
