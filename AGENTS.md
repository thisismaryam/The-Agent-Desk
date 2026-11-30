# AGENTS.md

## How to run
- Python 3.12+
- `pip install -r requirements.txt` (or `pytest` only)
- Test command: `python -m pytest`

## Rules
1. One change per commit. Small diffs only.
2. Every new public function gets at least 3 pytest cases (happy, edge, error).
3. Never remove an existing test file.
4. Never touch `.github/workflows/tests.yml` without human approval.
5. Never commit secrets, API keys, or `.env` files.
6. If a spec line is ambiguous, stop and ask — do not guess.
7. Work on a branch. Never push to `main` directly.
8. Explain each diff in the PR description before asking for review.

## What you may do alone
- Read spec, write code on your branch, write tests, run pytest locally.
- Open a draft PR.

## What must wait for me
- Merging.
- Changing workflows or `converge.json`.
- Deleting any test file.
- Any change to `SPEC.md` or this file.