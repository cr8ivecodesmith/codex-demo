import builtins
from typing import Iterable, List

import guess_a_number as gan


def _mock_inputs(monkeypatch, responses: Iterable[str]) -> None:
    it = iter(responses)

    def _inp(prompt: str = "") -> str:
        return next(it)

    monkeypatch.setattr(builtins, "input", _inp)


def _mock_secret(monkeypatch, value: int) -> None:
    monkeypatch.setattr(gan.random, "randint", lambda a, b: value)


def test_immediate_correct_guess(monkeypatch, capsys):
    _mock_secret(monkeypatch, 42)
    _mock_inputs(monkeypatch, ["42"])  # correct on first try

    gan.main()

    out = capsys.readouterr().out
    assert "I'm thinking of a number" in out
    assert "Correct! You guessed it in 1 attempt(s)." in out


def test_too_low_then_correct(monkeypatch, capsys):
    _mock_secret(monkeypatch, 42)
    _mock_inputs(monkeypatch, ["41", "42"])  # low, then correct

    gan.main()

    out = capsys.readouterr().out
    assert "Too low." in out
    assert "Correct! You guessed it in 2 attempt(s)." in out


def test_uses_all_attempts_and_fails(monkeypatch, capsys):
    _mock_secret(monkeypatch, 50)
    # Five wrong guesses
    _mock_inputs(monkeypatch, ["1", "2", "3", "4", "5"])

    gan.main()

    out = capsys.readouterr().out
    assert "Sorry, you ran out of attempts. The number was 50." in out


def test_invalid_inputs_do_not_consume_attempt(monkeypatch, capsys):
    _mock_secret(monkeypatch, 77)
    # invalid: non-integer, empty, out of range, then correct
    _mock_inputs(monkeypatch, ["abc", "", "101", "77"])

    gan.main()

    out = capsys.readouterr().out
    # Validate error feedback is printed
    assert "Invalid input: please enter an integer." in out
    assert "Please enter a number." in out
    assert "Out of range: enter a number between" in out
    # Should still report success on first counted attempt
    assert "Correct! You guessed it in 1 attempt(s)." in out


def test_high_then_low_then_fail(monkeypatch, capsys):
    _mock_secret(monkeypatch, 60)
    # mix of high and low, all wrong for 5 tries
    _mock_inputs(monkeypatch, ["90", "10", "80", "20", "59"])  # last close but wrong

    gan.main()

    out = capsys.readouterr().out
    assert out.count("Too high.") >= 2
    assert out.count("Too low.") >= 2
    assert "Sorry, you ran out of attempts. The number was 60." in out

