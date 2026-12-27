import argparse
from time import perf_counter

from flan_detective.cases import FLAN, MAMMOGRAM
from flan_detective.learning import learn, log_likelihood, sample
from flan_detective.network import BayesianNetwork, Node

CLUES = [
    ("🌅 An ordinary morning", {}),
    ("🍮 The flan is gone", {"flan_gone": True}),
    ("🐾 Paw prints on the chair", {"paw_prints": True}),
    ("🚪 The door was closed all night", {"door_open": False}),
    ("🥄 A dirty spoon on the table", {"dirty_spoon": True}),
]


def investigate() -> None:
    evidence: dict[str, bool] = {}
    for title, clue in CLUES:
        evidence |= clue
        print(f"{title}\n   dog {FLAN.ask('dog', evidence):.0%} · teen {FLAN.ask('teen', evidence):.0%}")


def ask(question: str, clues: list[str]) -> None:
    evidence = {}
    for clue in clues:
        name, _, value = clue.partition("=")
        if value not in ("yes", "no"):
            raise SystemExit(f"Write clues as name=yes or name=no, not {clue!r}")
        evidence[name] = value == "yes"
    try:
        print(f"P({question}) = {FLAN.ask(question, evidence):.1%}")
    except ValueError as error:
        raise SystemExit(str(error)) from None


def mammogram() -> None:
    print(f"P(cancer | positive test) = {MAMMOGRAM.ask('cancer', {'positive_test': True}):.1%}")


def study() -> None:
    structure = {node.name: node.parents for node in FLAN.nodes.values()}
    clue = {"flan_gone": True, "paw_prints": True}
    print(f"original        dog {FLAN.ask('dog', clue):.0%}")
    for nights in (30, 300, 30_000):
        learned = learn(structure, sample(FLAN, nights, seed=42))
        print(f"{nights:>6} nights   dog {learned.ask('dog', clue):.0%}")


def arrows() -> None:
    nights = sample(FLAN, 30_000, seed=42)
    for title, structure in {
        "door -> dog": {"door_open": (), "dog": ("door_open",)},
        "dog -> door": {"dog": (), "door_open": ("dog",)},
    }.items():
        network = learn(structure, nights)
        answer = network.ask("dog", {"door_open": True})
        print(f"{title}   fit {log_likelihood(network, nights):.1f}   P(dog | door open) {answer:.1%}")


def cost() -> None:
    for size in (10, 15, 20):
        rumor = BayesianNetwork(
            Node("n0", (), {(): 0.5}) if i == 0
            else Node(f"n{i}", (f"n{i - 1}",), {(True,): 0.9, (False,): 0.2})
            for i in range(size)
        )
        start = perf_counter()
        rumor.ask(f"n{size - 1}")
        print(f"{size} variables: {2**size:>9,} worlds, {perf_counter() - start:.3f}s")


def main() -> None:
    parser = argparse.ArgumentParser(prog="flan-detective")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("investigate", help="follow the clues, one by one")
    question = commands.add_parser("ask", help="ask your own question")
    question.add_argument("question", choices=FLAN.nodes)
    question.add_argument("clues", nargs="*", metavar="name=yes|no")
    commands.add_parser("mammogram", help="the question that physicians got wrong")
    commands.add_parser("study", help="learn the tables from simulated nights")
    commands.add_parser("arrows", help="turn an arrow around and see if the data notices")
    commands.add_parser("cost", help="watch the brute force suffer")

    options = vars(parser.parse_args())
    command = options.pop("command")
    {"investigate": investigate, "ask": ask, "mammogram": mammogram,
     "study": study, "arrows": arrows, "cost": cost}[command](**options)


if __name__ == "__main__":
    main()
