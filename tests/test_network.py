from itertools import product

import pytest

from flan_detective.cases import FLAN, MAMMOGRAM
from flan_detective.network import BayesianNetwork, Node


def test_all_worlds_add_up_to_one():
    worlds = (dict(zip(FLAN.nodes, values)) for values in product((True, False), repeat=7))
    assert sum(FLAN.joint(world) for world in worlds) == pytest.approx(1)


def test_fourteen_numbers_replace_the_full_table():
    assert sum(len(node.table) for node in FLAN.nodes.values()) == 14


def test_each_clue_changes_the_main_suspect():
    evidence = {"flan_gone": True, "paw_prints": True}
    assert FLAN.ask("dog", evidence) > 0.85
    evidence["door_open"] = False
    assert FLAN.ask("teen", evidence) > FLAN.ask("dog", evidence)
    evidence["dirty_spoon"] = True
    assert FLAN.ask("teen", evidence) > 0.9


def test_paw_prints_clear_the_teen_only_when_the_flan_is_gone():
    assert FLAN.ask("teen", {"paw_prints": True}) == pytest.approx(FLAN.ask("teen"))
    gone = FLAN.ask("teen", {"flan_gone": True})
    assert FLAN.ask("teen", {"flan_gone": True, "paw_prints": True}) < gone


def test_mammogram_matches_bayes_by_hand():
    by_hand = 0.01 * 0.79 / (0.01 * 0.79 + 0.99 * 0.096)
    assert MAMMOGRAM.ask("cancer", {"positive_test": True}) == pytest.approx(by_hand)


def test_certainty_never_changes_its_mind():
    stubborn = BayesianNetwork([
        Node("dog", (), {(): 0.0}),
        Node("paw_prints", ("dog",), {(True,): 0.7, (False,): 0.1}),
    ])
    assert stubborn.ask("dog", {"paw_prints": True}) == 0


def test_rejects_unknown_clues():
    with pytest.raises(ValueError, match="cat"):
        FLAN.ask("dog", {"cat": True})


def test_rejects_impossible_evidence():
    network = BayesianNetwork([Node("ghost", (), {(): 0.0})])
    with pytest.raises(ValueError, match="impossible"):
        network.ask("ghost", {"ghost": True})


def test_rejects_children_before_parents():
    with pytest.raises(ValueError, match="door_open"):
        BayesianNetwork([Node("dog", ("door_open",), {(True,): 0.5, (False,): 0.02})])


def test_rejects_incomplete_tables():
    with pytest.raises(ValueError, match="one row"):
        BayesianNetwork([Node("door_open", (), {(): 0.3}), Node("dog", ("door_open",), {(True,): 0.5})])
