import pytest

from flan_detective.cases import FLAN
from flan_detective.learning import learn, log_likelihood, sample


def test_many_nights_recover_the_tables():
    structure = {node.name: node.parents for node in FLAN.nodes.values()}
    learned = learn(structure, sample(FLAN, 30_000, seed=1))
    assert learned.ask("dog") == pytest.approx(FLAN.ask("dog"), abs=0.02)


def test_data_cannot_tell_which_way_the_arrow_points():
    nights = sample(FLAN, 30_000, seed=1)
    forward = learn({"door_open": (), "dog": ("door_open",)}, nights)
    backward = learn({"dog": (), "door_open": ("dog",)}, nights)
    assert log_likelihood(forward, nights) == pytest.approx(log_likelihood(backward, nights), abs=0.1)
