from itertools import product

from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination
from pgmpy.models import DiscreteBayesianNetwork

from flan_detective.network import BayesianNetwork

STATES = ["yes", "no"]


def to_pgmpy(network: BayesianNetwork) -> DiscreteBayesianNetwork:
    model = DiscreteBayesianNetwork()
    model.add_nodes_from(network.nodes)
    for node in network.nodes.values():
        model.add_edges_from((parent, node.name) for parent in node.parents)
        happens = [node.table[row] for row in product((True, False), repeat=len(node.parents))]
        model.add_cpds(TabularCPD(
            variable=node.name,
            variable_card=2,
            values=[happens, [1 - p for p in happens]],
            evidence=list(node.parents),
            evidence_card=[2] * len(node.parents),
            state_names={name: STATES for name in (node.name, *node.parents)},
        ))
    model.check_model()
    return model


def ask(model: DiscreteBayesianNetwork, question: str, evidence: dict[str, bool]) -> float:
    answer = VariableElimination(model).query(
        variables=[question],
        evidence={name: "yes" if value else "no" for name, value in evidence.items()},
        show_progress=False,
    )
    return float(answer.get_value(**{question: "yes"}))
