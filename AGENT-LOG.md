# Agent Log

## 2026-11-30 — Spec and first PR (#1)
- Chose one feature: a due date parser. Wrote the scope in SPEC.md.
- Agent built parse_due for ISO dates, weekday names and "in N days".
- A follow-up commit made the empty-input error more specific. I did not
  leave a change request comment on this PR.
- Merged PR #1.

## 2026-12-07 — Fixes (PR #2)
- Removed a leftover review note from the error message, added two tests
  and fixed requirements.txt.

## 2026-12-07 — "in 1 day" (PR #3)
- Agent added support for "in 1 day".
- I asked for one change in a PR comment: the error for "in 2 day" should
  say to use "days". The agent made it in commit 4c2f0db.

## Rejected ideas
1. The `dateparser` library: an extra dependency for fuzzy input I don't need.
2. Returning `None` when parsing fails: bad input would fail silently.
3. Catching all exceptions in parse_due: it would hide bugs.
