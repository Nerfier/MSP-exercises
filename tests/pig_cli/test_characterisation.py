"""Characterisation tests for pig_cli: they pin down what the game does today, bugs and all."""

import contextlib
import io

import pytest

from pig_cli.play import main


@pytest.fixture
def run(monkeypatch, capsys):
    """Run the game with the answers and dice until the answers run out; return the output."""

    def run_game(answers: list[str], dice: list[int]) -> str:
        monkeypatch.setattr("sys.stdin", io.StringIO("".join(f"{a}\n" for a in answers)))
        rolls = iter(dice)
        monkeypatch.setattr("random.randint", lambda a, b: next(rolls))
        monkeypatch.setattr("time.sleep", lambda seconds: None)
        with contextlib.suppress(EOFError):
            main()
        return capsys.readouterr().out

    return run_game


def test_you_roll_and_hold_then_the_computer_rolls_to_its_limit(run):
    output = run(["r", "r", "h"], [4, 5, 6, 6, 6, 4])

    assert (
        output == "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 4.\n"
        "Your turn total is 4. Roll or hold? [r/h] You rolled a 5.\n"
        "Your turn total is 9. Roll or hold? [r/h] You hold. Your score is 9.\n"
        "The computer rolled a 6."
        "\nThe computer rolled a 6."
        "\nThe computer rolled a 6."
        "\nThe computer rolled a 4."
        "\nThe computer holds. Its score is 22."
        "\nYou have 9, the computer 22."
        "\nYour turn total is 0. Roll or hold? [r/h] "
    )


def test_a_1_loses_the_turn_total_for_you_and_for_the_computer(run):
    output = run(["r", "r"], [5, 1, 4, 1])

    assert (
        "You rolled a 1 and lose your turn total.\n" in output
        and "The computer rolled a 1 and loses its turn total.\n" in output
    )


@pytest.mark.parametrize("player_input", ["x", " ", "H"])
def test_handles_different_inputs_than_r_or_h(run, player_input):
    output = run([player_input], [5, 1])

    if player_input.lower() == "h":
        assert "You hold. Your score is 0.\n" in output
    else:
        assert "You rolled a 5.\n" in output


def test_input_n_after_end_will_quit_the_game(run):
    output = run(["r" for _ in range(17)] + ["h"] + ["n"], [6 for _ in range(17)])

    assert output.endswith("Bye!\n")


@pytest.mark.parametrize("player_input", ["y", " ", "x", "n", "Y"])
def test_any_answer_but_y_quits_the_game_after_end(run, player_input):
    output = run(["h" for _ in range(5)] + [player_input], [6 for _ in range((4 * 4) + 1)])

    if player_input != "y":
        assert output.endswith("Bye!\n")
    else:
        assert output.endswith("Your turn total is 0. Roll or hold? [r/h] ")
