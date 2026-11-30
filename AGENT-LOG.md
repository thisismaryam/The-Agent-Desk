# Agent Log

## 2026-11-16 — Spec & kickoff
- Wrote SPEC.md myself. Chose one feature: due date parser.
- Rejected: agent suggested a full NLP date parser (dateparser library).
  Reason: adds a dependency, breaks the "no internet" sandbox, and we don't
  need "next tuesday-ish" fuzziness. Narrow parser is testable and testable
  = defensible. Would have broken: offline checks (import error) and made
  mutation catches fuzzy.

## 2026-11-17 — Branch & first PR
- Agent produced parse_due for ISO + "friday" + "in N days".
- Requested one change in PR comment: raise ValueError (not return None)
  on bad input so callers fail loud. Agent pushed commit.
- Reviewed every line of diff. Merged when tests.yml was green.

## Rejected ideas (running list)
1. `dateparser` dependency — see above.
2. Returning `None` on parse failure — silent bugs. Rejected.
3. Catching all exceptions in parse_due — masks bugs, hides test failures.