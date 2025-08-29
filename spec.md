Specifications doc
===

## guess\_a\_number.py (v1)

### **Description**

A simple guess a number game.

### **Behavior**

- The user runs the script
- The game randomly chooses a number between 1 to 100 and asks the user to
  guess.
- The user attempts to guess it within 5 tries.
- The script ends once the user guesses the number or fails in their attempt.

## guess\_a\_number.py (v2)

### **Description**

Add simple configuration and replay while preserving v1 behavior.

### **Behavior**

- Accept optional CLI args to configure range and attempts: `--low`, `--high`, `--tries`.
- Validate args; on invalid values, fall back to defaults and print a short notice.
- After each round, prompt: "Play again? (y/n)"; `y` restarts with the same settings, `n` exits.
- After each guess, also show remaining attempts.

## guess\_a\_number.py (v3)

### **Description**

Add a mode toggle and lightweight session scoring for demos/tests.

### **Behavior**

- Add `--mode` with values `normal` (default) and `hard`.
- In `hard` mode, do not reveal "Too high." / "Too low."—print a generic "Incorrect." instead.
- Track best score (fewest attempts on a win) for the current session; print it after each completed round.
- Add optional `--seed <int>` to make the random choice deterministic when desired (e.g., for tests).
