# MeshWatch Testing Guide

## Test Structure

- `tests/unit/` – Unit tests
- `tests/integration/` – Integration tests
- `tests/contract/` – Contract tests
- `tests/e2e/` – End-to-end tests

## Testing Rules

1. Follow Arrange, Act, Assert (AAA).
2. Test one condition per test.
3. Use sociable unit tests.
4. Replace external services and side effects with test doubles.
5. Do not use real third-party services in unit tests.
6. Run all tests before creating a pull request.
7. Reviewers must run tests before approval.

## Run Tests

```bash
pytest
