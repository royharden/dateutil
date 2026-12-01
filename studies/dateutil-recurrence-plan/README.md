# Synthetic UTC recurrence plan

This dateutil study uses its daily recurrence API to create one to three
synthetic timestamps. The first timestamp is fixed at noon UTC on January 30, 2024.
The case with three timestamps crosses the January–February boundary.

`recurrence_plan(n)` accepts a built-in Python integer from 1 through 3 and returns
compact UTF-8 JSON bytes. Other values raise
`ValueError("n must be an integer from 1 to 3")`.

```python
from recurrence_plan import recurrence_plan

print(recurrence_plan(3).decode("utf-8"))
```

```json
{"occurrences":["2024-01-30T12:00:00Z","2024-01-31T12:00:00Z","2024-02-01T12:00:00Z"]}
```

The module produces sample data and performs no scheduling or network operations.

## Run the tests

Use Python 3.11 in a virtual environment outside the checkout. Install `python-dateutil`
from the pinned source before running the checks. The installation command may
download build and runtime dependencies. The five unit tests run offline.

```shell
python -m pip install "python-dateutil @ git+https://github.com/dateutil/dateutil.git@10f317fde11ce5bc6540e83f896af10e67d52937"
cd studies/dateutil-recurrence-plan
python -B -m unittest -v test_recurrence_plan
```

## Source and attribution

This separately authored study first ran in October 2026 against dateutil tag
[3.0.0](https://github.com/dateutil/dateutil/tree/10f317fde11ce5bc6540e83f896af10e67d52937).
It calls dateutil's public `rrule(DAILY, dtstart=..., count=n)` API. The
dateutil source retains its upstream [license](../../LICENSE) and
[author notices](../../AUTHORS.md). Those notices describe the upstream code.
