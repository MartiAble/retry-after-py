from datetime import datetime, timezone

import pytest

from retry_after import InvalidRetryAfter, parse_retry_after, parse_retry_after_from_headers, seconds_until


NOW = datetime(2026, 4, 10, 17, 0, 0, tzinfo=timezone.utc)


def test_parse_delta_seconds_string():
    result = parse_retry_after("120", now=NOW)
    assert result.kind == "delta-seconds"
    assert result.delay_seconds == 120
    assert result.retry_at == datetime(2026, 4, 10, 17, 2, 0, tzinfo=timezone.utc)



def test_parse_delta_seconds_int():
    result = parse_retry_after(5, now=NOW)
    assert result.delay_seconds == 5



def test_parse_http_date():
    result = parse_retry_after("Fri, 10 Apr 2026 17:03:00 GMT", now=NOW)
    assert result.kind == "http-date"
    assert result.delay_seconds == 180



def test_http_date_in_past_is_clamped():
    result = parse_retry_after("Fri, 10 Apr 2026 16:59:00 GMT", now=NOW)
    assert result.delay_seconds == 0



def test_negative_delta_is_clamped():
    result = parse_retry_after("-4", now=NOW)
    assert result.delay_seconds == 0



def test_header_lookup_is_case_insensitive():
    headers = {"retry-after": "15"}
    result = parse_retry_after_from_headers(headers, now=NOW)
    assert result is not None
    assert result.delay_seconds == 15



def test_header_lookup_returns_none_when_missing():
    assert parse_retry_after_from_headers({"content-type": "application/json"}, now=NOW) is None



def test_seconds_until_supports_naive_datetime():
    assert seconds_until(datetime(2026, 4, 10, 17, 1, 0), now=NOW) == 60



def test_invalid_value_raises():
    with pytest.raises(InvalidRetryAfter):
        parse_retry_after("definitely-not-a-date", now=NOW)
