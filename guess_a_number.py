#!/usr/bin/env python3

"""
A simple guess-a-number game (v1).

Behavior per spec:
- Chooses a random number between 1 and 100.
- User has 5 attempts to guess.
- Ends when the user guesses correctly or uses all attempts.
"""

from __future__ import annotations

import random
import sys


LOW = 1
HIGH = 100
MAX_TRIES = 5


def _prompt_guess(attempt: int) -> int:
    """Prompt the user for a single valid guess within range.

    Keeps asking until a valid integer between LOW and HIGH is provided.
    Does not consume an attempt for invalid inputs.
    """
    while True:
        try:
            raw = input(
                f"Attempt {attempt}/{MAX_TRIES} - Enter your guess ({LOW}-{HIGH}): "
            ).strip()
        except EOFError:
            print()  # nice newline on EOF
            sys.exit(1)
        except KeyboardInterrupt:
            print("\nExiting.")
            sys.exit(1)

        if not raw:
            print("Please enter a number.")
            continue

        try:
            value = int(raw)
        except ValueError:
            print("Invalid input: please enter an integer.")
            continue

        if value < LOW or value > HIGH:
            print(f"Out of range: enter a number between {LOW} and {HIGH}.")
            continue

        return value


def main() -> None:
    print(f"I'm thinking of a number between {LOW} and {HIGH}.")
    secret = random.randint(LOW, HIGH)

    for attempt in range(1, MAX_TRIES + 1):
        guess = _prompt_guess(attempt)

        if guess == secret:
            print(f"Correct! You guessed it in {attempt} attempt(s).")
            return
        elif guess < secret:
            print("Too low.")
        else:
            print("Too high.")

    print(f"Sorry, you ran out of attempts. The number was {secret}.")


if __name__ == "__main__":
    main()

