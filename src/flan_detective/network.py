from collections.abc import Iterable
from dataclasses import dataclass
from itertools import product
from math import prod

World = dict[str, bool]


@dataclass(frozen=True)
class Node:
    name: str
    parents: tuple[str, ...]
    table: dict[tuple[bool, ...], float]

    def probability(self, world: World) -> float:
        happens = self.table[tuple(world[parent] for parent in self.parents)]
        return happens if world[self.name] else 1 - happens


class BayesianNetwork:
    def __init__(self, nodes: Iterable[Node]):
        self.nodes: dict[str, Node] = {}
        for node in nodes:
            if missing := set(node.parents) - self.nodes.keys():
                raise ValueError(f"{node.name} needs its parents first: {sorted(missing)}")
            if node.table.keys() != set(product((True, False), repeat=len(node.parents))):
                raise ValueError(f"The table of {node.name} needs one row per combination of parents")
            self.nodes[node.name] = node

    def joint(self, world: World) -> float:
        return prod(node.probability(world) for node in self.nodes.values())

    def ask(self, question: str, evidence: World | None = None) -> float:
        evidence = evidence or {}
        if unknown := {question, *evidence} - self.nodes.keys():
            raise ValueError(f"Not in the network: {sorted(unknown)}")

        hidden = [name for name in self.nodes if name not in evidence]
        total = {True: 0.0, False: 0.0}
        for values in product((True, False), repeat=len(hidden)):
            world = evidence | dict(zip(hidden, values))
            total[world[question]] += self.joint(world)

        if not any(total.values()):
            raise ValueError("According to the network, this evidence is impossible")
        return total[True] / (total[True] + total[False])
