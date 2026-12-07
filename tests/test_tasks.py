import pytest
from datetime import date
from friday.tasks import parse_due

# Fixed reference date: Wed 2026-11-18
TODAY = date(2026, 11, 18)


def test_iso_passthrough():
    assert parse_due("2026-01-15", today=TODAY) == "2026-01-15"


def test_iso_invalid_raises():
    with pytest.raises(ValueError):
        parse_due("2026-13-40", today=TODAY)


def test_weekday_friday_from_wednesday():
    # Wed -> Fri = 2 days
    assert parse_due("friday", today=TODAY) == "2026-11-20"


def test_weekday_friday_on_friday_goes_next_week():
    assert parse_due("friday", today=date(2026, 11, 20)) == "2026-11-27"


def test_weekday_case_insensitive():
    assert parse_due("FRIday", today=TODAY) == "2026-11-20"


def test_in_n_days():
    assert parse_due("in 3 days", today=TODAY) == "2026-11-21"


def test_in_one_day():
    assert parse_due("in 1 day", today=TODAY) == "2026-11-19"


def test_singular_day_requires_one():
    with pytest.raises(ValueError, match="Use 'days'"):
        parse_due("in 2 day", today=TODAY)


def test_in_zero_days():
    assert parse_due("in 0 days", today=TODAY) == "2026-11-18"


def test_in_zero_days_defaults_to_today():
    assert parse_due("in 0 days") == date.today().isoformat()


def test_in_negative_days_raises():
    with pytest.raises(ValueError):
        parse_due("in -2 days", today=TODAY)


def test_empty_raises_with_clear_message():
    with pytest.raises(ValueError, match="Due date is empty"):
        parse_due("")


def test_empty_raises():
    with pytest.raises(ValueError):
        parse_due("", today=TODAY)


def test_whitespace_only_raises():
    with pytest.raises(ValueError):
        parse_due("   ", today=TODAY)


def test_garbage_raises():
    with pytest.raises(ValueError):
        parse_due("banana", today=TODAY)
