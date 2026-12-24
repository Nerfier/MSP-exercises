"""Tests fir pig_cli.play."""

import pytest

from pig_cli.play import computer_turn, computer_wants_to_roll, human_turn, is_hold, play


def answers(*replies):
    """A stand-in for input that gives the replies, in order, whatever it is asked."""
    queue = list(replies)
    return lambda prompt: queue.pop(0)


def dice(*rolls):
    """A stand-in for random that gives the rolls, in order."""
    queue = list(rolls)
    return lambda: queue.pop(0)


def test_the_computer_holds_below_its_limit_when_holding_wins():
    assert not computer_wants_to_roll(95, 5)


def test_the_computer_holds_at_the_limit():
    assert not computer_wants_to_roll(0, 20)


def test_computer_rolls_below_the_limit():
    assert computer_wants_to_roll(0, 15)


@pytest.mark.parametrize("player_input", ["x", " ", "H", " h "])
def test_only_h_and_H_hold(player_input):  # noqa: N802
    if player_input.strip().lower() == "h":
        assert is_hold(player_input)
    else:
        assert not is_hold(player_input)


def test_your_rolls_add_up_and_a_hold_adds_them_to_your_score():
    said = []

    score = human_turn(10, roll=dice(4, 5), ask=answers("r", "r", "h"), say=said.append)

    assert score == 19
    assert said == ["You rolled a 4.", "You rolled a 5.", "You hold. Your score is 19."]


def test_computer_rolls_add_up_and_a_hold_adds_them_to_its_score():
    said = []

    score = computer_turn(10, roll=dice(6, 6, 6, 4), say=said.append, pause=0)

    assert score == 32
    assert said == [
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 4.",
        "The computer holds. Its score is 32.",
    ]


def test_you_rolling_a_1_loses_the_turn_total_and_returns_0():
    said = []

    score = human_turn(0, roll=dice(5, 1), ask=answers("r", "r"), say=said.append)

    assert score == 0
    assert said[-1] == "You rolled a 1 and lose your turn total."


def test_computer_rolling_a_1_loses_the_turn_total_and_returns_0():
    said = []

    score = computer_turn(0, roll=dice(5, 1), say=said.append, pause=0)

    assert score == 0
    assert said[-1] == "The computer rolled a 1 and loses its turn total."


def test_computer_holds_above_limit():
    said = []

    score = computer_turn(0, roll=dice(6, 6, 6, 4), say=said.append, pause=0)

    assert score == 22
    assert said[-1] == "The computer holds. Its score is 22."


def test_computer_holds_under_limit_to_win():
    said = []

    score = computer_turn(95, roll=dice(5), say=said.append, pause=0)

    assert score == 100
    assert said[-1] == "The computer holds. Its score is 100."


@pytest.mark.parametrize(
    ("expected_winner", "preset_human_turn", "preset_computer_turn"),
    [
        (
            "you",
            lambda score: human_turn(
                score, roll=dice(6, 6, 6, 6), ask=answers("r", "r", "r", "r", "h")
            ),
            lambda _score: 0,
        ),
        (
            "computer",
            lambda _score: 0,
            lambda score: computer_turn(score, roll=dice(6, 6, 6, 6), pause=0),
        ),
    ],
)
def test_play_returns_the_winner(preset_human_turn, preset_computer_turn, expected_winner):
    assert expected_winner == play(preset_human_turn, preset_computer_turn)
