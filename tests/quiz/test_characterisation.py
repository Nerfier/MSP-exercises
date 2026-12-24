"""Characterisation tests for the quiz: they pin down what the game does today, bugs and all."""

import contextlib
import io

import pytest

from quiz.quiz import main


@pytest.fixture
def play(monkeypatch, capsys, tmp_path):
    """Return a function that plays the quiz with the answers, and returns the output."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("random.shuffle", lambda items: None)
    monkeypatch.setattr("random.sample", lambda items, k: items[:k])
    ticks = iter(range(0, 10_000, 2))
    monkeypatch.setattr("time.time", lambda: next(ticks))

    def run(*answers: str) -> str:
        monkeypatch.setattr("sys.stdin", io.StringIO("".join(f"{a}\n" for a in answers)))
        with contextlib.suppress(EOFError):
            main()
        return capsys.readouterr().out

    return run


def test_the_game_can_be_finished_with_all_correct(play):
    output = play("", "animals", "D", "C", "B", "A", "D", "n")

    print(output)

    assert "5 of 5 right" in output
    assert "score: 140" in output
    assert "15" in output and "35" in output and "25" in output and "50" in output
    assert "Perfect! You are the quiz master." in output
    assert output.endswith("Thanks for playing!\n")
