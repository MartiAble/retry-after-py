# retry-after-py

Tiny Python helpers for parsing HTTP `Retry-After` headers.

When APIs rate-limit requests, they often return `Retry-After` either as delta-seconds (`120`) or as an HTTP date (`Fri, 10 Apr 2026 17:03:00 GMT`). This package turns that header into a small, predictable object you can use in clients, SDKs, and middleware.

## Installation

```bash
pip install retry-after-py
```

## Quick start

```python
from retry_after import parse_retry_after

result = parse_retry_after("120")
print(result.delay_seconds)  # 120
print(result.retry_at)       # timezone-aware UTC datetime
```

Parse an HTTP-date value:

```python
from datetime import datetime, timezone
from retry_after import parse_retry_after

now = datetime(2026, 4, 10, 17, 0, 0, tzinfo=timezone.utc)
result = parse_retry_after("Fri, 10 Apr 2026 17:03:00 GMT", now=now)
print(result.kind)           # "http-date"
print(result.delay_seconds)  # 180
```

Read directly from headers:

```python
from retry_after import parse_retry_after_from_headers

headers = {"Retry-After": "30"}
result = parse_retry_after_from_headers(headers)
if result:
    print(f"Retry in {result.delay_seconds}s")
```

## API

### `parse_retry_after(value, now=None, clamp_min=0)`

Parses a `Retry-After` value from a string or integer.

Returns a `RetryAfter` dataclass:

- `raw`: original value after normalization
- `kind`: `"delta-seconds"` or `"http-date"`
- `retry_at`: timezone-aware UTC datetime
- `delay_seconds`: computed delay in seconds

### `parse_retry_after_from_headers(headers, now=None, header_name="Retry-After", clamp_min=0)`

Finds the header case-insensitively and returns a parsed `RetryAfter` object, or `None` when missing.

### `seconds_until(dt, now=None, clamp_min=0)`

Returns the number of seconds between `now` and `dt`, clamped to `clamp_min`.

### `InvalidRetryAfter`

Raised when the header value is empty or not parseable as delta-seconds / HTTP-date.

## Edge cases and assumptions

- Naive datetimes are treated as UTC.
- Negative delays are clamped to `clamp_min` (default `0`).
- Past HTTP-date values are clamped to `clamp_min`.
- The package uses only the Python standard library.

## Development

```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip pytest build
pytest
python -m build
```

## License

MIT
