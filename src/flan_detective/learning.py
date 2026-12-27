from itertools import product
from math import log
from random import Random

from flan_detective.network import BayesianNetwork, Node, World


def sample(network: BayesianNetwork, count: int, seed: int) -> list[World]:
    random = Random(seed)
    worlds = []
    for _ in range(count):
        world: World = {}
        for node in network.nodes.values():
            happens = node.table[tuple(world[parent] for parent in node.parents)]
            world[node.name] = random.random() < happens
        worlds.append(world)
    return worlds


def learn(structure: dict[str, tuple[str, ...]], worlds: list[World]) -> BayesianNetwork:
    nodes = []
    for name, parents in structure.items():
        table = {}
        for values in product((True, False), repeat=len(parents)):
            similar = [w for w in worlds if tuple(w[p] for p in parents) == values]
            table[values] = (sum(w[name] for w in similar) + 1) / (len(similar) + 2)
        nodes.append(Node(name, parents, table))
    return BayesianNetwork(nodes)


def log_likelihood(network: BayesianNetwork, worlds: list[World]) -> float:
    return sum(log(network.joint(world)) for world in worlds)
