# Spec / Design

## Package name
`retry-after-py` (import: `retry_after`)

## DX goals
- One obvious function for the common case.
- Standard library only.
- Deterministic behavior with injectable `now`.
- Structured result, not just raw ints.

## Public API
- `parse_retry_after(value, now=None, clamp_min=0)` -> `RetryAfter`
- `parse_retry_after_from_headers(headers, now=None, header_name="Retry-After", clamp_min=0)` -> `RetryAfter | None`
- `seconds_until(dt, now=None, clamp_min=0)` -> `int`
- `InvalidRetryAfter` exception
- `RetryAfter` dataclass:
  - `raw: str`
  - `kind: Literal["delta-seconds", "http-date"]`
  - `retry_at: datetime`
  - `delay_seconds: int`

## README structure
1. What the package does
2. Installation
3. Quick examples
4. API reference
5. Edge cases and assumptions
6. Development

## Architecture
- `src/retry_after/core.py` for parsing and helpers
- `src/retry_after/__init__.py` for public exports
- `tests/test_core.py` for unit coverage
