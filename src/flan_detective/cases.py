from flan_detective.network import BayesianNetwork, Node

YES, NO = True, False

FLAN = BayesianNetwork([
    Node("door_open", (), {(): 0.30}),
    Node("teen_awake", (), {(): 0.40}),
    Node("dog", ("door_open",), {(YES,): 0.50, (NO,): 0.02}),
    Node("teen", ("teen_awake",), {(YES,): 0.35, (NO,): 0.01}),
    Node("flan_gone", ("dog", "teen"), {
        (YES, YES): 0.99,
        (YES, NO): 0.95,
        (NO, YES): 0.90,
        (NO, NO): 0.02,
    }),
    Node("paw_prints", ("dog",), {(YES,): 0.70, (NO,): 0.10}),
    Node("dirty_spoon", ("teen",), {(YES,): 0.85, (NO,): 0.05}),
])

# Numbers from the problem David Eddy gave to physicians, published in 1982.
MAMMOGRAM = BayesianNetwork([
    Node("cancer", (), {(): 0.01}),
    Node("positive_test", ("cancer",), {(YES,): 0.79, (NO,): 0.096}),
])


def whisper_game(players: int) -> BayesianNetwork:
    first = Node("player_1", (), {(): 0.5})
    others = (
        Node(f"player_{i}", (f"player_{i - 1}",), {(YES,): 0.90, (NO,): 0.20})
        for i in range(2, players + 1)
    )
    return BayesianNetwork([first, *others])
