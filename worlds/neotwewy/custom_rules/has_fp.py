from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING
from typing import override

from BaseClasses import CollectionState
from NetUtils import JSONMessagePart
from rule_builder.field_resolvers import resolve_field
from rule_builder.rules import Rule
from worlds.neotwewy.item_data import ITEM_GROUPS

if TYPE_CHECKING:
    from worlds.neotwewy.world import NEOTwewyWorld


@dataclass()
class HasFP(Rule["NEOTwewyWorld"], game="NEO: The World Ends with You"):
    count: int = 1
    """FP required for this rule to return true"""

    @override
    def _instantiate(self, world: NEOTwewyWorld) -> Rule.Resolved:
        count = resolve_field(self.count, world, int)
        return self.Resolved(count, player=world.player, caching_enabled=True)

    @override
    def __str__(self) -> str:
        count = f", count={self.count}"
        return f"{self.__class__.__name__}({count})"

    class Resolved(Rule.Resolved):
        count: int = 1

        @override
        def _evaluate(self, state: CollectionState) -> bool:
            fp = (
                    state.prog_items[self.player]["5 FP"] * 5
                    + state.prog_items[self.player]["4 FP"] * 4
                    + state.prog_items[self.player]["3 FP"] * 3
                    + state.prog_items[self.player]["2 FP"] * 2
                    + state.prog_items[self.player]["FP"]
            )
            return fp >= self.count

        @override
        def item_dependencies(self) -> dict[str, set[int]]:
            # this function is only required if you have caching enabled
            required_items = []
            required_items.extend(ITEM_GROUPS["FP_ITEM"])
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
                messages.append({"type": "color", "color": color, "text": "FP"})
            else:
                messages.append({"type": "item_name", "flags": 0b001, "text": "FP", "player": self.player})
            return messages

        @override
        def explain_str(self, state: CollectionState | None = None) -> str:
            if state is None:
                return str(self)
            prefix = "Has" if self(state) else "Missing"
            count = f"{self.count}x " if self.count > 1 else ""
            return f"{prefix} {count} FP"

        @override
        def __str__(self) -> str:
            count = f"{self.count}x " if self.count > 1 else ""
            return f"Has {count} FP"
