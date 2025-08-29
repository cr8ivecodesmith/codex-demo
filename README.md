Codex CLI Demo
===

This repository is a minimal, hands‑on demo for working with the Codex CLI to drive real development workflows: exploring a codebase, writing code guided by a spec, and validating with tests.

The Python sample app is a simple “guess a number” game with tests. Use it to practice prompting, applying patches, and iterating with Codex safely.

## What’s Inside

- `guess_a_number.py`: CLI game with input validation and attempt limits.
- `tests/test_guess_a_number.py`: Pytest suite covering core behaviors.
- `spec.md`: Short feature spec used to guide implementation.

## Prerequisites

- Windows, macOS, or Linux
- Git
- Python 3.10+ (pyenv recommended)
- Node.js + npm (via nvm recommended)
- Codex CLI (see link below)
- OpenAI account and API access or web login

## Quick Start

1) Create and activate a virtual environment.

   - With `pyenv`:
     - `pyenv install 3.11 -s`
     - `pyenv local 3.11`
     - `python -m venv .venv && source .venv/bin/activate`

   - With system Python:
     - `python3 -m venv .venv && source .venv/bin/activate`

2) Run the game: `python guess_a_number.py`

3) Run tests: `pytest -q`

## Install Tooling

- Node.js via nvm: https://github.com/nvm-sh/nvm
- Python via pyenv: https://github.com/pyenv/pyenv
- Codex CLI: https://github.com/openai/codex

After installing Codex CLI, authenticate using either API key or web login per the project README. If using web login, consider disabling model training for your org if you want to keep sessions private.

## Using Codex With This Repo

- Explore: Ask Codex to list files, open `spec.md`, and summarize the app.
- Plan: Have Codex outline a small change (e.g., custom range) and tests.
- Edit: Let Codex apply a patch to `guess_a_number.py` and/or tests.
- Validate: Run `pytest -q` and iterate on failures with targeted prompts.
- Review: Keep changes minimal and focused; prefer improving tests/spec.

Tip: When asking Codex to modify code, reference file paths explicitly and describe expected outputs or test assertions. Keep prompts short and concrete.

## Demo Flow (Suggested)

- Setup and installation
- What Codex CLI is vs. ChatGPT web
- Create a small playground (this repo)
  - Initialize a git repo
  - Create/activate a virtualenv
  - Authenticate Codex (API or web login)
  - Tour the Codex environment and tools
- Work through `spec.md` with Codex
  - Permissions and sandbox execution
  - Prompting and patching
  - Running and fixing tests
- Participant exercise: Expand the spec and implement
- Wrapping up
  - Managing agent behavior (e.g., AGENTS.md if used)
  - Where auth/session files live
  - Compacting sessions to save tokens

## Troubleshooting

- Pyenv compile issues on macOS: Ensure Xcode CLT installed and set `CPPFLAGS`/`LDFLAGS` if needed for OpenSSL/zlib.
- venv not activating: Use `source .venv/bin/activate` (Linux/macOS) or `./.venv/Scripts/activate` (Windows PowerShell `Activate.ps1`).
- Codex auth problems: Re‑run the CLI’s login command or set `OPENAI_API_KEY`.
- Tests fail after edits: Rerun `pytest -q` and ask Codex to address specific failures with precise error output.

## Notes

- This is a lightweight demo; there’s no runtime dependency file. If you add libraries, create a `requirements.txt` and pin versions.
