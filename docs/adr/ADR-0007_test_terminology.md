# ADR-0007: Testing Terminology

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


## References

- The Test Pyramid:
  https://martinfowler.com/articles/practical-test-pyramid.html