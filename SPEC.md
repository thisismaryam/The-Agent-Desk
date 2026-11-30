# SPEC: Due Date Parser for Friday's Task Board

## Done when
- `parse_due("friday")` returns the ISO date of the next Friday from today.
- `parse_due("in 3 days")` returns today + 3 days as ISO date.
- `parse_due("2026-01-15")` returns `"2026-01-15"` unchanged (already ISO).
- `parse_due("")` and `parse_due("banana")` raise `ValueError` with a clear message.
- A pytest test file exercises all of the above and passes.
- `converge.json` contains `desk_pr` (merged PR number) and `desk_function` = `"friday/tasks.py:parse_due"`.

## Not now
- Time-of-day parsing (e.g., "friday at 5pm") — out of scope for v1.
- Recurring due dates ("every monday") — future season.
- Natural language relative dates beyond "in N days" — keep the surface small.
- Locale/timezone handling — assume server local time for v1.