import pytest

from flan_detective.cases import FLAN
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
