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
  
### 2. Unit Style

We write **sociable** unit tests: a unit may use our own small helper functions and Pydantic models, because they are fast and have no side effects. We do not replace them with doubles.

We replace everything slow or with side effects with **test doubles** (we prefer stubs that return canned answers over mocks):

| Collaborator | Why it is replaced | How |
|--------------|--------------------|-----|
| **Storage** (`JSONStore`, file system) | Writing files is slow and tests would influence each other | Stub store in memory, or pytest `tmp_path` |
| **Network** (`httpx` calls, gossip to other nodes, simulator → API) | No real services in unit tests | Stub that returns a fixed response or raises an error |
| **Clock** (`datetime.now()`) | Results such as "node is offline after 30 s" must not depend on the real time | The current time is passed in as a parameter |
| **mDNS discovery** (`zeroconf`) | Needs a real network | Not used in unit tests |

Units are tested through their **public interface** and we check the **result**, not the order of internal calls. Logic that is hidden inside API handlers (e.g. the alert threshold check, the offline decision) is extracted into small functions so it can be unit-tested.

## References

- The Test Pyramid:
  https://martinfowler.com/articles/practical-test-pyramid.html
