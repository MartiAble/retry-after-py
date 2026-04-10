# PM Plan

## Chosen idea
A tiny Python library for parsing HTTP `Retry-After` headers and turning them into actionable delays for API clients.

## Why this idea
- Small enough for a strong one-run MVP.
- Useful in many integrations and SDKs.
- Easy to test deterministically.
- Better than ad-hoc parsing spread across codebases.

## MVP
- Parse `Retry-After` values as either delta-seconds or HTTP-date.
- Return structured results with seconds delay, target datetime, and source kind.
- Helpers to read from header dictionaries.
- Safe clamping for negative / malformed values.
- Custom exception for invalid headers.
- Unit tests for core parsing behavior.
- README and CI.

## Release checklist
- [x] Pick package name and scope.
- [x] Define API surface.
- [x] Implement parser and helpers.
- [x] Add unit tests.
- [x] Add README with examples.
- [x] Add packaging metadata.
- [x] Add GitHub Actions test workflow.
- [ ] Publish to PyPI (out of scope for this run).
