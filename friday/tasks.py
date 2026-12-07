"""Due-date parsing for the Friday task board."""
from datetime import date, timedelta

_WEEKDAYS = {
    "monday": 0, "tuesday": 1, "wednesday": 2, "thursday": 3,
    "friday": 4, "saturday": 5, "sunday": 6,
}


def parse_due(text: str, today: date | None = None) -> str:
    """
    Parse a human due-date string into an ISO date string.

    Supports:
      - "YYYY-MM-DD"            -> returned as-is
      - weekday name ("friday") -> next occurrence (strictly after today)
      - "in N days" / "in 1 day" -> today + N days

    Raises ValueError on anything else.
    """
    if today is None:
        today = date.today()

    if not isinstance(text, str) or not text.strip():
        raise ValueError("Due date is empty")
    s = text.strip().lower()

    # ISO date pass-through (validate it)
    try:
        if len(s) == 10 and s[4] == "-" and s[7] == "-":
            parsed = date.fromisoformat(s)
            return parsed.isoformat()
    except ValueError:
        raise ValueError(f"Invalid ISO date: {text!r}")

    # Relative day expressions
    singular_day = s.endswith(" day")
    if s.startswith("in ") and (singular_day or s.endswith(" days")):
        suffix_length = len(" day" if singular_day else " days")
        middle = s[3:-suffix_length].strip()
        try:
            n = int(middle)
        except ValueError:
            raise ValueError(f"Cannot read number of days in {text!r}")
        if n < 0:
            raise ValueError("Days must be non-negative")
        if singular_day and n != 1:
            raise ValueError(f"Use 'days' for numbers other than 1: {text!r}")
        return (today + timedelta(days=n)).isoformat()

    # weekday name
    if s in _WEEKDAYS:
        target = _WEEKDAYS[s]
        delta = (target - today.weekday()) % 7
        if delta == 0:
            delta = 7  # "friday" on a friday = next friday
        return (today + timedelta(days=delta)).isoformat()

    raise ValueError(f"Cannot parse due date: {text!r}")
