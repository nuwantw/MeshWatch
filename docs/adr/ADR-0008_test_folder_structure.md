# ADR-0008: Test Folder Structure

- **Status:** Proposed
- **Date:** 2026-12-02

## Context

MeshWatch needs an organized test structure so that different types of tests can be easily found, maintained, and executed.

## Decision

We will organize tests into separate folders according to their testing level:

- `tests/unit/` – Unit tests
- `tests/integration/` – Integration tests
- `tests/contract/` – Contract tests
- `tests/e2e/` – End-to-end tests

## Consequences

- Tests are easier to organize and maintain.
- Developers can easily identify each type of test.
- Each testing level can be run separately.
- The structure supports the testing strategy described in ADR-0007.

## References

- ADR-0007: Testing Strategy
