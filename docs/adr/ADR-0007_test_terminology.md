# ADR-0007: Testing Strategy

- **Status:** Proposed
- **Date:** 2026-12-02

## Context

MeshWatch requires  testing to ensure that its
components work correctly and that software changes do
not break existing functionality.

The testing strategy will follow the Practical Test Pyramid which is under the references

### 1. Test Terminology

- **Unit tests:** Test individual functions or components 
-> data validation and temperature calculations.
- **Integration tests:** Test integration 
e.g. database access...
- **Contract tests:** Verify that the  IoT devices are receiving components that follow the agreed message format.
- **End-to-end tests:** Verify the complete system workflows,
  e.g. from sensor data to the user interface.
- **Acceptance tests:** Verify that the acceptance criteria
  of a user story are fulfilled.
  
### 2. Test Structure

Tests will be organized into separate folders based on their testing level:

- `tests/unit/` – unit tests
- `tests/integration/` – integration tests
- `tests/contract/` – contract tests
- `tests/e2e/` – end-to-end tests

This structure keeps tests organized and makes it easier to find and run tests for each level.

## References

- The Test Pyramid:
  https://martinfowler.com/articles/practical-test-pyramid.html
