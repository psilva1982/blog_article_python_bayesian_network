import pytest

from flan_detective.cases import FLAN, whisper_game
from flan_detective.library import ask, to_pgmpy


@pytest.mark.parametrize("evidence", [
    {},
    {"flan_gone": True},
    {"flan_gone": True, "paw_prints": True},
    {"flan_gone": True, "paw_prints": True, "door_open": False, "dirty_spoon": True},
])
def test_pgmpy_agrees_with_the_homemade_network(evidence):
    model = to_pgmpy(FLAN)
    for suspect in ("dog", "teen"):
        assert ask(model, suspect, evidence) == pytest.approx(FLAN.ask(suspect, evidence))


def test_pgmpy_handles_a_hundred_variables():
    model = to_pgmpy(whisper_game(100))
    assert ask(model, "player_100", {}) == pytest.approx(2 / 3)
