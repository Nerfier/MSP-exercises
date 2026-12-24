"""Characterisation tests for the quiz: they pin down what the game does today, bugs and all."""

import contextlib
import io
import json
from collections.abc import Iterable

import pytest

from quiz.quiz import main, old_bonus


@pytest.fixture
def play(monkeypatch, capsys, tmp_path):
    """Return a function that plays the quiz with the answers, and returns the output."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("random.shuffle", lambda items: None)
    monkeypatch.setattr("random.sample", lambda items, k: items[:k])

    def run(*answers: str, ticks: Iterable[int] | None = None) -> str:
        if ticks is None:
            ticks = range(0, 10_000, 2)

        clock = iter(ticks)
        monkeypatch.setattr("time.time", lambda: next(clock))

        monkeypatch.setattr("sys.stdin", io.StringIO("".join(f"{a}\n" for a in answers)))
        with contextlib.suppress(EOFError):
            main()
        return capsys.readouterr().out

    return run


def test_the_game_can_be_finished_with_all_correct(play):
    output = play("", "animals", "D", "C", "B", "A", "D", "n")

    assert "5 of 5 right" in output
    assert "score: 140" in output
    assert "15" in output and "35" in output and "25" in output and "50" in output
    assert "Perfect! You are the quiz master." in output
    assert output.endswith("Thanks for playing!\n")


def test_all_categories_60_pct_correct(play, tmp_path):
    highscores_path = tmp_path / "highscores.json"

    highscores_path.write_text(
        json.dumps([
            {"name": "Old1", "score": 100, "category": "all", "seconds": 20, "date": "2020-01-01"},
            {"name": "Old2", "score": 90, "category": "all", "seconds": 20, "date": "2020-01-01"},
            {"name": "Old3", "score": 80, "category": "all", "seconds": 20, "date": "2020-01-01"},
            {"name": "Old4", "score": 70, "category": "all", "seconds": 20, "date": "2020-01-01"},
            {"name": "Old5", "score": 60, "category": "all", "seconds": 20, "date": "2020-01-01"},
            {"name": "Old6", "score": 50, "category": "all", "seconds": 20, "date": "2020-01-01"},
        ]),
        encoding="utf-8",
    )


    output = play(
        "Ada",      # Name
        "",         # Enter: all categories
        "B",        # Python question 1: correct
        "A",        # Python question 2: correct
        "D",        # Python question 3: correct
        "A",        # Python question 4: wrong
        "A",        # Python question 5: wrong
        "n",        # Finish the game
        ticks=range(0, 10_000, 6),
    )
    saved = json.loads(highscores_path.read_text(encoding="utf-8"))


    assert "Ada, you got 3 of 5 right (60 %)" in output
    assert "Your score: 68" in output
    assert "Well done!" in output
    assert output.endswith("Thanks for playing!\n")

    assert [entry["score"] for entry in saved] == [100, 90, 80, 70, 68]
    assert len(saved) == 5
    assert saved[-1]["name"] == "Ada"
    assert saved[-1]["category"] == "all"


def test_all_categories_40_pct_correct(play):
    output = play(
        "Ada",      # Name
        "",         # Enter: all categories
        "B",        # Python question 1: correct
        "A",        # Python question 2: correct
        "A",        # Python question 3: wrong
        "A",        # Python question 4: wrong
        "A",        # Python question 5: wrong
        "n",        # Finish the game
        ticks=range(0, 10_000, 12),
    )

    assert "Ada, you got 2 of 5 right (40 %)" in output
    assert "Your score: 20" in output
    assert "Not bad" in output
    assert output.endswith("Thanks for playing!\n")


def test_all_categories_1_correct(play):
    output = play(
        "Ada",      # Name
        "",         # Enter: all categories
        "B",        # Python question 1: correct
        "D",        # Python question 2: wrong
        "A",        # Python question 3: wrong
        "A",        # Python question 4: wrong
        "A",        # Python question 5: wrong
        "n",        # Finish the game
    )

    assert "Ada, you got 1 of 5 right (20 %)" in output
    assert "Your score: 15" in output
    assert "Better luck next time" in output
    assert output.endswith("Thanks for playing!\n")


def test_all_categories_0_correct(play):
    output = play(
        "Ada",      # Name
        "",         # Enter: all categories
        "A",        # Python question 1: wrong
        "B",        # Python question 2: wrong
        "A",        # Python question 3: wrong
        "A",        # Python question 4: wrong
        "A",        # Python question 5: wrong
        "n",        # Finish the game
    )

    assert "Ada, you got 0 of 5 right (0 %)" in output
    assert "Your score: 0" in output
    assert "Better luck next time" in output
    assert output.endswith("Thanks for playing!\n")


def test_can_use_joker(play):
    output = play(
        "",
        "",
        "J",
        "B",
    )

    assert "Your answer (A-D):" in output
    assert "A) -\n  B) 4\n  C) -\n  D) An error" in output


def test_joker_cannot_be_used_twice_on_the_same_question(play):
    output = play(
        "",
        "",
        "J",
        "J",
    )

    assert "Your answer (A-D):" in output
    assert "Please answer A, B, C or D:" in output
    assert "A) -\n  B) 4\n  C) -\n  D) An error" in output


def test_invalid_answer_triggers_loop(play):
    output = play(
        "",
        "",
        "x",
        "p",
    )

    assert "Please answer A, B, C or D:" in output
    assert output.count("Please answer A, B, C or D:") >= 2


def test_y_starts_a_new_game(play):
    output = play(
        "",
        "",
        "A",
        "A",
        "A",
        "A",
        "A",
        "y",
    )

    assert output.count("QUIZ NIGHT") >= 2


def test_old_bonus_calculates_bonus():
    assert old_bonus(2) == 10
    assert old_bonus(3) == 0


@pytest.mark.parametrize("category", ["Animals", "x"])
def test_bug_capitalized_and_invalid_category_fails(play, category):
    with pytest.raises(ZeroDivisionError, match="zero"):
        play("", category)


def test_bug_enter_selects_first_option(play):
    output = play(
        "",
        "",
        "",
        "",
        "",
        "",
        "",
        "n"
    )

    assert "Anonymous, you got 1 of 5 right (20 %)" in output
    assert "Your score: 15" in output
    assert "Better luck next time" in output
    assert output.endswith("Thanks for playing!\n")


def test_bug_malformed_answers_are_accepted(play):
    output = play(
        "",
        "",
        "B",
        "ABC",
    )

    assert output.count("Right!") >= 2


def test_bug_removed_joker_option_can_be_chosen(play):
    output = play(
        "",
        "",
        "J",
        "A"
    )

    assert "Wrong" in output
