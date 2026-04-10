from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from typing import Mapping, Literal


class InvalidRetryAfter(ValueError):
    """Raised when a Retry-After header value cannot be parsed."""


@dataclass(frozen=True, slots=True)
class RetryAfter:
    raw: str
    kind: Literal["delta-seconds", "http-date"]
    retry_at: datetime
    delay_seconds: int


def _utc_now(now: datetime | None = None) -> datetime:
    if now is None:
        return datetime.now(timezone.utc)
    if now.tzinfo is None:
        return now.replace(tzinfo=timezone.utc)
    return now.astimezone(timezone.utc)


def seconds_until(dt: datetime, now: datetime | None = None, clamp_min: int = 0) -> int:
    baseline = _utc_now(now)
    target = dt.replace(tzinfo=timezone.utc) if dt.tzinfo is None else dt.astimezone(timezone.utc)
    delta = int((target - baseline).total_seconds())
    return max(clamp_min, delta)



def parse_retry_after(value: str | int, now: datetime | None = None, clamp_min: int = 0) -> RetryAfter:
    baseline = _utc_now(now)

    if isinstance(value, int):
        delay = max(clamp_min, value)
        return RetryAfter(
            raw=str(value),
            kind="delta-seconds",
            retry_at=baseline.fromtimestamp(baseline.timestamp() + delay, tz=timezone.utc),
            delay_seconds=delay,
        )

    if not isinstance(value, str):
        raise InvalidRetryAfter(f"Unsupported Retry-After type: {type(value)!r}")

    raw = value.strip()
    if not raw:
        raise InvalidRetryAfter("Retry-After value is empty")

    if raw.isdigit() or (raw.startswith("-") and raw[1:].isdigit()):
        delay = max(clamp_min, int(raw))
        return RetryAfter(
            raw=raw,
            kind="delta-seconds",
            retry_at=baseline.fromtimestamp(baseline.timestamp() + delay, tz=timezone.utc),
            delay_seconds=delay,
        )

    try:
        retry_at = parsedate_to_datetime(raw)
    except (TypeError, ValueError) as exc:
        raise InvalidRetryAfter(f"Invalid Retry-After header: {raw!r}") from exc

    if retry_at.tzinfo is None:
        retry_at = retry_at.replace(tzinfo=timezone.utc)
    else:
        retry_at = retry_at.astimezone(timezone.utc)

    return RetryAfter(
        raw=raw,
        kind="http-date",
        retry_at=retry_at,
        delay_seconds=seconds_until(retry_at, now=baseline, clamp_min=clamp_min),
    )



def parse_retry_after_from_headers(
    headers: Mapping[str, str],
    now: datetime | None = None,
    header_name: str = "Retry-After",
    clamp_min: int = 0,
) -> RetryAfter | None:
    for key, value in headers.items():
        if key.lower() == header_name.lower():
            return parse_retry_after(value, now=now, clamp_min=clamp_min)
    return None
