"""Pig in the terminal, you against the computer.

Written the quick way: it works, it has no tests, and it is hard to test.
"""

import random
import time

GOAL = 100
COMPUTER_HOLDS_AT = 20


def roll_die() -> int:
    return random.randint(1, 6)


def human_turn(score, ask=input, say=print, roll=roll_die):
    turn_total = 0
    while True:
        answer = ask(f"Your turn total is {turn_total}. Roll or hold? [r/h] ")
        if is_hold(answer):
            say(f"You hold. Your score is {score + turn_total}.")
            return score + turn_total
        value = roll()
        if value == 1:
            say("You rolled a 1 and lose your turn total.")
            return 0
        turn_total += value
        say(f"You rolled a {value}.")


def is_hold(answer: str) -> bool:
    """True if the answer means hold: h, in either case. Any other answer rolls."""
    return answer.strip().lower() == "h"


def computer_turn(score, say=print, roll=roll_die, pause=0.5):
    turn_total = 0
    while computer_wants_to_roll(score, turn_total):
        time.sleep(pause)  # so that you can follow what the computer does
        value = roll()
        if value == 1:
            say("The computer rolled a 1 and loses its turn total.")
            return 0
        turn_total += value
        say(f"The computer rolled a {value}.")
    say(f"The computer holds. Its score is {score + turn_total}.")
    return score + turn_total


def computer_wants_to_roll(score: int, turn_total: int) -> bool:
    """True if the turn total is under the limit and holding doesn't win."""
    return turn_total < COMPUTER_HOLDS_AT and score + turn_total < GOAL


def play(human_turn=human_turn, computer_turn=computer_turn) -> str:
    computer_score = 0
    you_score = 0
    print(f"Pig: the first to {GOAL} wins. A 1 loses your turn total.")
    while True:
        you_score = human_turn(you_score)
        if you_score >= GOAL:
            print("You win!")
            return "you"
        computer_score = computer_turn(computer_score)
        if computer_score >= GOAL:
            print("The computer wins.")
            return "computer"
        print(f"You have {you_score}, the computer {computer_score}.")


def main():
    while True:
        play()
        if input("Play again? [y/n] ") != "y":
            print("Bye!")
            return
