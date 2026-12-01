"""Bounded synthetic recurrence; returns JSON bytes and performs no scheduling."""
import json
from datetime import datetime, timezone

from dateutil.rrule import DAILY, rrule

ERROR = "n must be an integer from 1 to 3"
START = datetime(2024, 1, 30, 12, tzinfo=timezone.utc)


def recurrence_plan(n: int) -> bytes:
    """Return one to three daily UTC occurrences, with a fixed validation error."""
    if type(n) is not int or not 1 <= n <= 3:
        raise ValueError(ERROR)
    occurrences = [
        value.isoformat().replace("+00:00", "Z")
        for value in rrule(DAILY, dtstart=START, count=n)
    ]
    return json.dumps({"occurrences": occurrences}, separators=(",", ":")).encode("utf-8")
