"""Read a date out of YAML, which may give a date, a datetime or a string."""

from __future__ import annotations

from datetime import date, datetime


def as_date(value) -> date | None:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return date.fromisoformat(value[:10])
        except ValueError:
            return None
    return None
