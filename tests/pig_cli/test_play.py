"""Tests fir pig_cli.play."""

import pytest

from pig_cli.play import computer_wants_to_roll, is_hold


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
